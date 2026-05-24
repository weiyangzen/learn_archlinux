# Research: sources/graphics/drm/etnaviv/etnaviv_cmd_stream.c

Source group: `group-020516-e2f785251d15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/drm/etnaviv/Android.bp`
- **Purpose:** Soong entrypoint for building `libdrm_etnaviv` as a shared library on Android.
- **Key config:** `vendor: true` (vendor partition target), `shared_libs: ["libdrm"]`, defaults chain includes `libdrm_defaults` and `libdrm_etnaviv_sources`.
- **Dependencies:** Android Soong `cc_library_shared`, upstream `libdrm` shared library, defaults defined elsewhere.
- **Integration role:** Android-side packaging/build glue; delegates actual source list to `Android.sources.bp`.
- **Risks:** Vendor flag can impose stricter ABI/compat expectations; any defaults drift can silently change compiler/linker behavior.
- **Study notes:** Check `libdrm_defaults` for visibility flags and symbol export policy to match meson behavior.

## FILE: `sources/graphics/drm/etnaviv/Android.sources.bp`
- **Purpose:** Auto-generated source manifest (`cc_defaults`) for Android build.
- **Key config:** `srcs` includes device/gpu/bo/bo_cache/pipe/cmd_stream.
- **Dependencies:** Consumed by `Android.bp` via `libdrm_etnaviv_sources`.
- **Integration role:** Central source list for Soong builds.
- **Risks:** `etnaviv_perfmon.c` is not listed here, while it exists and its symbols are expected elsewhere; possible Android/meson feature skew.
- **Study notes:** Compare with meson source list to confirm intended Android feature parity.

## FILE: `sources/graphics/drm/etnaviv/etnaviv-symbols.txt`
- **Purpose:** Declares public symbol whitelist for ABI/export checks.
- **Important symbols:** Device/GPU/pipe/BO/cmd_stream APIs plus perfmon APIs.
- **Dependencies:** Used by meson `symbols_check` test.
- **Integration role:** ABI contract guardrail for shared library exports.
- **Risks:** If build inputs differ (e.g., missing `etnaviv_perfmon.c` in Android sources), declared/exported symbol sets can diverge.
- **Study notes:** Treat this as canonical exported API surface when auditing compatibility changes.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_bo.c`
- **Purpose:** Buffer object lifecycle and sharing layer (create/import/map/sync/export/refcount).
- **Important symbols/config:** `table_lock`, `etna_bo_new/from_name/from_dmabuf/del/map/cpu_prep/cpu_fini`, handle/name hash tables, BO reuse flag.
- **Dependencies:** libdrm ioctls/helpers (`drmCommandWriteRead`, `drmIoctl`, `drmPrime*`, `drmHash*`, `drm_mmap`), internal cache/device APIs.
- **Integration role:** Core memory object abstraction used by command submission and cross-process sharing.
- **Risks:**  
  - `etna_bo_from_dmabuf` uses `lseek` for size (fd-type dependent; failure/negative size path not validated).  
  - Locking relies on a TU-global `table_lock`; coupling with device teardown lock needs careful consistency.  
  - `get_abs_timeout` caller path depends on timeout normalization correctness from `etnaviv_priv.h`.
- **Study notes:** BO identity dedup via handle/name tables is key to avoiding duplicate wrapper objects (“evil twins”).

## FILE: `sources/graphics/drm/etnaviv/etnaviv_bo_cache.c`
- **Purpose:** BO reuse cache with size buckets and short retention window.
- **Important symbols/config:** `etna_bo_cache_init/alloc/free/cleanup`, bucket sizing strategy (page multiples + quartiles), 1-second aging.
- **Dependencies:** Internal BO/device APIs, global `table_lock` from BO module, CPU idle check via `etna_bo_cpu_prep(...NOSYNC)`.
- **Integration role:** Performance/memory churn reduction layer beneath `etna_bo_new`/`etna_bo_del`.
- **Risks:**  
  - Global lock coupling across files is fragile.  
  - Bucket scan is linear; acceptable now but may scale poorly with large bucket counts.  
  - Idle-check heuristic can skip reusable younger BOs if oldest matching BO is busy.
- **Study notes:** Cache intentionally drops device ref while cached; verify lifetime invariants when modifying refcount logic.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_cmd_stream.c`
- **Purpose:** Command stream assembly and submit path, including relocs and perf monitor requests.
- **Important symbols/config:** `etna_cmd_stream_new/del/flush/flush2/finish/reloc/perf`, `grow` + `APPEND`, `bo2idx` dedup path with `idx_lock`.
- **Dependencies:** BO refs, pipe wait, DRM submit ioctl (`DRM_ETNAVIV_GEM_SUBMIT`), internal submit structs.
- **Integration role:** Main bridge from userspace command buffer construction to kernel execution/fence signaling.
- **Risks:**  
  - `realloc` result from `grow` is not checked before use (potential NULL deref on OOM).  
  - On submit failure, stream BO refs are still dropped and caller resets buffer; recovery/retry behavior is limited.  
  - Shared BO fields (`current_stream`, `idx`) need strict lock discipline to avoid cross-stream races.
- **Study notes:** `flush2` adds explicit in/out fence fd flow (`ETNA_SUBMIT_NO_IMPLICIT` with input fence).

## FILE: `sources/graphics/drm/etnaviv/etnaviv_device.c`
- **Purpose:** Device wrapper lifecycle, fd ownership, BO table/cache initialization.
- **Important symbols/config:** `etna_device_new/new_dup/ref/del/del_locked/fd`, hash tables for handle/name, `closefd`.
- **Dependencies:** libdrm hash API, pthread mutex, BO cache init/cleanup.
- **Integration role:** Root object for all GPU/BO operations; owns DRM fd and object registries.
- **Risks:** Contains its own `static table_lock` distinct from BO module’s lock name; cross-module synchronization assumptions deserve audit.
- **Study notes:** `new_dup` creates private fd ownership boundary, useful for safe embedding in callers with shared fds.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_drm.h`
- **Purpose:** Kernel UAPI definitions for etnaviv DRM ioctls, structs, flags, params.
- **Important symbols/config:** `DRM_ETNAVIV_*` ioctl numbers, submit/reloc/pm structs, wait/sync flags, BO cache/mapping flags.
- **Dependencies:** `drm.h`, Linux UAPI ABI constraints.
- **Integration role:** ABI contract between userspace library and kernel driver.
- **Risks:** Any struct/layout change is ABI-sensitive; comments explicitly warn about 32/64-bit compatibility and tail extension rules.
- **Study notes:** `pipe` vs `exec_state` split in submit is important: GPU core selection and engine state are separate.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_drmif.h`
- **Purpose:** Public userspace C API for `libdrm_etnaviv`.
- **Important symbols/config:** Opaque types (`etna_device/gpu/pipe/bo/...`), API prototypes, inline cmd-stream helpers, reloc/perf structs.
- **Dependencies:** `xf86drm.h`, stdint, implementation in `.c` files.
- **Integration role:** Consumer-facing header installed as `libdrm/etnaviv_drmif.h`.
- **Risks:** Enum/flag duplication vs kernel header can drift; inline helpers assume flush-on-reserve semantics.
- **Study notes:** API surface here should stay synchronized with `etnaviv-symbols.txt` exports.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_gpu.c`
- **Purpose:** GPU object creation and parameter query wrappers.
- **Important symbols/config:** `etna_gpu_new/del/get_param`, internal `get_param()` ioctl helper, cached model/revision.
- **Dependencies:** device fd, `DRM_ETNAVIV_GET_PARAM`, parameter constants from UAPI/public enums.
- **Integration role:** Capability discovery layer used by higher-level pipe/submit logic.
- **Risks:** Mixed usage of `ETNAVIV_PARAM_*` and `ETNA_GPU_*` constants relies on value alignment; fragile if enums diverge later.
- **Study notes:** Model==0 treated as creation failure sentinel.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_perfmon.c`
- **Purpose:** Discovers perf monitor domains/signals and provides name-based lookup.
- **Important symbols/config:** `etna_perfmon_create/del/get_dom_by_name/get_sig_by_name`, query loops on `DRM_ETNAVIV_PM_QUERY_DOM/SIG`.
- **Dependencies:** pipe/gpu/device chain, linked-list utilities, ioctl responses with iterator termination (`0xff`/`0xffff`).
- **Integration role:** Optional instrumentation path feeding `etna_cmd_stream_perf`.
- **Risks:** Name copies use `strncpy` without explicit forced NUL; safe only if kernel guarantees NUL-terminated names.
- **Study notes:** This file is compiled in meson but absent from Android source list in this snapshot.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_pipe.c`
- **Purpose:** Pipe object lifecycle and fence wait helpers.
- **Important symbols/config:** `etna_pipe_new/del/wait/wait_ns`, nonblocking wait when timeout is zero.
- **Dependencies:** wait-fence ioctl (`DRM_ETNAVIV_WAIT_FENCE`), timeout helper.
- **Integration role:** Synchronization primitive used by cmd stream finish paths and external callers.
- **Risks:** Timeout conversion/normalization inherits any bug in shared `get_abs_timeout`.
- **Study notes:** `wait()` is just `ms -> ns` wrapper over `wait_ns()`.

## FILE: `sources/graphics/drm/etnaviv/etnaviv_priv.h`
- **Purpose:** Internal shared definitions for structs, helpers, logging macros, and private function declarations.
- **Important symbols/config:** Core internal structs (`etna_device`, `etna_bo`, `etna_cmd_stream_priv`, perfmon types), `ALIGN`, `VOID2U64`, `get_abs_timeout`, debug macros.
- **Dependencies:** libdrm/private headers, pthread, list utilities, UAPI/public headers.
- **Integration role:** Internal glue tying module implementations together.
- **Risks:**  
  - `get_abs_timeout` does not normalize `tv_nsec` above 1e9.  
  - `enable_debug` hardcoded to `1` (always verbose debug path if macro used).  
  - Duplicate `#include <errno.h>` indicates low hygiene (minor).
- **Study notes:** BO embeds stream-local index cache (`current_stream`/`idx`) for fast reloc mapping.

## FILE: `sources/graphics/drm/etnaviv/libdrm_etnaviv.pc.in`
- **Purpose:** pkg-config template for downstream build integration.
- **Important symbols/config:** `Libs: -ldrm_etnaviv`, include dirs for both root and `libdrm`, `Requires.private: libdrm`.
- **Dependencies:** Autotools/meson packaging substitution variables.
- **Integration role:** External consumers discover link/include flags.
- **Risks:** If installed header layout changes, `Cflags` can become stale.
- **Study notes:** Private requirement keeps transitive dependency explicit for static linking scenarios.

## FILE: `sources/graphics/drm/etnaviv/meson.build`
- **Purpose:** Meson build/test/install definition for `libdrm_etnaviv`.
- **Important symbols/config:** Builds shared lib with hidden visibility, links `libdrm`, includes `etnaviv_perfmon.c`, installs header, defines dependency override, runs symbol check test.
- **Dependencies:** meson core, `dep_threads/dep_rt/dep_atomic_ops`, `symbols_check`, `prog_nm`, `libdrm`.
- **Integration role:** Primary non-Android build pipeline and ABI verification entrypoint.
- **Risks:**  
  - Description string says “Tegra kernel DRM services” (likely copy/paste mismatch).  
  - Source list differs from Android auto-source list, causing platform behavior skew.
- **Study notes:** `gnu_symbol_visibility : 'hidden'` plus symbol check implies controlled export strategy.

