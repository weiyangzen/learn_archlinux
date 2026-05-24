# Research: sources/multimedia/sof/tools/debug_stream/debug_stream.py

Source group: `group-026145-da1100e981ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/debug_stream/debug_stream.py`

### Purpose
Host-side Python tool to read SOF DSP debug-stream data (from debugfs file or direct `cavstool` window access), decode per-CPU circular-buffer records, and print:
- thread/load telemetry (`RECORD_ID_THREAD_INFO`)
- text log messages (`RECORD_ID_TEXT_MSG`)

### Important Symbols / Configuration
- `DEBUG_STREAM_PAYLOAD_MAGIC = 0x1ED15EED`: slot validity marker.
- `DEBUG_SLOT_SIZE = 4096`: expected slot read size.
- ctypes protocol structs:
  - `DebugStreamHdr`, `DebugStreamSlotHdr`, `DebugStreamSectionDescriptor`
  - `CircularBufHdr`
  - record-level: `DebugStreamRecord`, `CPUInfo`, `ThreadInfo`, `TextMsg`
- `RecordPrinter`: dispatches decoding by record `id`.
- `CircularBufferDecoder`: handles wrapped reads, seqno tracking, catch-up/backfill, polling, and error counting.
- `DebugStreamDecoder`: validates slot header/descriptors, owns per-section decoders, polls all sections.
- CLI params:
  - `--update-interval` (default `0.01s`)
  - `--debugstream-file` (default `/sys/kernel/debug/sof/debug_stream`)
  - `--direct-access-slot` (default `-1`, enables cavstool path)

### Dependencies
- Standard library: `argparse`, `ctypes`, `time`, `sys`, `os`, `logging`.
- Runtime external module: `cavstool` (imported in `cavstool_main_loop`).
- Runtime environment:
  - debugfs file path or
  - device register/window access (likely root / device availability required).

### Integration Role
- Developer diagnostics utility in SOF tooling.
- Consumes DSP-exposed debug window protocol with minimal DSP-side synchronization (host-side polling design).
- Bridges low-level binary telemetry into human-readable per-CPU output for debugging/perf analysis.

### Risks / Weak Spots
- Tight polling default (`0.01s`) can increase host CPU usage.
- Binary parsing via `ctypes` + pointer arithmetic is fragile; correctness depends on exact layout/alignment and protocol stability.
- `decode_past_records()` is recursive; pathological history depth could stress recursion limits.
- Heuristic validation (`header.id > 100`, size bounds) may reject future protocol extensions.
- Hidden global coupling: `main_f()` uses `time.sleep(args.update_interval)` in one path instead of `my_args`.
- Potential formatting/style inconsistency (tab indentation in `main_f` early return line).

### Study Notes
- Data-flow to learn first: `main_f/cavstool_main_loop -> DebugStreamDecoder.get_descriptors() -> catch_up_all() -> poll()/check_slot()`.
- Protocol safety mechanisms: magic check, section-count check, descriptor sanity checks, seqno continuity checks, bounded error recovery (`error_count > 3` resets per-section decoder).
- Record framing detail: record size is in words (`size_words`), with circular wrap handling for both headers and payloads.


