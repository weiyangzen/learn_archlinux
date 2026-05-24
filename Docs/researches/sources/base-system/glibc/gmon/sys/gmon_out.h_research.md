# Research: sources/base-system/glibc/gmon/sys/gmon_out.h

Source group: `group-002289-9a8523e519a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/gmon/sys/gmon.h`

- **Purpose**: Core ABI/header for classic `gprof` runtime profiling in glibc. Defines in-memory profiling structures, sizing heuristics, profiler state constants, and startup/cleanup entry points.
- **Important symbols/configuration**:
  - `struct __bb` and `__bb_head`: basic-block profiling chain used by `gcc -a` instrumentation.
  - Sizing macros: `HISTFRACTION`, `HASHFRACTION`, `ARCDENSITY`, `MINARCS`, `MAXARCS`.
  - Data model: `HISTCOUNTER`, `ARCINDEX`, `struct tostruct`, `struct rawarc`, `struct gmonparam`.
  - State machine: `GMON_PROF_ON/BUSY/ERROR/OFF`.
  - Runtime APIs: `__monstartup`, `monstartup`, `_mcleanup`.
  - Kernel/sysctl-style constants: `GPROF_STATE`, `GPROF_COUNT`, `GPROF_FROMS`, `GPROF_TOS`, `GPROF_GMONPARAM`.
- **Dependencies**: `<features.h>`, `<sys/types.h>`; uses glibc declaration wrappers (`__BEGIN_DECLS`, `__THROW`).
- **Integration role**: Shared contract between profiling runtime code, instrumented program startup/shutdown paths, and gmon output generation (`gmon_out.h` format is referenced).
- **Risks / edge cases**:
  - Heuristic table sizing (`ARCDENSITY`, `MINARCS`) can underfit call graphs with many tiny functions.
  - `MAXARCS` guard prevents excessive memory growth but may cap pathological workloads.
  - Several fields/macros use `unsigned long`/pointer-sized assumptions; cross-ABI compatibility depends on matching producer/consumer logic.
- **Study notes**:
  - Focus on how `gmonparam` buffers (`kcount`, `froms`, `tos`) are allocated/populated.
  - Track tunable overrides mentioned in comments (`glibc.gmon.minarcs`, `glibc.gmon.maxarcs`) in runtime code.

## `sources/base-system/glibc/gmon/sys/gmon_out.h`

- **Purpose**: Defines on-disk `gmon.out` binary file format (header + tagged records) with minimal dependencies.
- **Important symbols/configuration**:
  - File identity/version: `GMON_MAGIC` (`"gmon"`), `GMON_VERSION` (`1`), `GMON_SHOBJ_VERSION` (`0x1ffff`).
  - `struct gmon_hdr`: fixed first record (`cookie`, `version`, spare words).
  - Record tags: `GMON_TAG_TIME_HIST`, `GMON_TAG_CG_ARC`, `GMON_TAG_BB_COUNT`.
  - Payload headers: `struct gmon_hist_hdr`, `struct gmon_cg_arc_record`.
- **Dependencies**: only `<features.h>`; intentionally avoids heavier includes.
- **Integration role**: Serialization contract consumed by profiling writers and analysis tools (`gprof`/compatible readers). Bridges runtime data from `gmon.h` structures into portable record stream.
- **Risks / edge cases**:
  - Fields stored as `char[]` (including pointer-sized addresses) require explicit endian/width handling by readers/writers.
  - Shared-object version constant indicates format branching; mismatched tooling may misparse newer/alternate records.
- **Study notes**:
  - Verify conversion helpers that pack/unpack integer/pointer values into these byte arrays.
  - Confirm record ordering/optionality in writer implementation (not defined here beyond tag scheme).

## `sources/base-system/glibc/gmon/sys/profil.h`

- **Purpose**: User-facing API/types for statistical PC sampling via `sprofil`, modeled after IRIX `sprofil(2)` with glibc-specific adjustments.
- **Important symbols/configuration**:
  - `struct prof`: segment descriptor (`pr_base`, `pr_size`, `pr_off`, `pr_scale`).
  - Flags enum: `PROF_USHORT` (default 16-bit bins), `PROF_UINT` (32-bit bins), `PROF_FAST` (documented no-op here).
  - API: `int sprofil(struct prof *profp, int profcnt, struct timeval *tvp, unsigned int flags)`.
- **Dependencies**: `<features.h>`, `<sys/time.h>`, `<sys/types.h>`.
- **Integration role**: Alternative/adjacent profiling interface to gmon call-graph profiling; configures sampling buffers and cadence for runtime/kernel-assisted profiling paths.
- **Risks / edge cases**:
  - ABI differences from historical IRIX types are intentional; callers assuming old widths may break.
  - `PROF_FAST` being ineffective can mislead performance expectations.
  - Multiple text-section support increases flexibility but raises caller responsibility for correct segment mapping.
- **Study notes**:
  - Inspect implementation for how `pr_scale` fixed-point math maps PCs into bins.
  - Check overflow-bin behavior (`pr_base==0`, `pr_scale==2`) handling and ordering logic.

