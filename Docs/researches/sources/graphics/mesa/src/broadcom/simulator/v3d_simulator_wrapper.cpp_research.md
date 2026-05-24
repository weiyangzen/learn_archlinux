# Research: sources/graphics/mesa/src/broadcom/simulator/v3d_simulator_wrapper.cpp

Source group: `group-020825-33af173ad182`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/simulator/meson.build`
- **Purpose:** Defines the Broadcom V3D simulator static libraries and wires version-specific simulator code into Mesa’s Broadcom build.
- **Important symbols/config:** `libbroadcom_simulator_files`, `files_per_version`, loop over `v3d_versions`, per-version `-DV3D_VERSION=<ver>`, hidden symbol visibility, `build_by_default: false`.
- **Dependencies:** `dep_v3d_hw`, `dep_libdrm`, `dep_valgrind`, include dirs `inc_src/inc_include/inc_broadcom`, generated `v3d_xml_pack`.
- **Integration role:** Produces per-version static libs (`v3d-simulator-v*`) plus umbrella `broadcom_simulator`, then appends to `v3d_libs`.
- **Risks:** Adding a new V3D version requires both `v3d_versions` and matching register/header/function support; otherwise runtime `UNREACHABLE` paths will trigger.
- **Study notes:** Build is split so common ioctl/emulation logic stays in `v3d_simulator.c`, while hardware register logic is compiled per version in `v3dx_simulator.c`.

## `sources/graphics/mesa/src/broadcom/simulator/v3d_simulator.c`
- **Purpose:** Main userspace V3D-kernel-ioctl emulator over software sim (`simpenrose`/`v3d_hw`) using host GEM buffers plus simulator memory mirrors.
- **Important symbols/config:** Global `sim_state` (mutexes, heap allocator, fd map, perf metadata), per-fd `v3d_simulator_file`, per-BO `v3d_simulator_bo`, GMP permission programming (`set_gmp_flags`), sentinel `BO_SENTINEL`, ioctl dispatcher `v3d_simulator_ioctl`.
- **Dependencies:** Mesa util infra (`hash_table`, `u_mm`, `dynarray`, `ralloc`, locks), libdrm ioctls/syncobj APIs, DRM UAPI structs (`v3d`, `i915`, `amdgpu`, `asahi`), versioned helpers via `v3d_X_simulator(...)`.
- **Integration role:** Entry point used by Broadcom driver path to create/map/submit/track BOs, run CL/TFU/CSD/CPU jobs, emulate perf/timestamp query extensions, and synchronize via syncobjs.
- **Risks:** Potential stale `fd_map` entry lifecycle issues in destroy path, sparse/unbounded perfmon ID growth (`last_perfid` global across files), multiple `abort()` paths on unknown/invalid conditions, and some size/accounting edge sensitivity around BO allocation/sentinel/write assumptions.
- **Study notes:** Key control flow is “copy GEM→sim before submit, execute, copy sim→GEM after submit”; CSD/CPU extension handling is where newer V3D features are emulated (indirect CSD, timestamp/perf query copy/reset).

## `sources/graphics/mesa/src/broadcom/simulator/v3d_simulator.h`
- **Purpose:** Public simulator API and version-dispatch glue.
- **Important symbols/config:** `v3d_simulator_init/destroy/ioctl/...`, conditional inclusion of `v3dx_simulator.h`, macro dispatcher `v3d_X_simulator(thing)` switching on `sim_state.ver` (supports 42 and 71).
- **Dependencies:** `v3d_macros.h` (when `V3D_VERSION` defined), generated prototypes from `v3dx_simulator.h`.
- **Integration role:** Shared contract between Broadcom driver code and simulator implementation; bridges generic code to per-version register backends.
- **Risks:** Hardcoded version switch means unsupported versions fail at runtime via `UNREACHABLE`.
- **Study notes:** This header intentionally centralizes version fan-out to keep version-specific conditionals out of higher-level ioctl emulation.

## `sources/graphics/mesa/src/broadcom/simulator/v3d_simulator_wrapper.cpp`
- **Purpose:** C++→C ABI wrapper around `v3d_hw` simulator object methods.
- **Important symbols/config:** `v3d_hw_auto_new`, memory ops (`get/set/read/write_mem`), register ops (`read/write_reg`), ticking, version/revision extraction from hub ident, ISR registration.
- **Dependencies:** `v3d_hw_auto.h` and C++ simulator core types (`V3D_HUB_IDENT_T`, `V3D_HW_HUB_CORE`).
- **Integration role:** Lets C code (`v3d_simulator.c`, `v3dx_simulator.c`) use C-callable functions while underlying simulator is C++.
- **Risks:** `assert(ret)` in `v3d_hw_get_mem` makes failures fatal in debug-style manner; wrappers assume underlying object lifetime validity.
- **Study notes:** Minimal translation layer; no policy logic here, only method forwarding and light return-value shaping.

## `sources/graphics/mesa/src/broadcom/simulator/v3d_simulator_wrapper.h`
- **Purpose:** C ABI declarations for simulator hardware wrapper functions.
- **Important symbols/config:** Forward-declared `struct v3d_hw`; exported memory/register/tick/version/ISR APIs.
- **Dependencies:** Standard integer/bool types, C/C++ extern guards.
- **Integration role:** Shared interface consumed by C simulator logic and implemented in C++ wrapper.
- **Risks:** Signature mismatch risk is low but critical (ABI boundary); typo-prone manual declarations (e.g., parameter naming inconsistencies) require strict sync with `.cpp`.
- **Study notes:** This header is the narrow seam isolating the rest of Mesa’s C code from C++ simulator internals.

## `sources/graphics/mesa/src/broadcom/simulator/v3dx_simulator.c`
- **Purpose:** Version-specialized low-level register programming for submit paths, cache/GMP handling, interrupts, and perf counters.
- **Important symbols/config:** `V3D_VERSION`-gated register includes, `v3dX(...)` entrypoints (`submit_cl/tfu/csd`, `get_param`, perfmon ops, init regs), cache maintenance helpers, ISR handlers (`v3d_isr_core/hub`), GMP reload state `g_gmp_ofs`.
- **Dependencies:** Versioned V3D register headers (`4.2.x`, `7.1.x`), DRM V3D UAPI, performance counter metadata (`v3d_performance_counters`), wrapper register/memory functions.
- **Integration role:** Called through `v3d_X_simulator(...)` from generic simulator code; encapsulates all conflicting register definitions and generation-specific behavior.
- **Risks:** Many error paths intentionally `abort()` on unexpected interrupts/params; single-core assumptions are explicit; some behavior notes marked `FIXME` indicate known divergence/uncertainty vs kernel semantics.
- **Study notes:** Good file to compare against kernel V3D driver sequencing (cache flush/invalidate, interrupt masks, job completion polling) when validating simulator fidelity.

## `sources/graphics/mesa/src/broadcom/simulator/v3dx_simulator.h`
- **Purpose:** Macro-generated prototype set for versioned simulator backend functions.
- **Important symbols/config:** Declarations for `simulator_init_regs`, submit ioctls, param/perfmon query handlers, perfmon start/stop, perfcnt total.
- **Dependencies:** Relies on prior `v3dX` macro definition and DRM/v3d type forward declarations.
- **Integration role:** Included multiple times with different `v3dX` bindings to generate symbol families (`v3d42_*`, `v3d71_*`).
- **Risks:** Inclusion-order contract is strict (“must only be included from `v3d_simulator.h`”); misuse can produce wrong symbol names or duplicate declarations.
- **Study notes:** This is a classic preprocessor template header for multi-generation driver backends.

