# Research: sources/multimedia/sof/src/audio/stft_process/tune/setup_stft_process.m

Source group: `group-025813-c58b3c890af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/stft_process/tune/setup_stft_process.m`

**Purpose**
- Generates STFT_PROCESS topology config blobs for multiple `(frame_length, frame_shift)` presets and writes them as `.conf` artifacts.
- Acts as an offline tuning/export script (Octave/MATLAB style), not runtime DSP logic.

**Important symbols and configuration**
- `setup_stft_process(cfg)`: sets common defaults, then emits 5 configs:
  - `hann_192_48.conf`
  - `hann_512_128.conf`
  - `hann_768_120.conf`
  - `hann_1024_256.conf`
  - `hann_1536_240.conf`
- Core defaults:
  - `cfg.tplg_ver = 2`, `cfg.ipc_ver = 4`
  - `cfg.sample_frequency = 48000`, `cfg.channel = 0`
  - `cfg.window_type = 'hann'` (for all shipped presets)
- `export_stft_process_setup(cfg)`:
  - Creates a binary blob with ABI header + 64-byte payload (`nbytes_data = 64`).
  - Writes fields in little-endian with helpers `add_w16b/add_w32b`.
  - Exports via `sof_tplg2_write(..., "stft_process_config", ...)`.

**Data layout encoded**
- ABI header from `sof_get_abi(...)`.
- Payload starts with:
  - payload size (`w32`)
  - 8 reserved `w32` words
- Then STFT params:
  - sample rate (`Q0`, w32)
  - window gain compensation (`Q31`, w32)
  - reserved (`w32`)
  - channel (`w16`)
  - FFT length (`w16`)
  - FFT hop (`w16`)
  - reserved (`w16`)
  - enum pad (`w32`)
  - window enum index (`w32`)

**Dependencies**
- External/common tooling via `cfg.common_path`:
  - `sof_get_abi`, `sof_tplg2_write` (and possibly related utilities).
- Signal/window functions: `boxcar`, `blackman`, `hamming`, `hann`.
- Uses `addpath/rmpath` to temporarily expose common tooling.

**Integration role**
- Produces topology include configs under:
  - `tools/topology/topology2/include/components/stft_process/`
- These generated files are intended to be consumed by topology build flow for STFT_PROCESS component configuration.

**Risks / maintenance concerns**
- `nbytes_data = 64` is hardcoded; must stay synchronized with firmware ABI struct expectations.
- `q_convert` uses simple rounding with no explicit saturation checks.
- Limited validation: no explicit checks for invalid `frame_shift/frame_length` relationships.
- Relative paths are fragile if script is run from unexpected working directory.
- Endianness is explicitly little-endian; portability assumptions are implicit.

**Study notes**
- Window enum mapping in `get_window`: `rectangular=0`, `blackman=1`, `hamming=2`, `hann=3`, `povey=4`.
- Gain compensation formula: `iwg = hop / sum(win.^2)`; exported in Q31 for runtime normalization behavior.

