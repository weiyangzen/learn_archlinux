# Research: sources/graphics/mesa/src/freedreno/perfcntrs/freedreno_perfcntr.c

Source group: `group-020938-de4977750e91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/perfcntrs/fd2_perfcntr.c`
- **Purpose:** Gen2 (a2xx) perf-counter backend translation unit; appears to rely on generated content rather than handwritten logic.
- **Important symbols/config:** Includes `a2xx_perfcntrs.json.h`, which is likely where `a2xx_perfcntr_groups`/countables are emitted.
- **Dependencies:** `common/fd2_hw.h`, `freedreno_perfcntr.h`, and `util/u_math.h` (possibly needed by generated macros).
- **Integration role:** Feeds `fd_perfcntrs()` gen2 dispatch in `freedreno_perfcntr.c`.
- **Risks:** Tight coupling to generated JSON header and HW register definitions; regeneration drift can silently break selector/register mapping.
- **Study notes:** Inspect `a2xx_perfcntrs.json.h` for actual group/counter definitions and selector semantics.

### `sources/graphics/mesa/src/freedreno/perfcntrs/fd5_perfcntr.c`
- **Purpose:** Gen5 (a5xx) perf-counter table carrier with generated definitions.
- **Important symbols/config:** `a5xx_perfcntrs.json.h` is expected to define a5xx groups/countables.
- **Dependencies:** `common/fd5_hw.h`, `freedreno_perfcntr.h`.
- **Integration role:** Used by `fd_perfcntrs()` case `fd_dev_gen == 5`.
- **Risks:** Register enum/header mismatch risk across XML/JSON generation and kernel/hardware expectations.
- **Study notes:** Validate counter group names/selector IDs against generated header before adding tooling assumptions.

### `sources/graphics/mesa/src/freedreno/perfcntrs/fd6_perfcntr.c`
- **Purpose:** Gen6 (a6xx) perf-counter definitions via generated header.
- **Important symbols/config:** `a6xx_perfcntrs.json.h`; includes math/half-float helpers likely required by generated code paths.
- **Dependencies:** `fd6_hw.h`, `freedreno_perfcntr.h`, `util/half_float.h`, `util/u_math.h`.
- **Integration role:** Source for `fd_perfcntrs()` case `fd_dev_gen == 6`.
- **Risks:** Same generated-data correctness risk; a6xx/a7xx shared hw header naming can confuse maintenance if assumptions leak across gens.
- **Study notes:** Check whether generated a6xx counters encode special enable/clear behavior used by `fdperf`.

### `sources/graphics/mesa/src/freedreno/perfcntrs/fd7_perfcntr.c`
- **Purpose:** Gen7 (a7xx) adds substantial **derived counter** framework on top of raw perf counters.
- **Important symbols/config:**
- `a7xx_derived_counter_perfcntrs[]` maps internal derived-counter enum IDs to `{fd_perfcntr_counter*, countable}` pairs.
- Macro system (`DERIVED_COUNTER`, `DERIVED_COUNTER_PERFCNTRS`, list/declare helpers) generates derive functions and metadata compactly.
- `safe_div()` returns bit-pattern of `double` in `uint64_t`; `percent()` returns bit-pattern of `float` packed into low 32 bits.
- Categories are string constants (`GPU_GENERAL`, `GPU_STALLS`, `GPU_LRZ`, etc.).
- `a7xx_generate_derived_counter_collection()` builds enabled perfcntr set/map and fills derivation context (`number_of_usptp`, `number_of_alus_per_usptp`).
- **Dependencies:** `a7xx_perfcntrs.json.h` (raw counters/countables), `fd6_hw.h`, `freedreno_perfcntr.h`, `u_math`.
- **Integration role:** Only generation currently wired for `fd_derived_counters()` and `fd_generate_derived_counter_collection()` dispatch (gen7 in `freedreno_perfcntr.c`).
- **Risks:**
- Bit-casting numeric results into `uint64_t` requires strict consumer-side interpretation via `fd_perfcntr_type`; misuse will produce nonsense values.
- Some formulas encode hardware-specific assumptions (`CP_NUM_PREEMPTIONS / 2`, fixed ALUs per USPTP = 128).
- Several counters intentionally disabled (capacity/unsupported paths), so UI/API completeness is partial.
- Potential underflow in expressions like `SP_ANY_EU_WORKING_FS_STAGE - SP_ANY_EU_WORKING_CS_STAGE` if assumptions fail.
- **Study notes:** Trace where derived results are decoded/rendered to verify type handling (`DOUBLE`/`PERCENTAGE` reinterpretation).

### `sources/graphics/mesa/src/freedreno/perfcntrs/fd8_perfcntr.c`
- **Purpose:** Gen8 (a8xx) raw perf-counter table carrier via generated header.
- **Important symbols/config:** `a8xx_perfcntrs.json.h`.
- **Dependencies:** `fd6_hw.h`, `freedreno_perfcntr.h`, `u_math`.
- **Integration role:** Compiled into library, but runtime dispatch in `fd_perfcntrs()` currently has no gen8 case.
- **Risks:** Dead/unreachable support path unless dispatcher is updated; may indicate in-progress enablement.
- **Study notes:** Reconcile with `freedreno_perfcntr.c` switch to confirm intended rollout stage.

### `sources/graphics/mesa/src/freedreno/perfcntrs/fdperf.c`
- **Purpose:** Interactive/dump CLI (`fdperf`) for selecting, sampling, and displaying freedreno HW perf counters.
- **Important symbols/config:**
- `MAX_CNTR_PER_GROUP=24`, `REFRESH_MS=500`.
- `counter_group` tracks selected countables, sampled values/deltas, and invalidation state.
- Uses CP group counter 0 as reserved GPU frequency source (`PERF_CP_ALWAYS_COUNT`).
- Persisted config in `fdperf.cfg` via libconfig, keyed by sanitized device name.
- **Dependencies:** DRM/freedreno userspace interfaces, curses UI, libconfig, devicetree helper (`freedreno_dt.*`), mapped MMIO via `/dev/mem`.
- **Integration role:** Tooling consumer of `fd_perfcntrs()` data; writes selector registers through ringbuffer packets (gen2-4 `PKT0/PKT3`, gen5-7 `PKT4/PKT7`) and reads counter registers directly from mapped IO.
- **Risks:**
- Counter rollover math `delta()` appears off-by-one on wrap (`UINT64_MAX - a + b` misses `+1`).
- Initial non-frequency selector defaults to `select_val = j`, assuming selector encoding matches index.
- Privileged and platform-sensitive path (`/dev/mem`, DT crawl); fragile outside expected Android/Linux setups.
- Heuristic cycle visualization based on label substring (`"CYCLE"`, `"BUSY"`, `"IDLE"`) can misclassify metrics.
- **Study notes:** Good reference for packet-level register programming flow and practical counter invalidation detection.

### `sources/graphics/mesa/src/freedreno/perfcntrs/freedreno_dt.c`
- **Purpose:** Devicetree crawler + `/dev/mem` mapper to locate GPU register aperture and power-level frequencies.
- **Important symbols/config:**
- Global `dev` cache stores dt node, address/size cells, base/size, min/max freq.
- `find_device()` scans `/proc/device-tree` for compatible strings and parses `reg`.
- `find_freqs()` walks `qcom,gpu-pwrlevels` and reads `qcom,gpu-freq`.
- Public API: `fd_dt_find_freqs()` and `fd_dt_find_io()`.
- **Dependencies:** `nftw`, `os_read_file`, `mmap`, endian helpers (`ntohl`), Linux procfs/devmem access.
- **Integration role:** Fallback path in `fdperf` when `FD_MAX_FREQ` parameter is unavailable, and source of direct MMIO mapping.
- **Risks:**
- Non-reentrant global state (documented) and process-global side effects.
- Compatibility matching is exact-string based; new DT compatible variants may be missed.
- Requires elevated permissions and permissive kernel settings for `/dev/mem`.
- **Study notes:** Useful for understanding legacy platform support and why fdperf still needs DT parsing.

### `sources/graphics/mesa/src/freedreno/perfcntrs/freedreno_dt.h`
- **Purpose:** Public header for DT helper utilities.
- **Important symbols/config:** `fd_dt_find_freqs()`, `fd_dt_find_io()`, C++ guards, explicit non-reentrant note.
- **Dependencies:** Standard fixed-width types and `stdbool`.
- **Integration role:** Interface boundary consumed by `fdperf.c`.
- **Risks:** API returns raw mapped pointer without ownership abstraction; caller must understand lifetime and privilege model.
- **Study notes:** Small, stable shim; behavior details live entirely in `.c`.

### `sources/graphics/mesa/src/freedreno/perfcntrs/freedreno_perfcntr.c`
- **Purpose:** Runtime dispatcher for raw and derived perf-counter tables by GPU generation.
- **Important symbols/config:**
- `fd_perfcntrs()` supports gens 2/5/6/7.
- `fd_derived_counters()` supports gen7 only.
- `fd_generate_derived_counter_collection()` delegates to `a7xx_generate_derived_counter_collection()` for gen7.
- Extern references include a8xx symbols, but not selected yet.
- **Dependencies:** `freedreno_perfcntr.h` and generated symbols from per-gen units.
- **Integration role:** Central lookup entrypoint for tools/drivers needing perf counter metadata.
- **Risks:** Gen8 table compiled but not dispatched (feature gap/incomplete plumbing).
- **Study notes:** First place to update when enabling new-generation perf or derived counter support.

### `sources/graphics/mesa/src/freedreno/perfcntrs/freedreno_perfcntr.h`
- **Purpose:** Core ABI/types for freedreno perf counters and derived counters.
- **Important symbols/config:**
- Raw structures: `fd_perfcntr_counter`, `fd_perfcntr_countable`, `fd_perfcntr_group`.
- Derived types: `fd_derived_counter`, `fd_derivation_context`, `fd_derived_counter_collection`.
- Capacity limits: `FD_DERIVED_COUNTER_MAX_PERFCNTRS=8`, collection max derived counters `64`, enabled perfcntrs `128`.
- Typed result model via `fd_perfcntr_type` and `fd_perfcntr_result_type`.
- **Dependencies:** `freedreno_dev_info.h`, Mesa macros.
- **Integration role:** Shared contract between generated per-gen tables, derivation code, and consumer tools.
- **Risks:** Fixed-size arrays create hard limits; enum/type extension requires synchronized producer/consumer updates.
- **Study notes:** Key schema to read before touching derived-counter pipelines.

### `sources/graphics/mesa/src/freedreno/perfcntrs/meson.build`
- **Purpose:** Build wiring for `libfreedreno_perfcntrs` static library and optional `fdperf` tool.
- **Important symbols/config:**
- Library includes `fd2/fd5/fd6/fd7/fd8`, dt helper, and perfcntr dispatcher/header.
- `fdperf` is built only when both `libconfig` and `curses` are found.
- Tool build/install gated by `with_tools.contains('freedreno')`.
- **Dependencies:** `libfreedreno_common`, `libfreedreno_drm`, `dep_libdrm`, `idep_mesautil`, generated XML header files.
- **Integration role:** Connects generated perf data + runtime tooling into Mesa’s build graph.
- **Risks:** Optional deps can silently omit `fdperf`; library includes gen8 source even without runtime dispatch, which may mask enablement gaps.
- **Study notes:** Confirms perfcntr functionality is split between always-built library artifacts and conditionally-built developer tool.

