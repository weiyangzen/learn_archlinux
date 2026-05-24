# Research: sources/base-system/sudo/lib/iolog/regress/corpus/seed/timing/timing.7

Source group: `group-008260-3209230caff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/iolog/regress/corpus/seed/timing/timing.6`

### Purpose
Large seed corpus input for sudo’s iolog timing parser/regression fuzzing. It stress-tests parser robustness and timing/event handling across huge real-like traces.

### Important symbols/configuration
- Record format aligns with repo dictionary:
  - `[0-4] sleep_time num_bytes`
  - `5 sleep_time lines cols`
  - `7 sleep_time signum|sigabbrev`
- This file heavily uses:
  - Event `3` and `4` with byte-count payload fields.
  - Event `7` with `TSTP` / `CONT` signal abbreviations.
- Decimal separator is expected as `"."` in parser closures (`closure.decimal = "."` in fuzz/test code).

### Dependencies
- Consumed by `iolog_read_timing_record()` via iolog timing parser path.
- Referenced by regress/fuzz harnesses and corpus seeding under:
  - `.../regress/fuzz/fuzz_iolog_timing.c`
  - `.../regress/fuzz/fuzz_iolog_timing.dict`
- Semantics also exercised indirectly by filter tests that branch on parsed `timing.event`.

### Integration role
- Acts as high-entropy corpus material to keep parser behavior stable under:
  - Very long files
  - Repeated signal transitions (`TSTP`/`CONT`)
  - Mixed event types and varied byte counts
  - Wide delay ranges (very small to very large intervals)
- Supports regression against crashes, parse desynchronization, and event/state handling bugs.

### Risks
- If parser assumptions tighten, this seed can fail unexpectedly due to edge timing patterns or unusual event sequencing.
- Large size can hide minimal repro cases; debugging failures may require reduction.
- Signal records (`event 7`) with long pauses are sensitive areas for state-machine regressions.

### Study notes
- Start from `fuzz_iolog_timing.dict` for canonical line schema.
- Cross-check parser consumers (e.g., filter test) to understand which events affect downstream logic (`TTYIN`/`TTYOUT` handling vs ignored events).
- For triage, reduce this file around first failing offset; many repeated motifs make delta-debugging practical.

---

## FILE: `sources/base-system/sudo/lib/iolog/regress/corpus/seed/timing/timing.7`

### Purpose
Small focused seed for timing parser, specifically exercising signal stop/continue transitions in a compact sequence.

### Important symbols/configuration
- Contains:
  - Event `3`/`4` timing+length lines.
  - Event `7` lines with `TSTP` then `CONT` (twice).
- Uses same decimal convention (`.`) as parser setup.

### Dependencies
- Same timing parser stack as `timing.6` (`iolog_read_timing_record`).
- Schema governed by `fuzz_iolog_timing.dict` signal/line definitions.

### Integration role
- Minimal regression case for signal-event parsing and ordering.
- Useful as a quick sanity input before large corpus seeds.

### Risks
- Small inputs may not expose long-run state bugs, but they are critical for catching strict-format regressions quickly.
- If signal token handling changes (`TSTP`/`CONT` abbrev parsing), this seed should fail early.

### Study notes
- Use this file first when validating parser changes touching event `7`.
- Good candidate for unit-style parser stepping/logging because event flow is short and interpretable.

