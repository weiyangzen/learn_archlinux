# Research: sources/multimedia/sof/src/include/sof/audio/smart_amp/smart_amp.h

Source group: `group-025890-30be97b82d16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/audio/smart_amp/smart_amp.h`

### Purpose
Defines the Smart Amplifier abstraction contract in SOF: a generic wrapper layer plus a solution-specific inner model layer. This header is the interface boundary for lifecycle, memory management, format negotiation, audio processing (FF/FB), and runtime config exchange.

### Important Symbols / Configuration
- Include guard: `__SOF_AUDIO_DSM_H__`.
- Channel/frame sizing constants:
  - `SMART_AMP_FF_MAX_CH_NUM` = 2
  - `SMART_AMP_FF_OUT_MAX_CH_NUM` = 4
  - `SMART_AMP_FB_MAX_CH_NUM` = 4
  - `SMART_AMP_FRM_SZ` = 48 (1 ms frame block)
  - Buffer size macros (`SMART_AMP_FF_BUF_SZ`, `SMART_AMP_FB_BUF_SZ`, `*_DB_SZ`).
- Core structs:
  - `smart_amp_mod_data_base`: mandatory leading base in vendor model struct (`dev`, `mod_ops`).
  - `smart_amp_buf`: pointer + size managed by generic layer.
  - `smart_amp_mod_stream`: intermediate stream descriptor (`buf`, `channels`, `frame_fmt`, `consumed/produced`).
- Memory block enum: `smart_amp_mod_memblk` with `PRIVATE`, `FRAME`, `PARAM`.
- Format conversion mapping:
  - function pointer types `smart_amp_src_func`, `smart_amp_sink_func`
  - `smart_amp_func_map`, `src_sink_func_map[]`
  - `smart_amp_get_src_func()`, `smart_amp_get_sink_func()`
- Inner-model API:
  - factory `mod_data_create()`
  - mandatory vtable `struct inner_model_ops` (`init`, `query_memblk_size`, `set_memblk`, `get_supported_fmts`, `set_fmt`, `ff_proc`, `fb_proc`, `get_config`, `set_config`, `reset`).

### Dependencies
- SOF platform/component headers: `sof/platform.h`, `sof/audio/component.h`.
- SOF types referenced by interface:
  - `struct comp_dev`
  - `struct audio_stream`
  - `struct sof_ipc_ctrl_data`
  - frame formats aligned with `enum sof_ipc_frame`.

### Integration Role
- Acts as the stable contract between:
  - generic component implementation (`smart_amp_generic.c`) and
  - one selected solution-specific implementation (`smart_amp_${SOLUTION}.c`, Kconfig-mutually-exclusive).
- Generic layer owns allocations for both itself and inner model, and orchestrates lifecycle callbacks via `inner_model_ops`.
- Establishes cross-pipeline handling for feed-forward playback path and feedback capture path.

### Risks / Constraints
- Strict ordering assumptions in lifecycle calls (`query_memblk_size` → allocation → `set_memblk`, format negotiation before processing).
- Format policy note: inner model bit depth must be `>=` stream bit depth; mismatch can fail pipeline start.
- Single implementation per build (Kconfig exclusivity) limits mixed-solution support.
- Correctness depends on inner model setting `consumed/produced` accurately in processing callbacks.
- Comments indicate potential typo (`conusmed`) but semantic intent is clear.

### Study Notes
- Read alongside `smart_amp_generic.c` to confirm exact call sequence and error handling paths.
- Verify how `src_sink_func_map[]` resolves conversion/remap combos and fallback behavior.
- Inspect a concrete `smart_amp_${SOLUTION}.c` to see real `mod_data_create()` layout and memblk usage patterns.
- Track where `get_config`/`set_config` are wired to byte control IPC to understand control-plane limits/validation.

