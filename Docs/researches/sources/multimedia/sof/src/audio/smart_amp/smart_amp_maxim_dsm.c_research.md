# Research: sources/multimedia/sof/src/audio/smart_amp/smart_amp_maxim_dsm.c

Source group: `group-025796-a50bdee64d83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/CMakeLists.txt`
- **Purpose:** Build wiring for Smart Amp core plus vendor-specific backend selection.
- **Important symbols/config:** `CONFIG_MAXIM_DSM`, `CONFIG_MAXIM_DSM_STUB`, `is_zephyr(zephyr)`, `zephyr_library_import(...)`.
- **Dependencies:** Always compiles `smart_amp.c` + `smart_amp_generic.c`; chooses `smart_amp_maxim_dsm.c` (or `maxim_dsm_stub.c`) vs `smart_amp_passthru.c`. On Zephyr + real DSM, links prebuilt `libdsm.a` and adds DSM API include path.
- **Integration role:** Central compile-time switch that enforces one inner-model path per build and handles third-party binary linkage.
- **Risks:** Build breaks if `CONFIG_MAXIM_DSM` is on but `libdsm.a`/headers are missing (non-stub case). Behavior differs between Zephyr and non-Zephyr paths.
- **Study notes:** This file is the top-level truth for backend selection and external DSM binary coupling.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/Kconfig`
- **Purpose:** Exposes Smart Amp feature and backend choice in firmware config.
- **Important symbols/config:** `COMP_SMART_AMP`, choice of `PASSTHRU_AMP` (default) vs `MAXIM_DSM`, optional `MAXIM_DSM_STUB` (auto-selected with `COMP_STUBS`).
- **Dependencies:** `MAXIM_DSM_STUB` depends on `MAXIM_DSM`; DSM path requires vendor static library per help text.
- **Integration role:** Ensures mutually exclusive Smart Amp implementation, with passthrough fallback when no vendor solution is selected.
- **Risks:** Misconfiguration can silently select passthrough instead of protection DSP, changing runtime behavior significantly.
- **Study notes:** Kconfig semantics align with CMake branching and README architecture claims.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/README.md`
- **Purpose:** High-level architecture and config map for Smart Amp.
- **Important symbols/config:** Documents `COMP_SMART_AMP`, `PASSTHRU_AMP`, `MAXIM_DSM`, `MAXIM_DSM_STUB`, and `libdsm.a` linkage; references topology component UUID.
- **Dependencies:** Mentions topology config at `tools/topology/topology2/include/components/smart_amp.conf`.
- **Integration role:** Connects component internals to system-level topology/control-plane setup.
- **Risks:** README can drift from code/topology; UUID and control payload assumptions must match deployed topology.
- **Study notes:** Useful orientation doc; verify against actual topology/conf during integration debugging.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/maxim_dsm_stub.c`
- **Purpose:** CI/test stub of DSM vendor API.
- **Important symbols/config:** Stubbed `dsm_api_*` entry points all return `DSM_API_OK`.
- **Dependencies:** Includes `dsm_api_public.h`; selected by `CONFIG_MAXIM_DSM_STUB`.
- **Integration role:** Lets adapter/backend compile and execute without real `libdsm.a`.
- **Risks:** Functional behavior is non-representative (no real processing/state), so audio-protection correctness is untested in stub mode.
- **Study notes:** Good for build/test plumbing only; not valid for acoustic/performance validation.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/smart_amp.c`
- **Purpose:** Main Smart Amp module adapter lifecycle, buffering, IPC config handling, and dispatch into inner model ops.
- **Important symbols/config:** `smart_amp_data`, dual UUID compile path (`maxim_dsm` vs `passthru_smart_amp`), config types `SOF_SMART_AMP_CONFIG`/`SOF_SMART_AMP_MODEL`, mem blocks `MOD_MEMBLK_*`, module callbacks (`init/prepare/process/reset/free/trigger`).
- **Dependencies:** SOF module framework, IPC major v3/v4 branches, audio buffer helpers, inner-model abstraction (`mod_data_create`, `mod_ops`), generic remap/feed functions from `smart_amp_generic.c`.
- **Integration role:** Orchestrates feed-forward + optional feedback streams, resolves model format, performs channel-map conversion, and updates source/sink buffer pointers.
- **Risks:** `smart_amp_get_src_func()` / `smart_amp_get_sink_func()` return values are not null-checked before use; potential null-call if format pair missing. Source selection logic for feedback notes “not tested” and depends on direction heuristics. Some copy/error paths rely on return codes that are not always checked consistently.
- **Study notes:** This file is the control/data-plane hub; backend behavior is entirely behind `mod_ops`.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/smart_amp_generic.c`
- **Purpose:** Format conversion + channel remap glue between SOF streams and inner model buffers.
- **Important symbols/config:** `src_sink_func_map`, `smart_amp_get_src_func`, `smart_amp_get_sink_func`, remap/feed families for `S16/S24/S32`.
- **Dependencies:** SOF stream format APIs, wrap-aware sample iteration helpers, saturating/shift macros (`sat_int16`, `sat_int24`, `Q_SHIFT_RND`), compile-time format flags (`CONFIG_FORMAT_*`).
- **Integration role:** Provides runtime-selected function pointers used by `smart_amp.c` to normalize input for model and denormalize output back to pipeline format.
- **Risks:** No explicit validation of `chan_map` indices beyond `-1` sentinel; malformed mappings can read wrong channels. Coverage depends on build-time format flags; missing mapping yields null function pointer upstream.
- **Study notes:** Critical for correctness when stream/model formats differ; wrap-safe loops are key for ring-buffer integrity.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/smart_amp_maxim_dsm.c`
- **Purpose:** Maxim DSM inner-model implementation behind `inner_model_ops`.
- **Important symbols/config:** DSM constants (`DSM_FRM_SZ`, buffer sizes), `smart_amp_mod_struct_t`, param database layout (`ID/value` per channel), ops: `init/query_memblk_size/set_memblk/set_fmt/ff_proc/fb_proc/get_config/set_config`.
- **Dependencies:** Proprietary DSM API (`dsm_api_*`, `dsm_api_public.h`), SOF IPC/control structures, shared smart-amp interfaces.
- **Integration role:** Allocates DSM handle/frame/param memory, adapts stream chunking to fixed DSM frame sizes, reorders channel/sample layout, persists/restores DSM parameters, and runs FF/FB processing.
- **Risks:** Complex pointer math and reorder logic are error-prone. FF path reports consumed/produced frames even on overflow/underrun (keeps pipeline moving but can mask quality issues). Non-16-bit FF path invokes `dsm_api_ff_process` in an extra branch after an unconditional call, which warrants scrutiny for double-processing risk.
- **Study notes:** Most implementation risk sits here; prioritize tests around frame-boundary behavior, param IO fragmentation (`msg_index`/`num_elems`), and format-switch reinit/restore paths.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/smart_amp_passthru.c`
- **Purpose:** Minimal no-op inner model used when no vendor protection algorithm is selected.
- **Important symbols/config:** `passthru_mod_data`, supported formats array, passthrough ops table.
- **Dependencies:** Shared smart-amp inner-model interface; SOF IPC/data structures.
- **Integration role:** FF copies input to output; FB consumes and drops. Returns empty model config payload.
- **Risks:** Gives functional pipeline continuity but no speaker protection. Memory block callbacks are no-ops, so behavior diverges strongly from DSM path.
- **Study notes:** Baseline backend for bring-up/compatibility; useful control case when isolating framework vs algorithm issues.

