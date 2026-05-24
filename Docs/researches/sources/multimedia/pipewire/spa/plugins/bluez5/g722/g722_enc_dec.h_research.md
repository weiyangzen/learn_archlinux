# Research: sources/multimedia/pipewire/spa/plugins/bluez5/g722/g722_enc_dec.h

Source group: `group-025591-d661346cccd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/g722/g722_enc_dec.h`

- **Purpose**
  - Shared public interface/types for G.722 encoder/decoder in PipeWire BlueZ5 SPA plugin path.
  - Defines codec options, per-band adaptive predictor state, and init/encode/decode APIs.

- **Important symbols / configuration**
  - Flags: `G722_SAMPLE_RATE_8000`, `G722_PACKED`, `G722_FORMAT_DAC12`.
  - Gain/preprocess macros gated by `BUILD_FEATURE_DAC`:
    - `NLDECOMPRESS_APPLY_GAIN`
    - `NLDECOMPRESS_APPLY_GAIN_CONVERTED_DAC`
    - `NLDECOMPRESS_PREPROCESS_*`
  - Core state structs:
    - `g722_band_t`: predictor/history/adaptation variables (`a/ap`, `b/bp`, `d`, `det`, `nb`).
    - `g722_encode_state_t`, `g722_decode_state_t`: mode flags, QMF history `x[24]`, band states, bit buffers.
  - API:
    - `g722_encode_init/release/encode`
    - `g722_decode_init/release/decode` (`decode` includes runtime gain argument `aGain`).

- **Dependencies**
  - Only `<stdint.h>` directly; ABI dependency on matching `.c` implementations.
  - C/C++ interop via `extern "C"`.

- **Integration role**
  - Contract layer between BlueZ5 codec glue and codec implementation files.
  - Carries both classic G.722 flow and product-specific DAC/gain preprocessing hooks.

- **Risks**
  - `*_release()` ownership semantics are ambiguous from header alone (stack vs heap state handling risk).
  - Feature-flagged macro behavior (`BUILD_FEATURE_DAC`) changes sample representation and can cause integration mismatch if callers assume PCM16 only.

- **Study notes**
  - Trace where `options` bits are actually consumed in init paths (not visible here).
  - Verify call-sites enforce consistent lifetime ownership for state structs.

---

## FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/g722/g722_encode.c`

- **Purpose**
  - G.722 encoder implementation (analysis QMF + low/high sub-band ADPCM quantization + codeword emission).

- **Important symbols / configuration**
  - Compile-time toggles:
    - `PACKED_OUTPUT` fixed to `0` (byte-per-code output path active).
    - `BITS_PER_SAMPLE` fixed to `8` (compile-time codeword layout).
    - Optional saturation intrinsic: `BUILD_FEATURE_G722_USE_INTRINSIC_SAT`.
    - Optional reference-compat clamp: `RUN_LIKE_REFERENCE_G722`.
  - Key functions:
    - `saturate(int32_t)`: 16-bit clamp helper.
    - `block4(g722_band_t*, int d)`: adaptive predictor/state update core reused for both bands.
    - `g722_encode_init(...)`: zero init, bitrate-to-`bits_per_sample`, initial `det` seeds.
    - `g722_encode(...)`: frame loop, QMF split, low/high quantization/adaptation, code output.
  - Important tables:
    - Quantizer/adaptation/QMF coefficients: `q6`, `iln`, `ilp`, `wl`, `rl42`, `ilb`, `qm4`, `qm2`, `qmf_coeffs`, `ihn/ihp`, `wh`, `rh2`.

- **Dependencies**
  - `stdlib.h`, `string.h`, and shared declarations in `g722_enc_dec.h`.
  - Behavioral coupling to decoder and transport code expecting specific packing/rate behavior.

- **Integration role**
  - Produces G.722 payload bytes for Bluetooth audio path (BlueZ5 plugin), using internal state across calls.

- **Risks**
  - Explicit in-code `TODO`: odd `len` can overrun input (`amp[j++]` twice without bounds check).
  - `g722_encode_release()` unconditionally `free(s)`: invalid free risk if caller passed non-heap state to `g722_encode_init`.
  - Runtime `s->bits_per_sample` is set in init but encode path selects format via compile-time `BITS_PER_SAMPLE`; potential config drift/false expectation for 56/48 kbps modes.
  - `PACKED_OUTPUT` compile-time constant ignores `packed` mode expectations unless rebuilt.

- **Study notes**
  - Confirm real build flags in PipeWire tree to know whether packing/bitrate variability is actually supported.
  - Audit call-sites for even-sample framing and state allocation ownership.
  - Compare with decode implementation to ensure bitstream layout assumptions match exactly.

