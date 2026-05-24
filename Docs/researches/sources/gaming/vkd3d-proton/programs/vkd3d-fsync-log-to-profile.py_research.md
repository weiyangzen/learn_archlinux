# Research: sources/gaming/vkd3d-proton/programs/vkd3d-fsync-log-to-profile.py

Source group: `group-018339-c6a0a37be850`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/programs/meson.build`
- **Purpose**: Meson entrypoint for `programs/`; it only delegates to three subdirectories.
- **Important symbols/config**: `subdir('vkd3d-compiler')`, `subdir('vkd3d-hlsl-build')`, `subdir('vkd3d-rs-parse')`.
- **Dependencies**: Meson build system; assumes those subdirs exist and each has its own `meson.build`.
- **Integration role**: Wires CLI/tooling components into the repo build graph.
- **Risks**: Minimal logic here; failures will usually surface as missing subdir/build definition errors in child projects.
- **Study notes**: Real build options/targets are defined in the three referenced subdirectories, not this file.

### `sources/gaming/vkd3d-proton/programs/perf-script-to-profile.py`
- **Purpose**: Converts `perf script` output into VKD3D queue-profile trace events (`ph: "X"`) for timeline correlation with D3D12/VKD3D profiling JSON.
- **Important symbols/config**:
  - `ThreadState`: coalesces sampled symbols into duration spans.
  - Idle detection heuristic: gap `> 1.5 * (1/rate)` triggers event flush.
  - CLI: `--rate`, `--start`, `--end`, `--filter-tids`, positional `profile`.
  - Invokes `perf script -F trace:sym,tid,time --ns -i <perf.data>`.
- **Dependencies**: Python stdlib + external `perf` command; input format tightly coupled to `perf script` field layout.
- **Integration role**: Post-processing bridge from Linux CPU sampling data into Chromium-trace-like fragments that can be appended to `VKD3D_QUEUE_PROFILE` output.
- **Risks**:
  - Fragile parsing by fixed columns (`comm` first 16 chars + positional tokens).
  - Assumes specific `perf script` format/fields and cycle column semantics.
  - Idle-gap heuristic may misclassify long sampling gaps or scheduler behavior.
- **Study notes**:
  - Timestamps are converted to microseconds (`* 1e6`) and emitted as absolute trace times.
  - Event names encode DSO, symbol, and accumulated cycles for readability.

### `sources/gaming/vkd3d-proton/programs/vkd3d-fsync-log-to-profile.py`
- **Purpose**: Parses Proton/Wine fsync debug logs into trace events describing wait spans, signal points, and selected `NtReadFile` markers.
- **Important symbols/config**:
  - Regex extractors: `find_wait`, `find_wake`, `find_wake_timeout`, `find_set_event`, `find_release_sem`, `find_nt_read_file`, `find_threadname`.
  - State maps: `thread_id_to_name`, `sleep_states`, `signal_cause`.
  - CLI: `--start`, `--duration`, positional `log`; uses microsecond filtering window.
  - Emit helpers: `print_json_wait` (`ph:"X"`), `print_json_signal`/`print_nt_read_file` (`ph:"i"`).
- **Dependencies**: Python stdlib; requires specific PROTON_LOG/WINEDEBUG format with fsync + microsecond timestamps.
- **Integration role**: Adds synchronization/wait context to queue-profile timelines for CPU-side stall attribution.
- **Risks**:
  - Very format-sensitive regexes; log format drift can silently reduce matches.
  - Throws exceptions on inconsistent wait/wake state (good for correctness, brittle for noisy logs).
  - `NtReadFile` argument indexing assumes stable call-string layout.
- **Study notes**:
  - Correlates wakeups to prior signalers via handle map (`signal_cause`) to annotate causality.
  - Includes waits crossing window boundaries if start or end is in range.

### `sources/gaming/vkd3d-proton/programs/vkd3d-profile.py`
- **Purpose**: Reads VKD3D binary profiling blobs (fixed 64-byte records) and prints human-readable counters/timing.
- **Important symbols/config**:
  - `ProfileCase(name, iterations, ticks)`.
  - Record format: `ticks` (u64), `iterations` (u64), ASCII name in remaining bytes.
  - CLI: `--divider`, `--per-iteration`, `--name`, `--sort`, `--delta`, positional `profile`.
  - Validation: rejects invalid blocks; prevents negative values after delta subtraction.
- **Dependencies**: Python stdlib; binary format contract with VKD3D profiler output.
- **Integration role**: Primary offline inspector for aggregated profiling counters and comparative runs (`--delta`).
- **Risks**:
  - Assumes native-endian unpack (`'=Q'`): portability depends on writer using same layout.
  - `--divider` and `--per-iteration` math can hide outliers if divisor/counter meaning is misunderstood.
- **Study notes**:
  - Output timing is in Kcycles (`ticks / 1000.0`), not wall-time.
  - `--name` acts as exact-match filter, not substring/regex.

### `sources/gaming/vkd3d-proton/programs/vkd3d-timestamp-profile.py`
- **Purpose**: Compares two timestamp-profile CSVs and ranks PSOs by regression dimensions (per invocation/frame/dispatch and total contribution).
- **Important symbols/config**:
  - `ProfileCase(type, hashes, total_time, non_ps_invocations, ps_invocations, count, root_signature_hash)`.
  - `ProfileMeta(psos, frame_count)`.
  - CSV assumptions: `row[1] == 'SWAPCHAIN'` carries frame count; PSO key is `row[1]`.
  - CLI: `--first`, `--second`, `--count`, `--type`, `--threshold`.
- **Dependencies**: Python stdlib `csv`; strict CSV column ordering from VKD3D timestamp profiler export.
- **Integration role**: Regression triage tool to identify which PSOs got slower and along which normalization axis.
- **Risks**:
  - Division by zero possible if invocation/count fields are zero (not guarded after initial filter).
  - Sort key `e[2]/e[1]` can blow up if baseline metric is zero.
  - Likely bug: “Per Dispatch Analysis” prints `per_frame_analysis` instead of `per_dispatch_analysis`.
  - PSO dictionary keyed by `row[1]` may overwrite duplicates if key is not unique in source CSV.
- **Study notes**:
  - Threshold is in seconds (`total_time` raw units), printed as microseconds in reports.
  - Only PSOs present in both CSVs are compared; missing/new PSOs are ignored.

