### `sources/multimedia/sof/tools/topology/topology2/include/components/stft_process/hann_1024_256.conf`
- **Purpose:** Prebuilt IPC4 bytes blob for STFT_PROCESS bench control profile `hann_1024_256`.
- **Important symbols/config:**  
  - Top-level control payload key: `Object.Base.data."stft_process_config"`.  
  - ABI header decodes as: `magic=SOF_IPC4_ABI_MAGIC ("SOF4")`, `type=0`, `size=0x40` (64-byte payload), `abi=0x0301d001`.  
  - Payload matches `struct sof_stft_process_config` (from `stft_process.h`):  
    - `size=64`, `sample_frequency=48000`, `window_gain_comp=0x556ab001` (~0.6673 Q1.31), `channel=0`, `frame_length=1024`, `frame_shift=256`, `pad=0 (STFT_PAD_END)`, `window=3 (STFT_HANN_WINDOW)`.
- **Dependencies/integration role:** Selected via `BENCH_STFT_PROCESS_PARAMS=hann_1024_256` and injected by bench control includes (`stft_process_controls_{capture,playback}.conf`) into STFT module runtime config.
- **Risks:** Opaque hex blob; easy to break by manual edit. Hard-coded `48000` and `channel=0` can fail/misroute with mismatched stream rate or intended channel selection.
- **Study notes:** 1024/256 at 48 kHz gives ~21.33 ms window, ~5.33 ms hop (75% overlap), favoring frequency resolution over latency.

### `sources/multimedia/sof/tools/topology/topology2/include/components/stft_process/hann_1536_240.conf`
- **Purpose:** STFT_PROCESS bench profile for larger Hann frame geometry (`1536/240`).
- **Important symbols/config:** Same ABI/header pattern as above; decoded payload fields:  
  - `sample_frequency=48000`, `window_gain_comp=0x355e3a5f` (~0.4169 Q1.31), `channel=0`, `frame_length=1536`, `frame_shift=240`, `pad=0`, `window=3`.
- **Dependencies/integration role:** Routed by `BENCH_STFT_PROCESS_PARAMS=hann_1536_240` in benchmark topology target generation and control include mapping.
- **Risks:** Same blob-maintenance risk; this larger frame raises buffering/latency pressure and may be less suitable for low-latency paths.
- **Study notes:** 1536/240 at 48 kHz is 32 ms window, 5 ms hop (~84.4% overlap), very dense overlap for smoother spectral tracking.

### `sources/multimedia/sof/tools/topology/topology2/include/components/stft_process/hann_192_48.conf`
- **Purpose:** Small-window STFT_PROCESS bench profile (`192/48`) for fast temporal updates.
- **Important symbols/config:** Same ABI/header pattern; decoded payload:  
  - `sample_frequency=48000`, `window_gain_comp=0x55c7b4f1` (~0.6702 Q1.31), `channel=0`, `frame_length=192`, `frame_shift=48`, `pad=0`, `window=3`.
- **Dependencies/integration role:** Exposed through bench bytes control lookup key `hann_192_48` for playback/capture test topologies.
- **Risks:** Small FFT size limits frequency discrimination; still fixed to 48 kHz and left channel.
- **Study notes:** 4 ms window and 1 ms hop (75% overlap) is latency-friendly and useful for rapid transients.

### `sources/multimedia/sof/tools/topology/topology2/include/components/stft_process/hann_512_128.conf`
- **Purpose:** Mid-size Hann STFT bench profile (`512/128`).
- **Important symbols/config:** Same ABI/header pattern; decoded payload:  
  - `sample_frequency=48000`, `window_gain_comp=0x55801560` (~0.6680 Q1.31), `channel=0`, `frame_length=512`, `frame_shift=128`, `pad=0`, `window=3`.
- **Dependencies/integration role:** Bound to `BENCH_STFT_PROCESS_PARAMS=hann_512_128`; consumed by STFT module `set_config` path requiring exact `sizeof(struct sof_stft_process_config)`.
- **Risks:** Binary format tightly coupled to struct packing and ABI expectations; drift in struct layout or enum values would invalidate existing blobs.
- **Study notes:** ~10.67 ms window and ~2.67 ms hop (75% overlap), common compromise between time and frequency resolution.

### `sources/multimedia/sof/tools/topology/topology2/include/components/stft_process/hann_768_120.conf`
- **Purpose:** Alternative dense-overlap Hann STFT bench profile (`768/120`).
- **Important symbols/config:** Same ABI/header pattern; decoded payload:  
  - `sample_frequency=48000`, `window_gain_comp=0x35672261` (~0.4172 Q1.31), `channel=0`, `frame_length=768`, `frame_shift=120`, `pad=0`, `window=3`.
- **Dependencies/integration role:** Selected by `BENCH_STFT_PROCESS_PARAMS=hann_768_120` and passed as control bytes in bench topologies.
- **Risks:** Non-power-of-two frame length may stress assumptions in external analysis tooling; runtime code allows it if constraints pass (`frame_length % 4 == 0`, `frame_shift % 2 == 0`).
- **Study notes:** 16 ms window with 2.5 ms hop (~84.4% overlap), likely tuned for smoother frame-to-frame continuity with moderate spectral detail.
