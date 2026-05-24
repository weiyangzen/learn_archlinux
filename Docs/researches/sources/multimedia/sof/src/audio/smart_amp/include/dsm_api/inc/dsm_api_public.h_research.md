# Research: sources/multimedia/sof/src/audio/smart_amp/include/dsm_api/inc/dsm_api_public.h

Source group: `group-025797-c1640f54f716`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/smart_amp/include/dsm_api/inc/dsm_api_public.h`

### Purpose
Public C API surface for a DSM smart-amp module (likely vendor DSP library integration). It defines:
- command/channel ID encoding helpers,
- default runtime constants,
- init/memory/query parameter structs,
- error/status codes,
- function prototypes for lifecycle, feedforward/feedback processing, and batched param set/get.

### Important Symbols / Configuration
- Command/channel macros:
  - `DSM_CH_MASK`, `DSM_CH1_BITMASK`, `DSM_CH2_BITMASK`
  - `DSM_SET_STEREO_CMD_ID`, `DSM_SET_CMD_ID`
- Defaults:
  - `DSM_DEFAULT_NUM_CHANNEL` = 2
  - `DSM_DEFAULT_SAMPLE_RATE` = 48000
  - `DSM_DEFAULT_NUM_EQ` = 8
  - `DSM_DEFAULT_MAX_NUM_PARAM` = 250
- Payload sizing:
  - `DSM_GET_PARAM_SZ_PAYLOAD` = `1 + channels`
  - `DSM_SET_PARAM_SZ_PAYLOAD` = `channels*2 + 1`
- Structs:
  - `dsm_api_memory_size_ext_t` (memory sizing request/response)
  - `dsm_api_init_ext_t` (init-time runtime config and delay/circular buffer pointers)
- Status enum `DSM_API_MESSAGE` is bitmask-style (`1 << n`) with warnings/errors plus `DSM_API_OK`.
- API calls:
  - `dsm_api_get_mem` -> must be first
  - `dsm_api_init` -> after memory sizing
  - `dsm_api_ff_process` (PCM forward path)
  - `dsm_api_fb_process` (current/voltage feedback path)
  - `dsm_api_set_params`, `dsm_api_get_params` (batched control plane)

### Dependencies
- No direct includes; relies on C built-in types (`int`, `short`, `void*`).
- Implicit dependency on external command-ID definitions (referenced in comments, not declared here), and on caller-owned module memory/buffers.

### Integration Role
Defines the ABI contract between SOF/framework code and DSM module binary/implementation:
- framework allocates module memory,
- framework controls frame/sample flow and channel masks,
- framework serializes command/parameter payloads in exact expected layout.

### Risks / Fragility
- ABI assumptions:
  - `int` assumed 32-bit and `short` assumed 16-bit PCM.
- Pointer-ownership and size correctness are caller-critical (`iparamsize`, buffer layouts, sample counters).
- Channel mask behavior includes negative control values (swap/route), easy to misuse.
- Error enum mixes warning/error bits; consumers must treat as flags, not just single value.
- Magic command ranges/constants (e.g., adaptive param range, string param exceptions) require matching external command tables.

### Study Notes
- Verify where command IDs are defined (likely another DSM command header) and how stereo bitmasking is applied in callers.
- Trace call ordering in integration code to confirm strict `get_mem -> init -> process/set/get`.
- Check how callers interpret non-`OK` bitmask returns (especially warnings).
- Confirm batching formats for `set/get_params` against implementation-side parser to avoid alignment/packing bugs.

