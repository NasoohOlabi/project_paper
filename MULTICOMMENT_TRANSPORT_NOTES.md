# Multi-comment transport and recorded example

The seven-comment example records one version of the ordered-reference format. The newer packet path separates simultaneous messages across posts. Its headers, padding, and error correction have a different cost. The two examples use separate evidence files.

## Packets across posts

The two editions share the following sources for the packet study.

- `sections/packet_method.tex` derives the planned reply count from the body size, header, block dimensions, interleaving depth, and fragment width. The implementation is in the backend's `src/workflows/utils/transport_codec.py` and `src/workflows/pipelines/transport.py`.
- `sections/packet_evaluation.tex` covers the first eleven completed batches. The 100 deletion patterns in each table cell reuse stored receiver decisions. The optional ranking pass reuses four batches without further deletions. Its calls are excluded from the primary receiver totals.
- `sections/packet_scale.tex` covers two subsequent batches with file inputs. The uncompressed two-file 32 KiB check used a deterministic topic lookup. Its evidence is the backend's `src/tests/test_multiframe_transport.py::test_two_uncompressed_32k_messages_with_missing_posts` and the saved `paired-large.txt` test output. Keep that check separate from transfers involving actual model calls.

To rebuild the shared evidence from completed records, run this command in the paper repository.

```powershell
python scripts/build_transport_evidence.py --evidence-dir ../.transport-local/transport-20261226
```

The script reads local records without contacting a model, publishing comments, resampling loss, or modifying the experiments. It verifies the source files against their manifests and compares saved receiver output with each input byte for byte. It checks post and reply counts, the ordering and prompt identities of the classification calls, and the original archived text used for phrase-overlap counts. File digests and aggregate measurements go to `common/data/transport_evidence.json`. Both editions use `common/data/transport_loss_rows.tex` and `common/data/transport_scale_values.tex`. The paper builds from these files without requiring access to the private journals.

Each generation gap is a planned position with no accepted reply. A sender reporting incomplete emission can therefore coexist with exact file recovery. Unknown erroneous bytes consume twice the parity of missing bytes, with a separate limit in each block. The published word totals count only emitted replies, using case-folded word tokens. Request totals include generation, sender validation, and fresh reception. Elapsed time in the evidence measures the interval from the first to the last logged call, including pauses and periods with concurrent work.

The three larger panels use one placement per position. For each accepted reply the extractor locates the last sender check for that position, matches the receiver observation by reply identifier, recomputes both prompt hashes from the saved strings, and compares numeric topic indices. Two identical prompts remain two separate observations. A change between a bare number and the same number prefixed with `idx:` counts only as a formatting change.

The compressed pair had two interrupted HTTP requests, one during generation and one during sender validation. The first restart produced 40 consecutive empty answer fields. These remain in the journal and account for one missing byte per block across the two streams. After the second reload, `resume_inference.py` continued validation from the last saved three-candidate response with the matching prompt and applied non-thinking mode to subsequent requests individually. The extractor reads this launcher's digest, `checkpoints/thread-32k-live-5061/turns.jsonl` and `thread-32k-request-mode.jsonl` in the evidence directory. It checks both continuations against the recorded calls. All prompt and message text stays in the local study directory.

## Repeated transfers and alternate readings

The follow-up extends both manuscripts in the same places.

- `sections/packet_replay.tex` reuses the recorded unequal and compressed transfers. The two readers face the same 39,603 deletion patterns on the compressed transfer. The depth comparison holds the gaps and the single rejected Bonsai reply fixed. The uniform-subset calculation counts cases within the sufficient correction bound. The decoder also succeeded in one sampled case outside it.
- `sections/packet_validity.tex` reports the 30 new batches, the distribution by archive, the optional sender pass, conversation changes, ordinary replies and the blinded comparison of writing. Each new batch contains 28 different posts and two eight-byte files. A complete batch requires two exact matches. The pilot revisits the original gaps. The four alternate-reader controls overlap the 30 batches.
- `sections/packet_tables.tex` defines six tables in each language. The two editions read the same counts, intervals and denominators from `common/data/transport_validity_values.tex`. The paired controls use 23 completed shortening batches and 22 completed ordinary-activity batches. A release of even one file counts as a false release with no message present.
- `common/figures/packet_pairing.tex` groups the 28 byte positions of a failed file from `files.csv` by how many replies the sender accepted at each position. The example uses 15 complete bytes, ten unpaired halves and three empty positions. It shows the counts without reproducing the physical order or which half was absent.

From `project_paper`, verify the portable summary and generated cells without private inputs or model calls.

```powershell
python scripts/build_transport_validity.py --check
```

To reproduce the summary and cells from the saved exports on the original machine, run the following command. Omitting `--check` regenerates the JSON and LaTeX. Use `--output-dir` for a separate copy.

```powershell
python scripts/build_transport_validity.py `
  --archive ../.transport-local/validity-20261227/transport-tables.zip `
  --supplement-dir "$env:LOCALAPPDATA\stego-transport\validity-20261227" `
  --check
```

The exporter reconciles the 1,094 condition rows, source file counts, paired control membership, whole-byte deficits, reader and repair audits, reviewer denominators and all 21 loss conditions. Its supplementary inputs are `loss-audit.json` and the five aggregate `interleaving/depth-*.json` results. The source digests travel with `common/data/transport_validity.json`. The archive SHA-256 is `3869d41793925111e7a4e618fc0a2e0c2a9948c738ca8f4699de494d4d693b00`. The portable check reads this summary and verifies the generated cells. Only the full command reconciles the snapshot with the source files.

The local transfer protocol, amendments for the time limit and the hosted reader, and post-hoc pilot are recorded in the sibling backend under `docs/reports/2026-12-27-transport-*.md`. See `docs/results/2026-12-27-transport-readers.md` for the separate assembler and deletion audits. No raw comments, message contents, local answering keys or hosted prompts are included in these new paper tables or their data file.

### JavaHelp diagnostic and single-batch post-fix verification

Inspecting the raw 30-batch replication logs (`validity-20261227/replication/*/turns.jsonl` and `generation.jsonl`) showed identical encode prompts across archives, with News averaging 48.6/56 accepted halves per file (1,459/1,680 = 86.8\%) and JavaHelp averaging 42.3/56 (1,268/1,680 = 75.5\%)—just below the 44/56 (78.6\%) four-bit pigeonhole threshold guaranteeing at least 16 complete bytes. JavaHelp produced 1,169 candidate topic-validation mismatches versus 394 in News (475/885 = 53.7\% of misdecoded validation calls selected a topic from the parent comment chain) and contained more single-word topics (68 vs. 2), raw URLs (4.2\% vs. 1.3\%), code-like lines (11.9\% vs. 1.2\%), and near-duplicate peer topics at content-word Jaccard >= 0.35 (6.6\% vs. 3.0\%).

Backend revisions in `stego-side-wing`:
- `src/workflows/pipelines/gen_angles.py`: strip fenced/indented code blocks and leading `>` markers; filter extractive candidates with `_is_anchorable_sentence` (24..220 chars, >=4 alphabetic words outside URLs, rejecting syntax-heavy code lines and unguarded short fallbacks).
- `scripts/prepare_transport_posts.py`: enable deterministic `tangent_db` (`v1`) Jaccard deduplication (`--max-angle-similarity 0.35`) by default.
- `src/workflows/pipelines/transport.py` and `scripts/run_transport_eval.py`: add optional `repair_margin_bytes` (`--repair-margin-bytes`) to target $k+m$ complete bytes in targeted roster repair.

Live single-batch diagnostic check (`$env:LOCALAPPDATA\stego-transport\javahelp-fix-check-batch00\run\sample-0000\result.json`, Bonsai 27B): re-preparing `batch-00` reduced topics from 489 to 457 and disqualified `6winbf` (7 topics / 5 bits), replaced with `100agkx` from `javahelp_cleaned`. First-pass acceptance rose from 77/112 (68.8\%, 0/2 files, both 15/28 bytes) to 93/112 (83.0\%, 2/2 exact files at 18/28 and 21/28 complete bytes, 93/93 valid packets, 0 corrections, 0 wrong files, 0 repair attempts used with `--repair-attempts-per-byte 2 --repair-margin-bytes 2`). This is reported strictly as a single-batch diagnostic ($n=1$) without altering the 30-batch baseline values.

## Ordered-reference implementation at the time of the example

- `stego-side-wing/src/workflows/utils/stego_codec.py`: `build_multi_frame_stream`, `parse_multi_frame_stream`, gamma coding, CRC over the ASCII bit string, shared dictionary, and exact decompression.
- `stego-side-wing/src/workflows/pipelines/stego_multiframe.py`: planning over candidate carrier counts, invertible choice budgets, contextual topic construction, and final padding.
- `stego-side-wing/src/workflows/pipelines/receiver.py`: ordered frame collection, candidate joining, count/length checks, CRC rejection, unique payload selection, and decompression. Ordered carrier references are supplied; the header does not discover public comments automatically.

The recorded stream is `fixed_prefix || version || gamma(N) || gamma(L) || prepared_payload || CRC32`. Its 16-bit prefix `1010010110100101` is a fixed recognizer. It does not select among 65,536 registered formats. The receiver also accepts a legacy count/length stream, marked without integrity verification. UTF-8, character-span pointers and prefix-tree pointers describe the payload representation. New dictionary-pointer streams use version `11` to check the reconstructed text as well as the transmitted bits. The recorded example uses version `10` and retains its original accounting.

Single-comment selection does not automatically receive the multi-comment assembly header. The selected transport mode determines overhead; even a one-carrier result from the multi-comment planner uses its own framing. Count and length information can be agreed differently in another protocol, and the exact marker length is not established as optimal. No backend redesign is claimed or applied.

## Recorded one-message example

Sample 0 of the saved source-excerpt batch contains one 40-byte message. It is a dictionary-source excerpt, which explains the exact compression match. The seven carriers share prepared inputs and supplied order; they are not seven independent messages. Recorded sender and receiver topic selections agree in all seven carriers.

The reproduced arithmetic is:

- Original text: 40 UTF-8 bytes / 320 storage bits, including one newline and a trailing space.
- Exact compressed representation: 31 bits, using the text-span codec.
- Prefix: 16 fixed bits + 2 version bits + 5 count bits for seven comments + 9 length bits for 31 prepared bits = 32 control bits for the whole message.
- Separate CRC: 32 bits. Total transport overhead: 64 bits. Complete stream: 95 bits.
- Seven 15-bit carriers: 105 bit positions. The last contains five remaining CRC bits and ten padding zeros.
- The first carrier holds recognition-prefix bits, demonstrating that header fields use the same linguistic choices and can cross comment boundaries.

The source trace and hashes are in `common/data/multicomment_example.json`; shared macros and row data are in `common/data/multicomment_example_values.tex`. No fresh language-model response or live-platform delivery was tested.

## Reproduce the accounting

From `stego-side-wing`, using its existing environment:

```powershell
uv run --no-sync python ../project_paper/scripts/build_multicomment_example.py `
  --run-dir metrics/e2e_runs/oppression25_fresh_20261003T113428Z `
  --diagnosis metrics/recovery_diagnosis/oppression25_20261003/report.json
```

The script rebuilds the actual framed stream, compares it with saved slices, parses the recorded receiver bits with CRC/padding checks, rebuilds the shared dictionary from public inputs, and verifies exact decompression. It writes only paper evidence files. Source records are read-only.

## Checks from the original example revision

Both XeLaTeX builds passed (English 50 pages; Arabic 77 pages). The dedicated methodology, example, tables, and adjoining pages were rendered and visually inspected in both languages. The Arabic receiver-input table was kept after its introducing subsection. Citation/reference checks passed; the four previously checked result-table bodies retain their numeric values. Both abstracts remain unchanged. The example replay passed with all seven saved receiver selections and exact recovery of the 40 original bytes, including whitespace. This replays saved outcomes rather than retesting model determinism or live delivery.
