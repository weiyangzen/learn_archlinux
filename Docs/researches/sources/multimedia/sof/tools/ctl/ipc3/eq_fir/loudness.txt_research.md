# Research: sources/multimedia/sof/tools/ctl/ipc3/eq_fir/loudness.txt

Source group: `group-026140-3c25a53f1d49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/ctl/ipc3/eq_fir/flat.txt`
- **Purpose**: IPC3 FIR-EQ preset that yields a flat response via a trivial FIR definition.
- **Important symbols/config**:
  - TLV/control tag `3` (`SOF_CTRL_CMD_BINARY`), total blob bytes `88`.
  - ABI header: magic `0x00464F53` (`SOF_ABI_MAGIC`), `type=0`, `size=56`, ABI `0x0301d001` (SOF ABI 3.29.1).
  - EQ payload (`struct sof_eq_fir_config`): `channels_in_config=2`, `number_of_responses=1`, `assign_response=[0,0]`.
  - Response 0 (`struct sof_fir_coef_data`): `length=4`, `out_shift=-1`, coeffs `[16384,0,0,0]` (Q1.15).
- **Dependencies**: Format defined by `src/include/user/eq.h`; produced by tune flow (`sof_example_fir_eq.m` + `sof_eq_fir_blob_*`); consumed by `sof-ctl` and `eq_fir_init_coef()` in `src/audio/eq_fir/eq_fir.c`.
- **Integration role**: Valid “no-op EQ” that still routes through FIR response assignment (`resp=0`), useful as baseline/known-good config.
- **Risks**: Looks like bypass but is not `-1` bypass; still uses FIR response mapping path.
- **Study notes**: Decode as little-endian u32 CSV -> bytes -> ABI header (32B) -> FIR config payload.

### `sources/multimedia/sof/tools/ctl/ipc3/eq_fir/loudness.txt`
- **Purpose**: IPC3 FIR-EQ loudness preset with long FIR taps for audible contouring.
- **Important symbols/config**:
  - Tag `3`, total bytes `616`, ABI size `584`, same ABI/magic/type as above.
  - EQ payload: `channels_in_config=4`, `number_of_responses=2`, `assign_response=[1,1,1,1]`.
  - Response 0: pass-like FIR (`length=4`, `out_shift=-1`, `[16384,0,0,0]`).
  - Response 1: loudness FIR (`length=252`, `out_shift=0`), 252 taps (Q1.15), padded to multiple-of-4 as required.
- **Dependencies**: Generated in `sof_example_fir_eq.m` (“Example 1: Loudness”); runtime checks/enforcement in `eq_fir_init_coef()`.
- **Integration role**: Multi-response blob where all configured channels select the loudness response; response 0 remains embedded as alternate/pass option.
- **Risks**: High CPU/latency footprint vs short filters; channel map is fixed to 4 channels in blob.
- **Study notes**: This file is the best reference for multi-response FIR blob layout (assign vector + chained response blocks).

### `sources/multimedia/sof/tools/ctl/ipc3/eq_fir/mid.txt`
- **Purpose**: IPC3 FIR-EQ mid-boost preset.
- **Important symbols/config**:
  - Tag `3`, total bytes `160`, ABI size `128`, same ABI/magic/type.
  - EQ payload: `channels_in_config=2`, `number_of_responses=1`, `assign_response=[0,0]`.
  - Single response: `length=40`, `out_shift=1`, signed Q1.15 tap sequence (mixed positive/negative values), length already 4-aligned.
- **Dependencies**: Generated from `midboost_fir_eq()` path in `sof_example_fir_eq.m`; parsed/validated by FIR module (`user/eq.h` + `eq_fir.c`).
- **Integration role**: Practical “real EQ” sample (nontrivial taps) for stereo pipelines.
- **Risks**: Manual CSV edits are error-prone (signed 16-bit semantics hidden inside u32 words).
- **Study notes**: Good compact example to test FIR parsing without the heavy 252-tap loudness cost.

### `sources/multimedia/sof/tools/ctl/ipc3/eq_fir/pass.txt`
- **Purpose**: Explicit bypass preset for FIR EQ component.
- **Important symbols/config**:
  - Same ABI envelope as `flat.txt` (`88` total bytes, `56` payload bytes).
  - EQ payload: `channels_in_config=2`, `number_of_responses=1`, `assign_response=[-1,-1]`.
  - Embedded response block is still pass-like (`length=4`, `out_shift=-1`, `[16384,0,0,0]`) but unused when assignment is `-1`.
- **Dependencies**: Bypass semantics from `eq_fir_init_coef()` (`resp < 0` => `fir_reset()` and channel bypass).
- **Integration role**: Canonical runtime bypass control value for EQ_FIR kcontrols/topologies.
- **Risks**: Confusion with `flat.txt`; both sound neutral, but this one bypasses processing logic per-channel.
- **Study notes**: Use this file when validating control-plane bypass switching behavior, not filter-shape behavior.

