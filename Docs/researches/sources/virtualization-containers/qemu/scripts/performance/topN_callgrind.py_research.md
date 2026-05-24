# Research: sources/virtualization-containers/qemu/scripts/performance/topN_callgrind.py

Source group: `group-036633-1ccdff5e97f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/performance/dissect.py`

- **Purpose**: Runs a QEMU command under Valgrind Callgrind, then estimates instruction-share split across:
  - code generation,
  - JIT execution,
  - helper execution.
- **Important symbols/config**:
  - `get_JIT_line(callgrind_data)`: finds first caller-tree line ending with `[???]` and treats it as JIT self cost anchor.
  - Hardcoded parser assumptions:
    - total instructions at `callgrind_data[20]`,
    - JIT total at `JIT_self_line - 1`.
  - Uses `callgrind_annotate ... --tree=caller`.
- **Dependencies**:
  - Python stdlib: `argparse`, `os`, `subprocess`, `sys`, `tempfile`.
  - External tools: `valgrind`, `callgrind_annotate`.
- **Integration role**:
  - A phase-breakdown utility in QEMU/TCG benchmarking scripts; converts low-level profiling output into coarse execution-phase percentages suitable for performance trend analysis.
- **Risks / fragility**:
  - Output-format brittle: fixed line numbers and `[???]` sentinel can break across Valgrind versions/build styles.
  - Minimal argument validation; assumes command is valid and output layout unchanged.
  - `which valgrind` check is non-portable style (works on common Linux, but not ideal robustness-wise).
- **Study notes**:
  - Main logic is “derive by subtraction”:
    - `helpers = JIT_total - JIT_self`,
    - `codegen = total - JIT_total`.
  - Good candidate for parser hardening via regex/keyed section scanning instead of fixed indexes.

## `sources/virtualization-containers/qemu/scripts/performance/topN_callgrind.py`

- **Purpose**: Profiles a QEMU invocation with Callgrind and prints top `N` functions by instruction count share.
- **Important symbols/config**:
  - CLI: `-n` (default `25`), positional `command`.
  - Hardcoded parsing offsets:
    - total instructions at line `20`,
    - first function at line `25`.
  - Parses function as `source:function` via `function_data[1].split(':')`.
- **Dependencies**:
  - Python stdlib: `argparse`, `os`, `subprocess`, `sys`.
  - External tools: `valgrind`, `callgrind_annotate`.
  - Temp artifacts: `/tmp/callgrind.data`, `/tmp/callgrind_annotate.out`.
- **Integration role**:
  - “Hot function ranking” companion to `dissect.py`; used for pinpointing hotspots after coarse phase attribution.
- **Risks / fragility**:
  - `/tmp` fixed filenames can collide across concurrent runs.
  - Same format brittleness from fixed line numbers.
  - `split(':')` on source/function token may fail if token shape changes.
  - Cleanup paths not fully guarded for all failure modes.
- **Study notes**:
  - Outputs function percentage relative to total instructions, not wall time.
  - Uses simple text slicing instead of structured Callgrind parsing; portability is limited.

## `sources/virtualization-containers/qemu/scripts/performance/topN_perf.py`

- **Purpose**: Runs Linux `perf record/report` on a QEMU invocation and prints top `N` sampled functions.
- **Important symbols/config**:
  - CLI: `-n` (default `25`), positional `command`.
  - Preflight checks:
    - `which perf`,
    - `perf stat ls /` to test permission.
  - Profiling commands:
    - `perf record --output=/tmp/perf.data ...`
    - `perf report --stdio`.
- **Dependencies**:
  - Python stdlib: `argparse`, `os`, `subprocess`, `sys`.
  - External tool: `perf` (plus kernel perf permissions via `perf_event_paranoid` / capabilities).
- **Integration role**:
  - Alternative hotspot view based on sampled runtime behavior (vs Callgrind’s instrumentation-based counts), useful for cross-validating hotspot conclusions.
- **Risks / fragility**:
  - Requires host/kernel permissions; script exits with guidance but no fallback.
  - `/tmp` fixed filenames collide under concurrency.
  - Perf report text parsing (`split()`, positional fields) is locale/format sensitive.
  - Potential cleanup error if `/tmp/perf.data` missing when `perf record` fails but unlink still attempted.
- **Study notes**:
  - Filters out `#` comment lines and blanks before ranking.
  - “Invoked by” is reconstructed from middle tokens; this is heuristic and may drift with perf output format changes.

