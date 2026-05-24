# Research: sources/base-system/nftables/tests/monitor/run-tests.sh

Source group: `group-004189-3a1fdd037e5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [README](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/monitor/README)
- **Purpose**: Defines the monitor testsuite contract for `nft monitor` output validation against known inputs using `.t` testcase files and `run-tests.sh`.
- **Testcase model**:
  - `I` lines: input commands; consecutive `I` lines are one transaction.
  - `O` lines: expected standard-syntax monitor output.
  - `J` lines: expected JSON monitor output.
  - `O -`: shortcut meaning “reuse prior input lines as expected output” (standard syntax only).
  - Empty / `#` lines ignored.
- **Execution semantics**: Script alternates input/output sections, runs `nft monitor` in background, feeds commands via `nft -f`, then diffs captured monitor output vs expected output; flushes ruleset between testcases.
- **Configuration knobs**: JSON mode (`-j`) flips which expectation lines are active (`J` vs `O`).
- **JSON normalization rule**: Handle IDs are normalized to `0` before comparison; expected JSON must include handle fields with `0`.
- **Dependencies**: `nft`, shell, diff tooling, temp files; behavior depends on netlink event timing.
- **Integration role**: Human-readable spec for authors of monitor tests and for understanding why the runner has delays and JSON post-processing.
- **Risks/limitations**: Explicit race-condition sensitivity from background monitor startup/event processing; correctness depends on delay tuning and deterministic output formatting.
- **Study notes**: When adding tests, ensure prerequisites are explicitly created in the testcase and remember transaction grouping by consecutive `I` lines.

## [run-tests.sh](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/monitor/run-tests.sh)
- **Purpose**: End-to-end harness executing monitor/echo variants across standard+JSON syntaxes, parsing `.t` files, comparing actual vs expected output, and aggregating failures.
- **Important symbols/configuration**:
  - `nft=${NFT:-...}`: override nft binary via env `NFT`; `-H/--host` forces system `nft`.
  - Modes:
    - Variants: `echo` (`-e`) and `monitor` (`-m`), default both.
    - Syntaxes: `standard` (`-s`) and `json` (`-j`), default both.
  - Namespace isolation: `unshare -n` by default; disable with `--no-netns`.
  - Requires root (`id -u` check); exit `77` if not root.
  - Temp workspace with `trap` cleanup and `nft flush ruleset`.
- **Core functions**:
  - `monitor_run_test`: run `nft -nn monitor [vm json]` in background, execute commands, kill monitor, optional JSON handle normalization, diff results.
  - `echo_run_test`: run `nft -nn -e` (or `-j`), massage JSON framing, normalize handles, diff results.
  - Output builders:
    - `monitor_output_append` handles `-` shortcut.
    - `echo_output_append` only keeps `add|replace|insert` and has replace-specific fallback.
  - `json_output_filter`: `sed` rewrite of `"handle": <num>` to `0`.
  - `run_testcase`: parses `I/O/J/#` lines, segments runs, dispatches `${variant}_run_test`.
- **Dependencies**: `bash`, `nft`, `unshare`, `mktemp`, `diff`, `grep`, `sed`, `readarray`, `kill`, `wait`.
- **Integration role**: Operational implementation of README semantics; supports both monitor stream validation and echo-output validation from same testcase corpus.
- **Risks/bugs to watch**:
  - Timing races mitigated with fixed `sleep 0.5`; still flaky under load/slow CI.
  - Parser uses `read dir line`; leading/trailing whitespace or unusual formatting in `.t` lines may be fragile.
  - Potential script defect: inside `run_testcase`, there is a stray `$run_test` command after `${variant}_run_test` in one branch, which can trigger “command not found” noise or unexpected behavior.
  - JSON post-processing assumes specific one-line framing (`{"nftables": [...]}`); format changes could break comparisons.
- **Study notes**:
  - If failures are intermittent, investigate sleep timing and monitor startup ordering first.
  - For new JSON tests, ensure expected lines include normalized handle fields (`0`) and match echo JSON flattening behavior.

