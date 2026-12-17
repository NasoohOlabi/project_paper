"""Run python scripts/plot_results.py to redraw both papers. Add --refresh
to extract the paired observations from the original sibling experiment.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

from build_recovery_evidence import plot_recovery

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "common/data"
SOURCE = (ROOT.parent / "stego-side-wing/metrics/zlg_comparison_runs"
          / "zlg_lucid_fresh_6x_20260815_independent_unique_judge/comparison_dataset")
CSV = DATA / "judge_pairs.csv"
AUDIT = DATA / "attribution_audit.json"
METHODS = ["our_method", "zlg", "human"]
NAMES = ["Our method", "ZLG", "Human"]
COLORS = ["#187461", "#365c9a", "#687480"]
EXAMPLE = "1lqu69t"


def audit_attribution():
    """Keep the original scores. Audit the options actually presented, before scoring."""
    hashes = {}

    def records(name):
        raw = (SOURCE / "codex_judgments" / name).read_bytes()
        hashes[name] = hashlib.sha256(raw).hexdigest()
        rows = [json.loads(line) for line in raw.splitlines()]
        by_id = {r["task_id"]: r for r in rows}
        assert len(rows) == len(by_id)
        return by_id

    tasks = records("attribution_tasks.jsonl")
    keys = records("attribution_answer_key.jsonl")
    judged = records("attribution_judgments.jsonl")
    assert tasks.keys() == keys.keys() == judged.keys() and len(judged) == 732
    titles = {r["post_id"]: r["prompt_fields"]["post_title"]
              for r in records("standout_judgments.jsonl").values()}
    slates = {}
    excluded = set()
    prompt_changes = key_changes = 0
    for tid, row in judged.items():
        post, fields = row["post_id"], row["prompt_fields"]
        prompt_changes += tasks[tid]["prompt_fields"] != fields
        key_changes += keys[tid]["answer"] != row["answer"]
        options = tuple(tuple(fields[f"{k}_{i}"] for k in ("sub", "title", "snippet"))
                        for i in range(1, 5))
        index = row["answer"]["thread_index"]
        assert 1 <= index <= 4 and options[index - 1][1] == titles[post]
        assert slates.setdefault(post, (options, index)) == (options, index)
        if len(set(options)) < 4:
            assert options.count(options[index - 1]) > 1
            excluded.add(post)
    assert len(slates) == 244
    return {
        "source_sha256": hashes,
        "scoring": "Use the answer stored with each judged prompt, checked against the source title.",
        "judgments": len(judged),
        "separate_prompt_mismatches": prompt_changes,
        "separate_key_mismatches": key_changes,
        "exclusion": "For attribution only, omit both arms if the four displayed (subreddit, title, snippet) tuples are not distinct.",
        "excluded_posts": sorted(excluded),
    }


def extract():
    audit = audit_attribution()
    posts = {}
    for metric in ("standout", "weak_link", "suspicion", "attribution", "register"):
        path = SOURCE / "codex_judgments" / f"{metric}_judgments.jsonl"
        for line in path.read_text(encoding="utf8").splitlines():
            j = json.loads(line)
            assert not j["error"] and j["metric"] == metric
            row = posts.setdefault(j["post_id"], {})
            method, answer, result = j["method"], j["answer"], j["result"]
            if metric == "weak_link":
                assert 1 <= result["weakest_index"] <= 3 and metric not in row
                row[metric] = answer["methods"][result["weakest_index"] - 1]
                continue
            key = f"{metric}_{method}"
            assert key not in row
            if metric in ("standout", "attribution"):
                field = "inserted_index" if metric == "standout" else "thread_index"
                row[key] = int(result[field] == answer[field])
                row[key + "_confidence"] = result["confidence"]
            else:
                row[key] = result["overall" if metric == "register" else "suspicion"]
    assert len(posts) == 244 and all(r.keys() == posts[EXAMPLE].keys() for r in posts.values())
    with CSV.open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, ["post_id", *sorted(posts[EXAMPLE])], lineterminator="\n")
        writer.writeheader()
        for post, row in sorted(posts.items()):
            writer.writerow(dict(post_id=post, **row))
    AUDIT.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf8")


def auc(scores, controls):
    # Empirical ROC area, with tied positive/negative scores worth half a win.
    return mean((x > y) + 0.5 * (x == y) for x in scores for y in controls)


def draw(name, title, example, values, chance=None, unit="rate", population="All 244 posts"):
    fig, ax = plt.subplots(figsize=(9, 3.65))
    fig.subplots_adjust(left=.17, right=.88, top=.63, bottom=.15)
    fig.text(.035, .89, title, fontsize=16, weight="bold", color="#17334b")
    fig.text(.035, .775, f"Example  ·  {EXAMPLE}     {example}", fontsize=11)
    fig.text(.035, .66, population, weight="bold", color="#17334b")
    limit = 5 if unit == "score" else 1
    assert all(0 <= v <= limit for v in values)
    bars = ax.barh(NAMES[:len(values)], values, height=.54, color=COLORS)
    ax.invert_yaxis()
    ax.set_xlim(0, limit)
    ax.set_xticks([i * limit / 5 for i in range(6)])
    if unit == "rate":
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    labels = [f"{v:.1%}" if unit == "rate" else f"{v:.3f}" for v in values]
    if name == "weakest_text":
        # The one-third reference crosses the first outside label.
        ax.bar_label(bars, labels, label_type="center", color="white", weight="bold", fontsize=11)
    else:
        ax.bar_label(bars, labels, padding=6, weight="bold", fontsize=11)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#dce3e8")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8, labelsize=11)
    if chance is not None:
        ax.axvline(chance, color="#a74b13", ls="--", lw=1.6)
        label = "1/3" if chance == 1/3 else f"{chance:g}" if unit == "auc" else f"{chance:.0%}"
        fig.text(.88, .66, f"Dashed line: chance = {label}", ha="right", color="#924010")
    fig.savefig(ROOT / f"common/figures/llm_judge_{name}.png", dpi=300)
    plt.close(fig)
    print(name, labels)


def main():
    if "--refresh" in sys.argv:
        extract()
    with CSV.open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({r["post_id"] for r in rows}) == 244
    ex = next(r for r in rows if r["post_id"] == EXAMPLE)

    def series(metric, method):
        return [int(r[f"{metric}_{method}"]) for r in rows]

    def example(metric):
        parts = []
        for method, name in zip(METHODS[:2], NAMES):
            key = f"{metric}_{method}"
            hit = "correct" if int(ex[key]) else "missed"
            parts.append(f"{name}: {hit} ({ex[key + '_confidence']}% confidence)")
        return "     ".join(parts)

    def averages(metric):
        return [mean(series(metric, m)) for m in METHODS[:2]]

    draw("standout", "Inserted comment identified", example("standout"), averages("standout"), .1)
    picks = [r["weak_link"] for r in rows]
    assert set(picks) == set(METHODS)
    draw("weakest_text", "Comment selected as weakest",
         "Selected: " + NAMES[METHODS.index(ex["weak_link"])],
         [picks.count(m)/len(rows) for m in METHODS], 1/3)
    areas = [auc(series("suspicion", m), series("suspicion", "human")) for m in METHODS[:2]]
    if "--refresh" in sys.argv:
        summary = json.loads((SOURCE / "codex_judge_summary.json").read_text())
        for method, value in zip(METHODS, areas):
            assert abs(summary["suspicion"]["auroc"][method] - value) < 1e-12
    draw("suspicion_auroc", "Suspicion AUROC against human comments",
         "Scores out of 100:   " + "     ".join(f"{n}: {ex['suspicion_'+m]}" for n,m in zip(NAMES,METHODS)),
         areas, .5, "auc")
    audit = json.loads(AUDIT.read_text(encoding="utf8"))
    excluded = set(audit["excluded_posts"])
    distinct = [r for r in rows if r["post_id"] not in excluded]
    assert len(distinct) == 238 and ex in distinct
    def attribution_counts(sample):
        return [sum(int(r[f"attribution_{m}"]) for r in sample) for m in METHODS[:2]]

    correct = attribution_counts(distinct)
    assert attribution_counts(rows) == [218, 183] and correct == [212, 178], (
        "Review the attribution table and captions"
    )
    draw("thread_attribution", "Correct thread identified", example("attribution"),
         [count / len(distinct) for count in correct], .25,
         population=f"{len(distinct)} posts with four distinct options")
    draw("register_fit", "Mean register fit (rating scale 1–5)",
         "     ".join(f"{n}: {ex['register_'+m]}/5" for n,m in zip(NAMES,METHODS[:2])),
         averages("register"), unit="score")
    plot_recovery(json.loads((DATA / "october_recovery_evidence.json").read_text())["counts"])


if __name__ == "__main__":
    main()
