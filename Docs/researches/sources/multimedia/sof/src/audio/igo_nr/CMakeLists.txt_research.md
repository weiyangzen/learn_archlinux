# Research: sources/multimedia/sof/src/audio/igo_nr/CMakeLists.txt

Source group: `group-025760-964d602cc65e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/igo_nr/CMakeLists.txt`
- **Purpose:** Build wiring for the IGO NR component, choosing dynamic module path, real proprietary library, or stub.
- **Important symbols/configuration:** `CONFIG_COMP_IGO_NR == "m"` with `CONFIG_LLEXT` routes to `llext` subdir and adds dependency `app -> igo_nr`; always compiles `igo_nr.c`; `CONFIG_COMP_IGO_NR_STUB` adds `igo_nr_stub.c`; otherwise links `libigonr.a`.
- **Dependencies:** Build-time dependency on `libigonr.a`; Zephyr-specific path uses `zephyr_library_import`, non-Zephyr uses `sof_add_static_library`.
- **Integration role:** Decides whether IGO NR is a loadable extension, statically linked blob, or CI/testing stub.
- **Risks:** Build can fail if `libigonr.a` is missing/incompatible for target DSP; behavior diverges between stub and real library.
- **Study notes:** LLEXT branch exits early (`return()`), so later static-link logic is skipped in modular builds.

### `sources/multimedia/sof/src/audio/igo_nr/Kconfig`
- **Purpose:** Exposes feature flags for enabling IGO NR and optionally using a stub backend.
- **Important symbols/configuration:** `COMP_IGO_NR` is `tristate`; selects `COMP_BLOB`; `COMP_IGO_NR_STUB` auto-selected if `COMP_STUBS`; stub option depends on `COMP_IGO_NR`.
- **Dependencies:** Requires blob-support infrastructure; operationally tied to proprietary `libigonr.a` unless stub enabled.
- **Integration role:** Governs whether the component is included and whether binary or stub implementation is linked.
- **Risks:** Easy to ship unintended stub if CI/test configs leak into production; legal/compliance implications from proprietary blob usage.
- **Study notes:** Help text explicitly limits binary support scope and gives vendor contact path.

### `sources/multimedia/sof/src/audio/igo_nr/LICENSE`
- **Purpose:** Declares proprietary ownership and licensing contact for the AI NR software.
- **Important symbols/configuration:** No code symbols; policy statement only.
- **Dependencies:** Legal dependency on obtaining permission/license from Intelligo.
- **Integration role:** Defines distribution/usage constraints for `libigonr.a` integration.
- **Risks:** Redistribution or deployment without explicit license may violate terms.
- **Study notes:** Treat as non-open-source binary integration boundary in audits.

### `sources/multimedia/sof/src/audio/igo_nr/README.md`
- **Purpose:** High-level integration overview and pointer map for config/build/topology artifacts.
- **Important symbols/configuration:** References `COMP_IGO_NR`, `COMP_IGO_NR_STUB`, `libigonr.a`, `igo_nr.toml`, and topology widget/control linkage.
- **Dependencies:** Connects source code to topology generator configs and mixer controls.
- **Integration role:** Documentation glue across Kconfig, CMake, module manifest, and topology pipeline definition.
- **Risks:** Descriptive only; can drift from implementation if not maintained.
- **Study notes:** Useful quick index before digging into `igo_nr.c` and topology includes.

### `sources/multimedia/sof/src/audio/igo_nr/igo_nr.c`
- **Purpose:** Full SOF processing module adapter for Intelligo NR, including init, config control, format handling, and frame processing.
- **Important symbols/configuration:**  
  - `SOF_IGO_NR_MAX_SIZE` (4096) caps config blob size.  
  - `igo_nr_capture_s16/s24/s32` deinterleave active channel, run NR, re-interleave output.  
  - `igo_nr_lib_process()` bypasses on disabled channel, invalid params, or `nr_bypass`.  
  - `igo_nr_check_params()` enforces 48 kHz-only and channel-count match.  
  - `igo_nr_set_config()/get_config()` handle IPC3/IPC4 control paths and blob updates.  
  - `igo_nr_prepare()` initializes library/streams, sets default processing ON for `active_channel_idx`.  
  - Module registration supports both static and LLEXT (`CONFIG_COMP_IGO_NR_MODULE`).
- **Dependencies:** SOF module adapter APIs, buffer/source/sink APIs, IPC3/IPC4 control structures, data blob handler, `igo_nr_comp.h`, and vendor APIs `IgoLibGetInfo/IgoLibInit/IgoLibProcess`.
- **Integration role:** Runtime bridge between SOF audio pipeline and proprietary NR engine, with per-channel switch control and topology-provided blob config.
- **Risks:**  
  - Intentional race noted in code: default ON in `prepare` may override ALSA/kernel switch state.  
  - Invalid `active_channel_idx` or unsupported rate leads to passthrough/error paths.  
  - Real algorithm accepts only 16-bit internal data; s24/s32 rely on shift/saturation conversions.  
  - IPC4 `get_configuration` unsupported (`-EINVAL`).
- **Study notes:** Start trace from `prepare -> set_capture_func -> process`; verify `IGO_FRAME_SIZE` cadence and whether topology/control definitions align with expected switch semantics.

### `sources/multimedia/sof/src/audio/igo_nr/igo_nr.toml`
- **Purpose:** IPC4-style module entry definition for IGO NR instance metadata and scheduling/pin/mod_cfg parameters.
- **Important symbols/configuration:** `name="IGO_NR"`, `uuid=UUIDREG_STR_IGO_NR`, `instance_count="40"`, `module_type="9"`, `load_type=LOAD_TYPE`, pin descriptors, `mod_cfg` includes `IS_BYTES=4096`, `IBS=128`, `OBS=128`, `CPS=1000000`.
- **Dependencies:** Consumes compile-time macros (`LOAD_TYPE`, `UUIDREG_STR_IGO_NR`, `__COUNTER__`) and topology/module loader tooling.
- **Integration role:** Declares how firmware instantiates and schedules this module in IPC4 environments.
- **Risks:** Mismatch between `mod_cfg` sizes and runtime expectations can cause config or buffering issues.
- **Study notes:** `IS_BYTES=4096` aligns with `SOF_IGO_NR_MAX_SIZE` in C source, suggesting intentional config-size contract.

### `sources/multimedia/sof/src/audio/igo_nr/igo_nr_stub.c`
- **Purpose:** Test/CI stub implementation of vendor API, enabling builds without proprietary `libigonr.a`.
- **Important symbols/configuration:** `IGO_NR_STUB_HANDLE_SIZE=42`; stubbed `IgoLibGetInfo`, `IgoLibInit`, `IgoLibProcess` all return `IGO_RET_OK`.
- **Dependencies:** Shares ABI/types from `igo_nr_comp.h`; selected by `CONFIG_COMP_IGO_NR_STUB`.
- **Integration role:** Preserves link/runtime call flow while bypassing actual NR processing.
- **Risks:** Functional behavior is not representative (no DSP effect), so audio-quality validation is impossible with stub.
- **Study notes:** Handle-size nonzero guard is specifically to avoid allocation failure in `igo_nr_init()`.

