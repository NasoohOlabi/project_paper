"""Verify saved packet transfers and extract the shared paper tables, without inference.

Run with --evidence-dir pointing to the local transport study. Only aggregate
counts, settings and file digests leave that directory. The loss table comes
from the original fixed observations, with no new loss trials.
"""

import argparse
import hashlib
import json
import re
import zlib
from collections import Counter, defaultdict, deque
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "common" / "data"
COHORT = (
    "packet-16-pilot",
    "archive-roster16",
    "thread-roster16",
    "news32",
    "archive-inline8",
    "thread-context16",
    "thread-filtered16",
    "thread-filtered56",
    "news64",
    "thread-clean256",
    "thread-utf4",
)
REPEATED_TOPICS = {"packet-16-pilot", "news32", "news64"}
RANKED_RECEIVER = ("archive-roster16", "archive-inline8", "thread-utf4", "thread-clean256")
FOLLOWUPS = {
    "thread-mixed1024": ("variable-0.txt", "variable-1.txt"),
    "thread-32k-live": (
        "packet-16-pilot/sample-0000/request-summary-32768.txt",
        "archive-roster16/sample-0000/request-summary-32768.txt",
    ),
}
PANELS = {
    "thread-clean256": "thread-extra",
    "thread-mixed1024": "thread-mixed",
    "thread-32k-live": "thread-main",
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def journal(path):
    return [json.loads(row) for row in path.read_bytes().splitlines() if row.strip()]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def words(text):
    return tuple(re.findall(r"\w+", text.casefold()))


def source_overlap(base, panel, manifest, generated):
    """Count only observed replies. Each phrase must occur within one original comment."""

    def spans(tokens):
        return {tokens[i : i + 8] for i in range(len(tokens) - 7)}

    replies = defaultdict(list)
    for row in generated:
        if row["succeeded"]:
            replies[row["post_id"]].append(words(row["stego_text"]))
    exact = long = shared = 0
    post_ids = set()
    for filename, sha in manifest["snapshots"].items():
        raw = (base / panel / "posts" / filename).read_bytes()
        require(digest(raw) == sha, f"Source changed in {panel}")
        source = json.loads(raw)
        post_ids.add(source["id"])
        texts = replies.pop(source["id"], [])
        stack = list(source["comments"])
        originals, phrases = set(), set()
        while stack:
            row = stack.pop()
            stack.extend(row.get("replies") or [])
            body = (row.get("body") or "").strip()
            if body in ("", "[removed]", "[deleted]") or row.get("author") in (
                "AutoModerator",
                "[deleted]",
            ):
                continue
            tokens = words(body)
            originals.add(tokens)
            phrases.update(spans(tokens))
        for tokens in texts:
            exact += bool(tokens) and tokens in originals
            long += len(tokens) >= 8
            shared += not phrases.isdisjoint(spans(tokens))
    require(not replies, f"Replies outside {panel}")
    require(len(post_ids) == len(manifest["snapshots"]), f"Duplicate posts in {panel}")
    return {
        "generated_exact": exact,
        "generated_at_least_eight_words": long,
        "generated_shared_eight_words": shared,
    }, post_ids


def topic_decisions(run, calls, frames, generated, observed, profile):
    """Audit the three single-attempt, ranked-validation panels by reply identity."""
    width = profile["stream_bits"] + profile["sequence_bits"] + profile["fragment_bits"]
    assigned = defaultdict(set)
    emitted = defaultdict(set)
    for frame, attempt in zip(frames, generated, strict=True):
        require(
            len(frame["attempts"]) == 1
            and frame["attempts"][0]["post_id"] == attempt["post_id"]
            and (frame["comment_id"] is not None) == attempt["succeeded"]
            and attempt["retry_count"] == 0,
            f"{run.name} inconsistent placement",
        )
        assigned[attempt["post_id"]].add(frame["stream_id"])
        if attempt["succeeded"]:
            emitted[attempt["post_id"]].add(frame["stream_id"])
    reception = journal(run / "sample-0000" / "reception.jsonl")
    pending = iter(zip(observed, reception, strict=True))
    require(len(observed) == len(reception), f"{run.name} incomplete reception journal")
    last_check = {}
    checks_per_position = Counter()
    received_prompts = set()
    empty = []
    differences = []
    position = -1
    agrees = changed_format = unreadable = 0
    # A model outage is recorded in calls.jsonl, but has no completed turn.
    completed = (call for call in calls if call["success"])
    with (run / "turns.jsonl").open("rb") as turns:
        for call, line in zip(completed, turns, strict=True):
            role = call["role"]
            turn = json.loads(line)
            prompt = (call["system_prompt_hash"], call["prompt_hash"])
            require(
                turn["model"] == call["model"]
                and turn["temperature"] == (0.7 if role == "generate" else 0)
                and prompt == (turn["system_prompt_hash"], turn["prompt_hash"])
                and prompt
                == (digest(turn["system_message"].encode()), digest(turn["user_prompt"].encode())),
                f"{run.name} model record mismatch",
            )
            if role == "generate":
                position += 1
                if not turn["response"].strip():
                    require(not generated[position]["succeeded"], "Empty response was accepted")
                    empty.append(position)
                continue
            # The model alternates between a bare number and the prefixed form.
            text = turn["response"].strip()
            match = re.fullmatch(r"(?:idx:\s*)?(\d+)", text)
            index = int(match[1]) if match else None
            if role == "validate":
                # With ranked validation the first accepted candidate ends the search.
                checks_per_position[position] += 1
                frame = frames[position]
                if frame["comment_id"] is not None:
                    last_check[frame["comment_id"]] = (prompt, index, text, frame)
                continue
            require(role == "receive", f"{run.name} unexpected model role")
            observation, logged = next(pending)
            checked, selected, original, frame = last_check.pop(observation["comment_id"])
            require(checked == prompt and selected is not None, f"{run.name} sender mismatch")
            require(index == logged["index"], f"{run.name} receiver mismatch")
            received_prompts.add(prompt)
            if index == selected:
                agrees += 1
                changed_format += text != original
            elif index is None:
                unreadable += 1
            else:
                differences.append(
                    {
                        "stream_id": frame["stream_id"],
                        "sequence": frame["sequence"],
                        "spare_check_bits": frame["attempts"][0]["capacity"] - width,
                        "packet_rejection": observation["error"],
                    }
                )
    require(
        position + 1 == len(frames) and not last_check and next(pending, None) is None,
        f"{run.name} unmatched model calls",
    )
    other_gaps = {i for i, row in enumerate(generated) if not row["succeeded"]} - set(empty)
    return {
        "posts_assigned_both_streams": sum(len(ids) == 2 for ids in assigned.values()),
        "posts_carrying_both_streams": sum(len(ids) == 2 for ids in emitted.values()),
        "distinct_receiver_prompts": len(received_prompts),
        "readable_indices": agrees + len(differences),
        "unreadable_indices": unreadable,
        "indices_agreeing_with_sender": agrees,
        "same_index_different_format": changed_format,
        "indices_differing_from_sender": len(differences),
        "changed_positions": differences,
        "empty_generation_positions": empty,
        "nonempty_answers_without_accepted_reply": len(other_gaps),
        "validation_calls_per_nonempty_gap": dict(
            sorted(Counter(checks_per_position[i] for i in other_gaps).items())
        ),
        "length_finishes": sum(c["finish_reason"] == "length" for c in calls),
    }


def check_continuation(base, calls):
    """Reconcile both interrupted requests and the request-scoped setting after reloading."""
    interruptions = []
    for i, call in enumerate(calls):
        if call["success"]:
            continue
        following = calls[i + 1]
        fields = ("role", "prompt_hash", "system_prompt_hash")
        require(
            following["success"] and all(call[k] == following[k] for k in fields),
            "The resumed request differs from the interrupted request",
        )
        interruptions.append({"role": call["role"], "status": call["http_status"], "index": i})
    path = base / "thread-32k-request-mode.jsonl"
    records = journal(path)
    resumed = [m for m in records if m["event"] == "lm_studio"]
    require(
        [e["role"] for e in interruptions] == ["generate", "validate"],
        "Unexpected interruption history for the large pair",
    )
    start = interruptions[-1]["index"] + 1
    with (base / "checkpoints" / "thread-32k-live-5061" / "turns.jsonl").open("rb") as turns:
        candidate = json.loads(deque(turns, maxlen=1).pop())
    require(
        records[0]["event"] == "resume"
        and records[0]["launcher_sha256"] == digest((base / "resume_inference.py").read_bytes())
        and records[1]["event"] == "continue_pending_generation"
        and candidate["prompt_hash"] == records[1]["prompt_hash"] == calls[start - 2]["prompt_hash"]
        and digest(candidate["response"].encode()) == records[1]["response_sha256"],
        "Missing generation checkpoint",
    )
    for request, call in zip(resumed, calls[start:], strict=True):
        require(
            request["prompt_hash"] == call["prompt_hash"]
            and request["reasoning_effort"] == "none"
            and request["reasoning_tokens"] == 0
            and (request["status"] == 200) == call["success"],
            "Request mode or call sequence changed after resumption",
        )
    return {
        "interrupted_requests": interruptions,
        "placements_before_scoped_mode": records[0]["placements"],
        "requests_reporting_zero_reasoning_tokens": len(resumed),
        "launcher_sha256": records[0]["launcher_sha256"],
        "request_mode_sha256": digest(path.read_bytes()),
    }


def verify(base, name, *, panel_ids=None):
    run = base / name
    sample = run / "sample-0000"
    record = load(sample / "result.json")
    manifest = load(run / "manifest.json")
    sender, receiver = record["sender"], record["receiver"]
    profile, settings = manifest["profile"], manifest["settings"]
    require(profile == sender["profile"], f"{name} profile changed")
    expected = {int(i): text.encode() for i, text in record["expected"].items()}
    if name in FOLLOWUPS:
        files = [base / f for f in FOLLOWUPS[name]]
        require(
            expected == {i: p.read_bytes() for i, p in enumerate(files)}, f"{name} input changed"
        )
    if manifest.get("payload_file_sha256"):
        require(
            [digest(expected[i]) for i in sorted(expected)] == manifest["payload_file_sha256"],
            f"{name} input hashes differ from the run manifest",
        )

    frames = sender["frames"]
    sent = {f["comment_id"]: f for f in frames if f["comment_id"] is not None}
    observed = load(sample / "observations.json")["observations"]
    generated = journal(sample / "generation.jsonl")
    calls = journal(sample / "calls.jsonl")
    require(
        len(frames) == sender["planned_frames"]
        and len(generated) == sum(len(f["attempts"]) for f in frames),
        f"{name} incomplete sender",
    )
    require(
        len(observed)
        == len(sent)
        == sender["emitted_frames"]
        == sum(row["succeeded"] for row in generated)
        == receiver["observed_replies"]
        and set(sent) == {row["comment_id"] for row in observed},
        f"{name} mismatched observations",
    )
    for row in observed:
        frame = sent[row["comment_id"]]
        require(row["post_id"] == frame["attempts"][-1]["post_id"], f"{name} different post")
    require(all(c["model"] == settings["model"] for c in calls), f"{name} unexpected model")
    # Check that reception was a later model call on the same input as validation.
    prompts = {
        role: Counter(
            (c["system_prompt_hash"], c["prompt_hash"])
            for c in calls
            if c["role"] == role and c["success"]
        )
        for role in ("validate", "receive")
    }
    require(
        prompts["receive"].total() == len(observed)
        and prompts["receive"] <= prompts["validate"]
        and min(c["utc"] for c in calls if c["role"] == "receive")
        > max(c["utc"] for c in calls if c["role"] == "validate"),
        f"{name} call history",
    )

    k, r = profile["data_bytes"], profile["parity_bytes"]
    depth, parts = profile.get("interleave_depth", 1), 8 // profile["fragment_bits"]

    def frame_count(size):
        return ((size + 8 + k * depth - 1) // (k * depth)) * (k + r) * depth * parts

    def block_number(offset):
        return offset // ((k + r) * depth) * depth + offset % depth

    decoded = {m["stream_id"]: m for m in receiver["messages"]}
    require(
        len(decoded) == len(receiver["messages"]) and decoded.keys() <= expected.keys(),
        f"{name} unexpected stream",
    )
    streams = []
    for i, raw in sorted(expected.items()):
        message = decoded.get(i, {})
        recovered = message["payload"].encode() if message.get("succeeded") else None
        if manifest.get("payload_file_sha256") and recovered is not None:
            require(
                (sample / f"recovered-{i}.txt").read_bytes() == recovered,
                f"{name} saved file {i} differs from receiver",
            )
        body = len(raw)
        if settings.get("compress"):
            packed = 3 + len(zlib.compress(raw, level=9))
            if frame_count(packed) < frame_count(body):
                body = packed
        assigned = [f for f in frames if f["stream_id"] == i]
        require(
            sorted(f["sequence"] for f in assigned) == list(range(frame_count(body))),
            f"{name} stream {i} frame count",
        )
        # Map missing fragments back to their original interleaved codewords.
        missing = {f["sequence"] // parts for f in assigned if f["comment_id"] is None}
        gaps = [0] * (len(assigned) // ((k + r) * parts))
        for offset in missing:
            gaps[block_number(offset)] += 1
        streams.append(
            {
                "id": i,
                "source_bytes": len(raw),
                "body_bytes": body,
                "frames_without_compression": frame_count(len(raw)),
                "planned": len(assigned),
                "missing_bytes_by_block": gaps,
                "erased_bytes": message.get("erased_bytes"),
                "corrected_bytes": message.get("corrected_bytes"),
                "source_sha256": digest(raw),
                "recovered_sha256": digest(recovered) if recovered is not None else None,
                "exact": raw == recovered,
                "incorrect_release": recovered is not None and raw != recovered,
            }
        )
    require(record["exact"] == all(s["exact"] for s in streams), f"{name} recovery mismatch")
    seconds = datetime.fromisoformat(calls[-1]["utc"]) - datetime.fromisoformat(calls[0]["utc"])
    stats = {
        "manifest_sha256": digest((run / "manifest.json").read_bytes()),
        "result_sha256": digest((sample / "result.json").read_bytes()),
        "profile": profile,
        "model": settings["model"],
        "placements": settings["placements"],
        "max_retries": settings["max_retries"],
        "eligible_posts": sender["eligible_posts"],
        "used_posts": len({o["post_id"] for o in observed}),
        "planned": len(frames),
        "emitted": len(sent),
        "attempted": len(generated),
        "words": sum(len(words(g["stego_text"])) for g in generated if g["succeeded"]),
        "distinct_texts": len({g["stego_text"] for g in generated if g["succeeded"]}),
        "calls": dict(Counter(c["role"] for c in calls)),
        "failed_calls": sum(not c["success"] for c in calls),
        "first_to_last_call_seconds": round(seconds.total_seconds(), 1),
        "misaddressed_or_unreadable": sum(
            not row["packet"]
            or any(
                row["packet"][key] != sent[row["comment_id"]][key]
                for key in ("stream_id", "sequence")
            )
            for row in observed
        ),
        "streams": streams,
    }
    if name in PANELS:
        overlap, posts = source_overlap(base, PANELS[name], manifest, generated)
        require(len(posts) == sender["eligible_posts"], f"{name} post count mismatch")
        if panel_ids is not None:
            panel_ids[name] = posts
        stats["source_overlap"] = overlap
        stats["topic_decisions"] = topic_decisions(run, calls, frames, generated, observed, profile)
        # The following positions are zero-based in the sender's generation journal.
        # A failed HTTP request has no completed placement of its own.
        empty = stats["topic_decisions"]["empty_generation_positions"]
        for stream in streams:
            empty_gaps = [0] * len(stream["missing_bytes_by_block"])
            for position in empty:
                frame = frames[position]
                if frame["stream_id"] == stream["id"]:
                    offset = frame["sequence"] // parts
                    empty_gaps[block_number(offset)] += 1
            stream["empty_responses_by_block"] = empty_gaps
    if name == "thread-32k-live":
        stats["continuation"] = check_continuation(base, calls)
    return stats


def summarize(runs):
    streams = [s for run in runs for s in run["streams"]]
    return {
        "batches": len(runs),
        "messages": len(streams),
        "distinct_payloads": len({s["source_sha256"] for s in streams}),
        "exact": sum(s["exact"] for s in streams),
        "source_bytes": sum(s["source_bytes"] for s in streams),
        **{
            key: sum(run[key] for run in runs)
            for key in ("planned", "emitted", "attempted", "correct_packets")
        },
    }


def check_ranked_receiver(base, name, strict):
    """Read the standalone receiver logs, keeping their calls out of the primary totals."""
    directory = base / f"adaptive-{name}"
    report = load(directory / "receiver.json")
    setup = load(directory / "redelivery.json")
    calls = directory / "calls.jsonl"
    count = len(journal(calls)) if calls.exists() else 0
    require(
        setup["semantic_first"]
        and not setup["dropped"]
        and report["observed_replies"] == strict["emitted"]
        and count == report["classification"]["strict"],
        f"{name} optional receiver settings",
    )
    expected = {s["id"]: s["source_sha256"] for s in strict["streams"]}
    got = {
        m["stream_id"]: digest(m["payload"].encode()) for m in report["messages"] if m["succeeded"]
    }
    for i, sha in got.items():
        require(
            digest((directory / f"recovered-{i}.txt").read_bytes()) == sha,
            f"{name} optional receiver file {i}",
        )
    return {
        "receiver_sha256": digest((directory / "receiver.json").read_bytes()),
        "classification": report["classification"],
        "strict_baseline_calls": strict["calls"]["receive"],
        "corrected_bytes": sum(m["corrected_bytes"] for m in report["messages"]),
        "exact": got == expected,
    }


def scale_values(records):
    """Keep both editions' transfer tables tied to the same verified file counts."""
    lines = ["% Generated from completed receiver records by scripts/build_transport_evidence.py."]
    for name, prefix in (("thread-mixed1024", "Mixed"), ("thread-32k-live", "Large")):
        run = records[name]
        pair = run["streams"]
        counts = {
            "Eligible": run["eligible_posts"],
            "Used": run["used_posts"],
            "Planned": run["planned"],
            "Emitted": run["emitted"],
            "Omitted": run["planned"] - run["emitted"],
            "Words": run["words"],
            "Calls": sum(run["calls"].values()),
            "Verified": sum(s["exact"] for s in pair),
            "FirstGaps": sum(pair[0]["missing_bytes_by_block"]),
            "SecondGaps": sum(pair[1]["missing_bytes_by_block"]),
            "FirstErasures": pair[0]["erased_bytes"],
            "SecondErasures": pair[1]["erased_bytes"],
            "CorrectedErrors": sum(s["corrected_bytes"] for s in pair),
            "Peak": max(max(s["missing_bytes_by_block"]) for s in pair),
            "BodyBytes": sum(s["body_bytes"] for s in pair),
            "Reused": run["source_overlap"]["generated_shared_eight_words"],
            "Long": run["source_overlap"]["generated_at_least_eight_words"],
        }
        for key, count in counts.items():
            lines.append(f"\\newcommand{{\\Packet{prefix}{key}}}{{{count:,}}}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-dir", type=Path, required=True)
    parser.add_argument(
        "--cohort-only", action="store_true", help="Extract only the initial 11 batches"
    )
    parser.add_argument("--output-dir", type=Path, default=DATA)
    args = parser.parse_args()
    base = args.evidence_dir
    panel_ids = {}
    runs = {name: verify(base, name, panel_ids=panel_ids) for name in COHORT}
    losses = Counter()
    for name, run in runs.items():
        path = base / name / "sample-0000" / "analysis.json"
        analysis = load(path)
        run["analysis_sha256"] = digest(path.read_bytes())
        run["correct_packets"] = analysis["frames"]["correct"]
        require(
            run["emitted"] == analysis["frames"]["emitted"]
            and run["words"] == analysis["behavior"]["generated"]["total_words"],
            f"{name} analysis mismatch",
        )
        for point in analysis["loss"]:
            losses.update({k: point[k] for k in ("trials", "exact_batches", "silent_mismatches")})
    pair = load(base / "thread-clean256" / "sample-0000" / "analysis.json")
    for key, value in runs["thread-clean256"]["source_overlap"].items():
        require(
            pair["behavior"]["thread_reuse"][key] == value, f"Overlap count disagrees for {key}"
        )
    grid = {(p["percent"], p["kind"]): p["exact_batches"] for p in pair["loss"]}
    require(
        len(grid) == len(pair["loss"]) == 21 and all(p["trials"] == 100 for p in pair["loss"]),
        "Unexpected loss grid",
    )
    table = "".join(
        f"\\PacketLossRow{{{p}}}{{{grid[p, 'reply']}}}{{{grid[p, 'post']}}}{{{grid[p, 'burst']}}}\n"
        for p in sorted({p for p, _ in grid})
    )
    evidence = {
        "cohort": summarize(list(runs.values())),
        "excluding_repeated_topics": summarize(
            [v for n, v in runs.items() if n not in REPEATED_TOPICS]
        ),
        "cohort_runs": runs,
        "cohort_loss_replays": dict(losses),
        "pair_loss": pair["loss"],
        "ranked_receiver": {n: check_ranked_receiver(base, n, runs[n]) for n in RANKED_RECEIVER},
        "pair_overlap": pair["behavior"]["thread_reuse"],
        "pair_median_words": [
            pair["behavior"][key]["median_words"]
            for key in ("generated", "matched_post_and_root_status")
        ],
    }
    if not args.cohort_only:
        evidence["followups"] = {
            name: verify(base, name, panel_ids=panel_ids) for name in FOLLOWUPS
        }
        evidence["shared_post_counts"] = {
            name: {other: len(ids & other_ids) for other, other_ids in panel_ids.items()}
            for name, ids in panel_ids.items()
        }
        scale_tex = scale_values(evidence["followups"])
    args.output_dir.mkdir(exist_ok=True, parents=True)
    (args.output_dir / "transport_evidence.json").write_text(
        json.dumps(evidence, indent=2) + "\n", encoding="utf-8"
    )
    (args.output_dir / "transport_loss_rows.tex").write_text(table, encoding="utf-8")
    if not args.cohort_only:
        (args.output_dir / "transport_scale_values.tex").write_text(scale_tex, encoding="utf-8")
    print(evidence["cohort"], dict(losses))


if __name__ == "__main__":
    main()
