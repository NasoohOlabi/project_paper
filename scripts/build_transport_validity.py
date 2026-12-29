"""Build the bilingual packet robustness tables from aggregate results, offline.

With no inputs, check or regenerate LaTeX from the paper's portable JSON.
With both inputs, also reconcile the checked tables with the experiment export.
No discussion text, answers, payloads, or local file paths enter the paper data.
"""

import argparse
import csv
import hashlib
import io
import json
import math
import statistics
import zipfile
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "common" / "data"
STEM = "transport_validity"
BASE = ("news", "javahelp", "all")
CHANGES = ("append", "prepend", "reverse", "edit_source", "delete")
MODELS = ("qwen", "mistral", "luna")
ROLES = ("local", "luna")
MIXED = ("mixed_1", "mixed_2", "mixed_4")


def require(ok, label):
    if not ok:
        raise ValueError(f"Inconsistent packet evidence: {label}")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def wilson(success, n):
    z = statistics.NormalDist().inv_cdf(0.975)
    centre = (success + z**2 / 2) / (n + z**2)
    radius = z * math.sqrt(success * (1 - success / n) + z**2 / 4) / (n + z**2)
    return [max(0, centre - radius), min(1, centre + radius)]


def collect(archive, supplement):
    """Derive denominators and outcomes from one row per observed batch and condition."""
    with zipfile.ZipFile(archive) as z:
        require(
            z.testzip() is None and len(z.namelist()) == len(set(z.namelist())),
            "ZIP entries",
        )
        raw = {
            name: json.loads(z.read(name))
            for name in z.namelist()
            if name.endswith(".json")
        }
        tables = {
            name: list(csv.DictReader(io.StringIO(z.read(name).decode())))
            for name in z.namelist()
            if name.endswith(".csv")
        }

    panels = tables["batch-conditions.csv"]
    by_key = {(r["batch"], r["condition"]): r for r in panels}
    require(len(panels) == len(by_key), "duplicate batch in condition")
    batches = {b for b, c in by_key if c == "baseline"}
    readers = raw["all-readers.json"]
    require(len(batches) == 30 and batches == set(readers["batches"]), "original sends")
    coverage = raw["coverage.json"]
    for phase, condition in (("edits", "reply_short"), ("ordinary", "ordinary")):
        v = coverage[phase]
        groups = [v["completed"], v["partial_reads"], v["unstarted"]]
        require(
            set().union(*groups) == batches and sum(map(len, groups)) == len(batches),
            phase,
        )
        expected = set(v["completed"])
        labels = (
            ("ordinary", *MIXED)
            if phase == "ordinary"
            else ("reply_short", "reply_original")
        )
        for label in labels:
            require(
                expected == {b for b, c in by_key if c == label},
                f"paired {condition}/{label}",
            )

    counts = {}
    for summary in tables["conditions.csv"]:
        name, domain = summary["condition"], summary["domain"]
        rows = [
            r
            for r in panels
            if r["condition"] == name and domain in ("all", r["domain"])
        ]
        n = len(rows)
        require(n == int(summary["batches"]) and n > 0, (name, domain))
        correct = sum(int(r["correct"]) for r in rows)
        pairs = sum(int(r["correct"]) == 2 for r in rows)
        wrong = sum(int(r["wrong"]) > 0 for r in rows)
        require(
            correct == int(summary["correct"])
            and wrong == int(summary["wrong_batches"]),
            name,
        )
        require(
            all(
                int(r["released"]) == int(r["correct"]) + int(r["wrong"]) for r in rows
            ),
            name,
        )
        negative = name in ("ordinary", "empty")
        require(summary["complete"] == ("" if negative else str(pairs)), name)
        bounds = wilson(wrong if negative else pairs, n)
        for limit, field in zip(bounds, ("wilson_low", "wilson_high"), strict=True):
            require(math.isclose(float(summary[field]), limit, abs_tol=1e-8), field)
        if domain != "all" and name != "baseline":
            continue
        key = domain if name == "baseline" else name
        require(key not in counts, key)
        entry = {"batches": n, "wrong_batches": wrong}
        if not negative:
            entry.update(pairs=pairs, files=correct)
        if name == "baseline" or negative:
            entry.update(wilson95=bounds)
        if name in (*MIXED, "reply_short"):
            ref = [by_key[r["batch"], summary["reference"]] for r in rows]
            entry.update(
                reference_pairs=sum(int(r["correct"]) == 2 for r in ref),
                reference_files=sum(int(r["correct"]) for r in ref),
                reference_conflicts=sum(int(r["conflicts"]) for r in ref),
            )
            require(entry["reference_pairs"] == int(summary["reference_complete"]), key)
            require(entry["reference_files"] == int(summary["reference_correct"]), key)
        if name in ("ordinary", "baseline", "reply_short", "reply_original", *MIXED):
            for field in ("observed", "valid", "conflicts"):
                entry[field] = sum(int(r[field]) for r in rows)
                require(entry[field] == int(summary[field]), field)
        counts[key] = entry

    for d in BASE:
        group = readers["overall"] if d == "all" else readers["domains"][d]
        for reader in ROLES:
            observations = [
                v[reader]
                for v in readers["batches"].values()
                if d in ("all", v["domain"])
            ]
            require(len(observations) == counts[d]["batches"], (d, reader))
            for k in ("complete", "correct", "wrong", "observed"):
                require(
                    sum(item[k] for item in observations) == group[reader][k],
                    (d, reader, k),
                )
        require(group["local"]["complete"] == counts[d]["pairs"], (d, "Bonsai"))
        require(group["local"]["correct"] == counts[d]["files"], (d, "files"))
        counts[d].update(
            luna_pairs=group["luna"]["complete"], luna_files=group["luna"]["correct"]
        )

    files = tables["files.csv"]
    require(
        len(files) == 60
        and {(r["batch"], int(r["stream"])) for r in files}
        == {(b, i) for b in batches for i in (0, 1)},
        "files",
    )
    for f in files:
        paired, single, empty = (
            int(f[k]) for k in ("usable_bytes", "missing_one", "missing_both")
        )
        require(
            paired + single + empty == 28 and 2 * paired + single == int(f["emitted"]),
            "halves",
        )
    failed = [r for r in files if r["good"] == "0"]
    require(len(failed) == 60 - counts["all"]["files"], "unrecovered files")
    require(
        all(r["domain"] == "javahelp" and int(r["usable_bytes"]) < 16 for r in failed),
        "archive and sender shortfall",
    )
    example = next(
        (f for f in failed if f["emitted"] == "40" and f["usable_bytes"] == "15"), None
    )
    require(example and example["missing_one"] == "10", "40-reply example")
    rejected = Counter()
    for batch in readers["batches"].values():
        rejected.update(batch["local"]["rejected"])
    require(
        sum(rejected.values()) == counts["all"]["observed"] - counts["all"]["valid"]
        and rejected["angle_decode_failed"]
        == readers["overall"]["coverage"]["local_invalid"],
        "unusable packets",
    )
    # The four early alternate-reader controls are a subset of the 30, never extra sends.
    subset = raw["alternate-reader.json"]
    require(len(subset["batches"]) == 4 and set(subset["batches"]) < batches, "subset")
    controls = {}
    for role in ROLES:
        controls[role] = {}
        for label in ("baseline", "reply_original", "reply_short", "ordinary", *MIXED):
            small = subset[role][label]
            rows = [v[role][label] for v in subset["batches"].values()]
            require(len(rows) == small["batches"], label)
            # There is no file to recover in the negative condition.
            fields = (
                ("wrong", "released")
                if label == "ordinary"
                else ("complete", "correct", "wrong")
            )
            for field in fields:
                require(
                    sum(r[field] for r in rows) == small[field], (role, label, field)
                )
            controls[role][label] = {k: small[k] for k in ("batches", *fields)}
        for batch, item in subset["batches"].items():
            require(
                item[role]["baseline"]["matched"]
                == readers["batches"][batch][role]["matched"],
                "subset reused in main study",
            )
    repair = raw["second-pass.json"]
    pilot = tables["second-pass.csv"]
    require(len(pilot) == 30 and {r["batch"] for r in pilot} == batches, "pilot")
    for k in (
        "attempts",
        "accepted",
        "before_shortfall",
        "after_shortfall",
        "calls",
        "before_pairs",
        "after_pairs",
        "before_files",
        "after_files",
        "wrong",
    ):
        require(sum(int(r[k]) for r in pilot) == repair[k], k)
    require(
        sum(max(0, 16 - int(r["usable_bytes"])) for r in files)
        == repair["before_shortfall"],
        "sender shortfall",
    )
    before = raw["accounting.json"]["all"]
    require(
        before["pairs"]["both_valid"] == before["pairs"]["pairs"]
        and before["pairs"]["numeric_switch"] == before["pairs"]["changed"],
        "shortening decisions",
    )
    writing = raw["writing.json"]
    scores = {}
    for model in MODELS:
        w = raw["alternate-writing.json"] if model == "luna" else writing[model]
        scores[model] = {
            k: w[k]
            for k in (
                "writing_quality",
                "thread_relevance",
                "human_likeness",
                "invalid_calls",
                "without_source_matches",
            )
        }
    sources = {"tables_sha256": digest(archive)}

    def supplement_data(filename):
        path = supplement / filename
        sources[filename] = digest(path)
        return json.loads(path.read_bytes())

    losses = supplement_data("loss-audit.json")
    original, mixed = losses["thread-32k-live"], losses["thread-mixed1024"]
    depths = [
        supplement_data(f"interleaving/depth-{d:02d}.json") for d in (2, 4, 5, 10, 20)
    ]
    paired = raw["archive-loss.json"]["paired"]
    expected = {
        (pct, unit)
        for pct in (5, 10, 15, 20, 25, 30, 40)
        for unit in ("post", "reply", "burst")
    }
    require(
        len(paired) == len(expected)
        and {(v["percent"], v["kind"]) for v in paired} == expected,
        "paired loss grid",
    )
    for row in paired:
        percent, kind = row["percent"], row["kind"]
        require(sum(row["joint"].values()) == row["masks"], "paired masks")
        for role in ROLES:
            exact = row["readers"][role]["both_exact"]
            require(
                exact == row["joint"].get("local+luna", 0) + row["joint"].get(role, 0)
                and (percent < 30 or exact == 0),
                (role, percent, kind),
            )
        point = next(x[kind] for x in original["points"] if x["percent"] == percent)
        require(
            point["masks"] == row["masks"]
            and point["both_exact"] == row["readers"]["local"]["both_exact"],
            (percent, kind),
        )
        if kind == "burst":
            require(
                depths[-1]["fractions"][str(percent)]["both_exact"]
                == point["both_exact"],
                "interleaving",
            )
    order = {str(r["depth"]): [r["all_starts"], r["some_start"]] for r in depths}
    limits = {}
    for model in ROLES:
        u = raw["archive-loss.json"]["uniform"][model]
        require(
            float(u["at_limit"]) >= 0.95 > float(u["after_limit"]), "bound threshold"
        )
        limits[model] = {
            "limit": u["max_at_least_95"],
            "min_margin": min(b["margin"] for b in u["blocks"]),
        }
    return {
        "sources": sources,
        "conditions": counts,
        "incomplete": {
            phase: {
                "partial": len(v["partial_reads"]),
                "unstarted": len(v["unstarted"]),
            }
            for phase, v in coverage.items()
        },
        "sender": {
            "example": {
                k: int(example[k])
                for k in ("emitted", "usable_bytes", "missing_one", "missing_both")
            },
            "local_rejections": dict(rejected),
            "failed_fragment_range": [
                fn(int(r["emitted"]) for r in failed) for fn in (min, max)
            ],
            "one_byte_short": sum(r["usable_bytes"] == "15" for r in failed),
            "failed_below_threshold": sum(int(r["usable_bytes"]) < 16 for r in failed),
        },
        "accounting": {
            k: before[k]
            for k in (
                "volume",
                "pairs",
                "streams",
                "deletion",
                "actually_changed",
                "control_checks",
                "append_check",
                "files_per_batch",
                "control_complete_bytes_histogram",
            )
        },
        "primary_calls": before["calls"]["replication"]["roles"],
        "paired_controls": controls,
        "readers": readers["overall"],
        "masking_by_domain": {d: readers["domains"][d]["coverage"] for d in BASE[:2]},
        "repair": {
            "local": repair,
            "luna": raw["alternate-repair.json"]["totals"],
            "new_topics": raw["alternate-repair.json"]["coverage"],
            "audit": raw["second-pass-audit.json"],
        },
        "writing": {
            "sample": writing["sample"],
            "agreement": raw["writing-agreement.json"],
            "luna_domains": raw["alternate-writing.json"]["domains"],
            **scores,
        },
        "large": {
            "readers": raw["alternate-large.json"],
            "limits": limits,
            "loss": paired,
            "depths": order,
        },
        "unequal": mixed,
    }


def render(data):
    """Emit language-neutral numbers and intervals. Each edition supplies its headings."""
    c = data["conditions"]
    lines = [
        "% Generated by scripts/build_transport_validity.py from transport_validity.json."
    ]

    def put(suffix, value):
        lines.append(r"\newcommand{\Tv" + suffix + "}{" + str(value) + "}")

    def ratio(value, n):
        return f"{value}/{n}"

    def paired(first, second):
        return rf"\TvPair{{{first:,}}}{{{second:,}}}"

    require(sum(c[d]["pairs"] for d in BASE[:2]) == c["all"]["pairs"], "domains")
    for domain, prefix in zip(BASE, ("News", "Java", "All"), strict=True):
        row = c[domain]
        n = row["batches"]
        for model, tag in (("", "Bonsai"), ("luna_", "Luna")):
            put(prefix + tag + "Pairs", ratio(row[model + "pairs"], n))
            put(prefix + tag + "Files", ratio(row[model + "files"], n * 2))
        low, high = row["wilson95"]
        put(prefix + "Wilson", f"{100 * low:.1f}--{100 * high:.1f}" + r"\%")
    put("Batches", c["all"]["batches"])
    put("Posts", data["accounting"]["volume"]["eligible"])
    example = data["sender"]["example"]
    full, single, empty = (
        example[k] for k in ("usable_bytes", "missing_one", "missing_both")
    )
    require(
        full + single + empty == 28
        and 2 * full + single == example["emitted"] == 40
        and full == 15,
        "illustrated split bytes",
    )
    put("FullBytes", full)
    put("SingleBytes", single)
    put("EmptyBytes", empty)
    put("Replies", f"{c['all']['observed']:,}")
    put("Rate", f"{100 * c['all']['pairs'] / c['all']['batches']:.1f}" + r"\%")
    put("Short", c["reply_short"]["batches"])
    put("Ordinary", c["ordinary"]["batches"])
    put("FalseUpper", f"{100 * c['ordinary']['wilson95'][1]:.1f}" + r"\%")
    # Each control's reference uses exactly the completed batches for that control.
    for row, tag, ref in (
        ("reply_original", "Original", ""),
        ("reply_short", "Shortened", ""),
        ("mixed_1", "Unmixed", "reference_"),
        ("mixed_1", "One", ""),
        ("mixed_2", "Two", ""),
        ("mixed_4", "Four", ""),
    ):
        unit = c[row]
        n = unit["batches"]
        if row in MIXED or row == "reply_short":
            baseline = c["mixed_1"] if row in MIXED else c["reply_original"]
            prefix = "reference_" if row in MIXED else ""
            require(
                n == baseline["batches"]
                and all(
                    unit["reference_" + field] == baseline[prefix + field]
                    for field in ("pairs", "files", "conflicts")
                ),
                "matched controls",
            )
        require(unit["wrong_batches"] == 0, "no incorrect file under intervention")
        put(tag + "Pairs", ratio(unit[ref + "pairs"], n))
        put(tag + "Files", ratio(unit[ref + "files"], n * 2))
        put(tag + "Conflicts", unit[ref + "conflicts"])
    for model, tag in zip(ROLES, ("Bonsai", "Luna"), strict=True):
        pilot = data["repair"][model]
        require(
            pilot["before_pairs"] == data["readers"][model]["complete"]
            and pilot["before_files"] == data["readers"][model]["correct"],
            "reader before",
        )
        audit = data["repair"]["audit"]["readers"][model]
        require(
            pilot["after_pairs"] == audit["complete_pairs"]
            and pilot["after_files"] == audit["recovered"],
            "reader after",
        )
        put(tag + "AfterPairs", ratio(pilot["after_pairs"], pilot["batches"]))
        put(tag + "AfterFiles", ratio(pilot["after_files"], 2 * pilot["batches"]))
    for label, name in zip(
        CHANGES, ("Append", "Prepend", "Reverse", "Edit", "Delete"), strict=True
    ):
        for size, word in ((7, "Seven"), (14, "Half"), (28, "All")):
            current, saved = (c[f"{label}_{size}{s}"] for s in ("", "_frozen"))
            require(
                current["batches"] == saved["batches"] == c["all"]["batches"], label
            )
            put(name + word, paired(current["pairs"], saved["pairs"]))
    n = data["writing"]["sample"]["selected"]
    for key in MODELS:
        w = data["writing"][key]
        name = key.capitalize()
        for measure, metric in (
            ("Writing", "writing_quality"),
            ("Relevance", "thread_relevance"),
        ):
            r = w[metric]
            require(
                math.isclose(
                    r["mean_difference"],
                    r["generated"] - r["historical"],
                    abs_tol=1e-10,
                ),
                metric,
            )
            a, b = r["ci95"]
            put(
                name + measure,
                rf"\ensuremath{{{r['mean_difference']:+.2f}\;[{a:+.2f},\,{b:+.2f}]}}",
            )
            put(name + measure + "N", r["valid"])
        votes = w["human_likeness"]
        require(
            sum(votes.values()) == n and votes.get("tie", 0) == 0,
            "preference categories",
        )
        for k in ("historical", "generated", "invalid"):
            put(name + k.capitalize(), votes.get(k, 0))
        put(
            name + "Changed",
            sum(
                votes.get(k, 0)
                for k in ("always_first", "always_second", "tie_in_one_order")
            ),
        )
    large = data["large"]
    require(
        all(
            v["wrong"] == 0 and v["correct"] == 2
            for k, v in large["readers"].items()
            if k in ROLES
        ),
        "large send",
    )
    put("LargeAgree", f"{large['readers']['comparison']['agreement']:,}")
    put("Masks", f"{sum(x['masks'] for x in large['loss']):,}")
    # Paired counts share their deletion sets. The denominator for adjacent windows varies by row.
    for rate, tag in (
        (5, "Five"),
        (10, "Ten"),
        (15, "Fifteen"),
        (20, "Twenty"),
        (25, "Quarter"),
        (30, "Thirty"),
        (40, "Forty"),
    ):
        for kind in ("reply", "post", "burst"):
            (point,) = [
                v for v in large["loss"] if v["percent"] == rate and v["kind"] == kind
            ]
            if kind == "burst":
                put("Starts" + tag, f"{point['masks']:,}")
            else:
                require(point["masks"] == 1000, "random subsets")
            put(
                kind.capitalize() + tag,
                paired(*(point["readers"][k]["both_exact"] for k in ROLES)),
            )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Local transport-tables.zip")
    parser.add_argument(
        "--supplement-dir", type=Path, help="Contains loss-audit.json and interleaving/"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Refuse stale data or LaTeX without writing",
    )
    parser.add_argument("--output-dir", type=Path, default=DATA)
    args = parser.parse_args()
    if bool(args.archive) != bool(args.supplement_dir):
        parser.error("Provide both --archive and --supplement-dir, or neither")
    snapshot = args.output_dir / (STEM + ".json")
    tex = args.output_dir / (STEM + "_values.tex")
    if args.archive:
        data = collect(args.archive, args.supplement_dir)
    else:
        data = json.loads(snapshot.read_bytes())
    files = {
        snapshot: json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n",
        tex: render(data),
    }
    for path, contents in files.items():
        if args.check:
            require(
                path.exists() and path.read_text(encoding="utf-8") == contents,
                path.name,
            )
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8", newline="\n")
    print(
        f"{len(data['conditions'])} condition summaries checked, {len(files[tex].splitlines()) - 1} bilingual values."
    )


if __name__ == "__main__":
    main()
