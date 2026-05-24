# Research: sources/graphics/mesa/src/freedreno/common/freedreno_stompable_regs.h

Source group: `group-020915-4ea93d14f791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/common/README.rst`
- Purpose: states scope of `freedreno/common` as cross-driver shared code (not register XML/layout/compiler internals).
- Important symbols/configuration: none; this is a boundary/ownership note.
- Dependencies: conceptual dependency on multiple freedreno generations/drivers.
- Integration role: documents why utilities like UUID generation live here.
- Risks/study notes: scope can drift over time; use this as a check when adding new “common” code.

## FILE: `sources/graphics/mesa/src/freedreno/common/disasm.h`
- Purpose: public interface for Adreno shader disassembly and shader-stat collection.
- Important symbols/configuration: `enum debug_t`, `descriptor_stats`, `shader_stats`, `disasm_a2xx/a3xx`, `try_disasm_*`, `*_set_debug`.
- Dependencies: `compiler/shader_enums.h`, `FILE*`, generation-specific disasm implementations elsewhere.
- Integration role: tooling/debug path for shader binary inspection and metrics extraction.
- Risks/study notes: stats struct must stay in sync with XML domain comment; debug flag semantics affect output parsing.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd2_hw.h`
- Purpose: minimal gen2 hardware include shim.
- Important symbols/configuration: includes `fd_hw_common.h` + `a2xx.xml.h`.
- Dependencies: generated register headers.
- Integration role: central include for A2XX call sites.
- Risks/study notes: thin wrapper; correctness depends entirely on included XML headers.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd3_hw.h`
- Purpose: minimal gen3 hardware include shim.
- Important symbols/configuration: includes `fd_hw_common.h` + `a3xx.xml.h`.
- Dependencies: generated register headers.
- Integration role: central include for A3XX call sites.
- Risks/study notes: same wrapper pattern as other `fd*_hw.h`.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd4_hw.h`
- Purpose: minimal gen4 hardware include shim.
- Important symbols/configuration: includes `fd_hw_common.h` + `a4xx.xml.h`.
- Dependencies: generated register headers.
- Integration role: central include for A4XX register/types access.
- Risks/study notes: no logic; updates track XML generation changes.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd5_hw.h`
- Purpose: minimal gen5 hardware include shim.
- Important symbols/configuration: includes `fd_hw_common.h` + `a5xx.xml.h`.
- Dependencies: generated register headers.
- Integration role: central include for A5XX register/types access.
- Risks/study notes: no runtime behavior; mostly build/interface stability.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd6_gmem_cache.h`
- Purpose: computes GMEM/sysmem cache region offsets for A6XX+ style pipelines.
- Important symbols/configuration: `fd6_gmem_config`, `__calc_gmem_cache_offsets()`, `fd6_calc_gmem_cache_offsets()`, chip- and prop-driven branches (`chip==8`, `has_gmem_vpc_attr_buf`).
- Dependencies: `fd_dev_info` fields (`num_ccu`, many `props.*` cache/buffer sizes and fractions).
- Integration role: layout planner used before programming GMEM/CCU/VPC cache reservations.
- Risks/study notes: heavy dependence on accurate per-chip props; wrong sizes/offset math can cause overlap/corruption. Gen8 path differs materially from gen7/legacy.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd6_hw.h`
- Purpose: consolidated A6/A7/A8 include surface for enums, perf counters, descriptors, core XML.
- Important symbols/configuration: includes multiple `a6xx/a7xx/a8xx_*` XML headers.
- Dependencies: generated register/descriptor/perfcntr headers.
- Integration role: single entry include for newer generations’ common HW constants.
- Risks/study notes: include-order and XML consistency matter; this header aggregates many generated interfaces.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd6_pack.h`
- Purpose: C++ command-stream packet builders and register-write abstractions for PM4 (A6XX+ focus).
- Important symbols/configuration: `fd_reg_pair`, `A6XX_UBO_DESC`, builders `fd_cs`, `fd_pkt4`, `fd_pkt`, `fd_crb`, `fd_ncrb` (gen-specialized), `fd_pkt7`, hardpin guard `#if !FD_BO_NO_HARDPIN`.
- Dependencies: `fd6_hw.h`, generated `a6xx-pack.xml.h`/`adreno-pm4-pack.xml.h`, ringbuffer/BO APIs (`fd_ringbuffer_*`, reloc/iova helpers).
- Integration role: primary typed path for emitting validated PM4 packets and mixed register/non-register streams.
- Risks/study notes: RAII/destructor-based flush discipline is critical; misuse (copying builders, scope mistakes, wrong dword estimates, unattached BOs) can emit invalid command streams. Compile-time hardpin check is strict.

## FILE: `sources/graphics/mesa/src/freedreno/common/fd_hw_common.h`
- Purpose: shared low-level include base for hardware headers.
- Important symbols/configuration: brings in half-float/math utilities and `adreno_pm4.xml.h`, `adreno_common.xml.h`.
- Dependencies: Mesa util headers + generated Adreno XML headers.
- Integration role: avoids repeated foundational includes in per-gen HW wrappers.
- Risks/study notes: very broad include surface; changes ripple widely.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_common.h`
- Purpose: common macros/templates/utility types used across freedreno C and C++ code.
- Important symbols/configuration: `FD_GENX/FD_GENX2` template instantiation helpers, `FD_CALLX` runtime chip dispatch, `BITMASK_ENUM` C++ wrapper, `seqno_t` + `seqno_next*`, `COND`, `BIT`, `EXTERNC`/`BEGINC`/`ENDC`.
- Dependencies: atomic/util macros and C++ type traits; assumes chip enums exist.
- Integration role: central dispatch and type-safety infrastructure for cross-generation code.
- Risks/study notes: `FD_CALLX` only handles chips 6/7/8; unknown generation hits `UNREACHABLE`. Bitmask enum uses aliasing-sensitive reinterpret casts (explicit gcc warning workaround).

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_dev_info.c`
- Purpose: runtime lookup/adaptation of device information records.
- Important symbols/configuration: `fd_dev_rec`, `dev_id_compare()` wildcard logic, `fd_dev_info_raw`, `fd_dev_info`, `fd_dev_info_raw_by_name`, `fd_dev_name`.
- Dependencies: generated `freedreno_devices.h`, debug-option applicator (`fd_dev_info_apply_dbg_options`).
- Integration role: authoritative path from kernel-provided IDs to driver behavior knobs and limits.
- Risks/study notes: matching logic is nuanced (gpu_id/chip_id, patch wildcards, fuse wildcards); mistakes can select wrong profile silently.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_dev_info.h`
- Purpose: giant schema for per-GPU capabilities, quirks, limits, and magic register values.
- Important symbols/configuration: `struct fd_dev_info` + nested `props` feature flags/limits, `fd_dev_id`, helpers `fd_dev_gpu_id`, `fd_dev_is_supported`, `fd_dev_gen`, `fd_dev_64b`, CCU size macros.
- Dependencies: C runtime + generated table functions.
- Integration role: central contract every pipeline/compiler/runtime path consults for feature gating and workarounds.
- Risks/study notes: very high blast radius; boolean quirks directly change correctness/performance. Comments encode important hardware behavior assumptions.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_dev_info.py`
- Purpose: code generator producing C device tables and debug override parser from Python-defined GPU data.
- Important symbols/configuration: `CHIP`, `CCUColorCacheFraction`, `GPUId`, `GPUInfo`, `A6xxGPUInfo`, `GPUProps`, Mako `template`, `--nvtop` alternate template.
- Dependencies: `mako`, imported register module (`a6xx`), generated data from `freedreno_devices.py`.
- Integration role: transforms maintainable Python declarations into compiled C lookup tables and `FD_DEV_FEATURES` parsing code.
- Risks/study notes: generator and C struct layout must stay synchronized; dynamic template logic emits parser branches for every known property.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_devices.py`
- Purpose: authoritative dataset of Adreno device IDs mapped to `fd_dev_info` definitions and per-generation templates.
- Important symbols/configuration: many `add_gpus()` calls, shared templates (`a6xx_base`, `a7xx_base`, `a8xx_base`, per-gen overrides), raw magic register lists, wildcard chip IDs.
- Dependencies: imports generator-side classes from `freedreno_dev_info.py` and `a6xx` register enums.
- Integration role: source-of-truth hardware matrix feeding generated `freedreno_devices.h`.
- Risks/study notes: correctness-sensitive manual data file; TODOs indicate uncertain values. Wildcard ordering matters (fallback entries intentionally last in several blocks).

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_gpu_event.h`
- Purpose: normalized GPU event enum with per-generation mapping to raw `vgt_event_type`.
- Important symbols/configuration: `enum fd_gpu_event`, `fd_gpu_event_info {raw_event, needs_seqno}`, template specializations for `A6XX` vs `A7XX+`.
- Dependencies: `fd_hw_common.h` event enums, chip template helpers from `freedreno_common.h`.
- Integration role: lets higher layers request semantic events without hardcoding generation-specific raw IDs.
- Risks/study notes: array size/index alignment must match enum order; `needs_seqno` drives packet format/timestamp behavior.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_guardband.h`
- Purpose: computes encoded guardband adjustment value from viewport transform parameters.
- Important symbols/configuration: `MAX_GB`, `fd_calc_guardband(offset, scale, is_a3xx)`.
- Dependencies: math (`fabsf`, `fminf`, `frexpf`, `truncf`, `isinf`).
- Integration role: used for clipping guardband programming and viewport limits compliance.
- Risks/study notes: behavior around precision boundaries differs from blob per comment; intentionally rounds down for safety. Handles `scale==0`/infinite case defensively.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_lrz.h`
- Purpose: LRZ fast-clear memory layout definitions per generation.
- Important symbols/configuration: `fd_lrz_gpu_dir`, `fd_lrzfc_layout<A6XX/A7XX/A8XX>`, layout constants (`HAS_BIDIR`, `HAS_CB`, `FC_SIZE`), static asserts for A7XX offsets/sizes.
- Dependencies: chip template support and packing macros.
- Integration role: shared contract for CPU-side handling/inspection of LRZ fast-clear buffers.
- Risks/study notes: A8XX comments explicitly note uncertainty/variation; layout mismatch can corrupt depth metadata paths.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_pm4.h`
- Purpose: PM4 packet header construction/parsing helpers for CP packet types 0/3/4/7.
- Important symbols/configuration: parity helpers, `pm4_pkt*_hdr`, packet-type macros, field get/set helpers.
- Dependencies: `adreno_pm4.xml.h` constants/macros.
- Integration role: foundational encode/decode utilities used by command emit and debug tooling.
- Risks/study notes: parity and count encoding are correctness-critical; malformed headers can invalidate command streams.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_rd_output.c`
- Purpose: configurable RD dump writer with combine/trigger/range filtering modes.
- Important symbols/configuration: env flags parsing (`FD_RD_DUMP*`), `fd_rd_output_init/begin/write_section/end/fini`, trigger file protocol, range parser for frame/submit filters.
- Dependencies: zlib, Mesa debug/log helpers, dynarray, OS env/path helpers.
- Integration role: runtime capture pipeline for reproducible command-stream dumps and selective diagnostics.
- Risks/study notes: `fd_rd_output_fini()` frees `output->name` before reconstructing trigger filename for `unlink` (use-after-free risk). Trigger/range parsing failure intentionally installs “invalid” sentinel range.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_rd_output.h`
- Purpose: public API and structs for RD output subsystem.
- Important symbols/configuration: `fd_rd_dump_flags`, global `fd_rd_dump_env`, `FD_RD_DUMP(name)` macro, `struct fd_rd_output`, lifecycle/write API declarations.
- Dependencies: `redump.h`, `zlib`, `u_dynarray`.
- Integration role: interface consumed by submit paths that emit RD sections.
- Risks/study notes: global env requires one-time init; callers must obey begin/write/end sequencing.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_stompable_regs.h`
- Purpose: whitelist/blacklist logic for register stomping debug experiments.
- Important symbols/configuration: `fd_reg_stomp_allowed(chip, reg)` with A6XX/A7XX exclusions and VSC range exclusion.
- Dependencies: register IDs from `fd6_hw.h`, utility macros for diagnostics/`UNREACHABLE`.
- Integration role: safety gate for fuzzing stale-register bugs without instantly breaking known-critical registers.
- Risks/study notes: intentionally conservative; missing exclusions can trigger hangs/faults (many explicitly documented dEQP repros).

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_ubwc.h`
- Purpose: maps `pipe_format` to UBWC compatibility classes for image casting/alias decisions.
- Important symbols/configuration: `enum fd6_ubwc_compat_type`, `fd6_ubwc_compat_mode(info, format)`.
- Dependencies: `u_format` enums and `fd_dev_info.props.ubwc_unorm_snorm_int_compatible`.
- Integration role: central compatibility policy used when deciding safe UBWC reinterpretation.
- Risks/study notes: unknown/unsupported returns are frequent by design; comments note unresolved hardware differences (`R32_FLOAT/Z32_FLOAT` TODO).

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_uuid.c`
- Purpose: computes stable driver/device UUIDs via BLAKE3 hashes.
- Important symbols/configuration: `fd_get_driver_uuid()`, `fd_get_device_uuid()`, uses `PACKAGE_VERSION + MESA_GIT_SHA1` and `"freedreno"+fd_dev_id`.
- Dependencies: `mesa-blake3`, `git_sha1.h`, `fd_dev_id`.
- Integration role: Vulkan/OpenGL interop identity and cache-sharing gatekeeping.
- Risks/study notes: device UUID hashes full `fd_dev_id` struct bytes; any struct/endianness/field changes affect UUID stability.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_uuid.h`
- Purpose: C API declarations for UUID helpers.
- Important symbols/configuration: forward-declared `fd_dev_id`, two UUID functions.
- Dependencies: paired implementation file.
- Integration role: narrow public surface used by API layers.
- Risks/study notes: no size/type enforcement in signature (`void *uuid`), so callers must pass correct 16-byte storage.

## FILE: `sources/graphics/mesa/src/freedreno/common/freedreno_vrs.h`
- Purpose: shading-rate encoding helpers and LUTs between Vulkan/GL semantics and hardware values.
- Important symbols/configuration: `enum fd_shading_rate`, `vk_to_hw_shading_rate_lut`, `hw_to_vk_shading_rate_lut`, `fd_gras_shading_rate_lut(index)`.
- Dependencies: `ARRAY_SIZE` macro.
- Integration role: used by shader-side and GRAS-side VRS programming/translation.
- Risks/study notes: invalid entries are explicit; GRAS LUT intentionally remaps `INVALID` to `0` to match blob behavior.

## FILE: `sources/graphics/mesa/src/freedreno/common/meson.build`
- Purpose: build wiring for `freedreno_common` static library and generated device header.
- Important symbols/configuration: `custom_target(freedreno_devices.h)` invoking Python generator; `libfreedreno_common`; dependency export `idep_libfreedreno_common`.
- Dependencies: Python, register headers path in build tree, Mesa util dependency, generated XML/SHA1 headers.
- Integration role: ties generated hardware tables and common sources into reusable build artifact.
- Risks/study notes: generator path/import dependency correctness is critical; build-by-default is false, so linkage depends on downstream targets.

## FILE: `sources/graphics/mesa/src/freedreno/common/msm_proto.h`
- Purpose: protocol definitions for virtgpu/msm guest-host command channel.
- Important symbols/configuration: shared memory struct `msm_shmem`, command enum `msm_ccmd`, per-command req/rsp structs, casting helpers, protocol notes on padding/response offsets.
- Dependencies: `vdrm_*` base structs/macros from surrounding virtgpu code (not shown here).
- Integration role: ABI contract between guest driver userspace and host-side proxy logic.
- Risks/study notes: strict struct layout/padding is mandatory across 32/64-bit guest/host mixes; comments document non-blocking semantics for prep/wait paths.

## FILE: `sources/graphics/mesa/src/freedreno/common/redump.h`
- Purpose: RD dump section type definitions and minimal write helper.
- Important symbols/configuration: `enum rd_sect_type`, `enum rd_param_type`, `rd_write_section(fd, type, buf, sz)`.
- Dependencies: POSIX `write`.
- Integration role: low-level format contract shared by RD capture producers/consumers.
- Risks/study notes: helper does no partial-write/error handling; callers relying on robust I/O must wrap/validate externally.

