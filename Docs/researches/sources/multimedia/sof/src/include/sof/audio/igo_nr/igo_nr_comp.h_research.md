# Research: sources/multimedia/sof/src/include/sof/audio/igo_nr/igo_nr_comp.h

Source group: `group-025881-95093d27e154`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/audio/igo_nr/igo_lib.h`

**Purpose**
Defines the public C interface and core data contracts for the proprietary Intelligo iGo NR library: lifecycle (`GetInfo`/`Init`) and per-frame processing (`Process`).

**Important symbols / configuration**
- `enum IgoRet`: normalized library return codes (`IGO_RET_OK`, invalid args, unsupported sample rate, channel errors, param access errors, etc.).
- `enum IgoDataWidth`: supported sample widths (`16BIT`, `24BIT`).
- `struct IgoLibInfo`: library versioning + `handle_size` (caller likely allocates handle storage based on this).
- `struct IgoStreamData`: stream payload descriptor (`data`, width, sample count, sample rate).
- `struct IgoLibConfig`: algorithm name + in/ref/out channel counts.
- APIs:
  - `IgoLibGetInfo(struct IgoLibInfo *info)`
  - `IgoLibInit(void *handle, const struct IgoLibConfig *config, void *param)`
  - `IgoLibProcess(void *handle, const struct IgoStreamData *in, const struct IgoStreamData *ref, const struct IgoStreamData *out)`

**Dependencies**
- Only standard `<stdint.h>` in this header.
- C/C++ ABI guard via `extern "C"`.

**Integration role**
This is the ABI boundary between SOF component code and vendor NR DSP library. SOF-side code must construct `IgoLibConfig`/`IgoStreamData`, manage handle memory, and map library return values into component behavior.

**Risks / caveats**
- Doc states default support is **16 kHz / 48 kHz, 16-bit** only; mismatch handling must be strict.
- `out` parameter of `IgoLibProcess` is declared `const struct IgoStreamData *out`; that is unusual for an output stream descriptor (possible API quirk; caller still provides writable `out->data`).
- Handle allocation contract depends on `handle_size`; incorrect sizing would be critical.
- Proprietary/trade-secret notice implies limited visibility/debuggability of internals.

**Study notes**
- Trace where `handle_size` is consumed to confirm memory ownership/allocation policy.
- Verify all call sites validate sample rate/format/channel counts before invoking `IgoLibProcess`.
- Check how SOF maps `IgoRet` failures to IPC/runtime errors.

---

### FILE: `sources/multimedia/sof/src/include/sof/audio/igo_nr/igo_nr_comp.h`

**Purpose**
Defines the SOF iGo NR component’s private runtime state (`struct comp_data`) and local constants for frame/buffer sizing.

**Important symbols / configuration**
- Macros:
  - `IGO_FRAME_SIZE 768`
  - `IGO_NR_IN_BUF_LENGTH` / `IGO_NR_OUT_BUF_LENGTH` both set to frame size.
- `struct comp_data` key fields:
  - Library integration: `p_handle`, `igo_lib_info`, `igo_lib_config`, `igo_stream_data_in/ref/out`.
  - Model/config management: `model_handler`, `config` (`struct sof_igo_nr_config` blob).
  - Audio buffers: `int16_t in[...]`, `out[...]`.
  - Per-channel gating: `process_enable[SOF_IPC_MAX_CHANNELS]`.
  - Validation state: `invalid_param` comment says sample rate != 16000.
  - Runtime formats/rates: `sink_rate/source_rate`, `sink_format/source_format`.
  - Processing dispatch: function pointer `igo_nr_func(...)`.

**Dependencies**
- SOF platform and audio abstractions:
  - `<sof/platform.h>`
  - `<sof/audio/audio_stream.h>`
  - `<user/igo_nr.h>`
- Vendor interface:
  - `<sof/audio/igo_nr/igo_lib.h>`

**Integration role**
This struct is the glue between SOF pipeline endpoints (`sof_source`/`sof_sink`) and vendor NR processing API. It stores negotiated stream params, temporary frame buffers, model blob state, and selected processing routine.

**Risks / caveats**
- Hard-coded frame/buffer size (`768`) can become incompatible if library frame expectations differ by rate/format.
- Internal buffers are `int16_t`; this may constrain effective support despite `IgoDataWidth` including 24-bit.
- `invalid_param` comment explicitly ties validity to 16 kHz, potentially stricter than library note (which also mentions 48 kHz default support).
- Channel enable array bound by `SOF_IPC_MAX_CHANNELS`; must align with runtime channel config.
- Function-pointer dispatch (`igo_nr_func`) requires correct initialization before run-time processing.

**Study notes**
- Inspect implementation files to see when `igo_nr_func` is assigned and how fallback/error paths are handled.
- Confirm whether 48 kHz is actually supported in component logic or rejected via `invalid_param`.
- Review blob handler usage to understand model/parameter update timing vs streaming path.

