# Research: sources/multimedia/sof/src/include/sof/audio/MaxxEffect/Process/MaxxEffect_Process.h

Source group: `group-025871-5ed7b49bce99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/audio/MaxxEffect/Process/MaxxEffect_Process.h`

**Purpose**
- Public API declaration for runtime audio processing: `MaxxEffect_Process(...)`.
- Defines the contract for moving samples from input stream array to output stream array using an already-initialized `MaxxEffect_t`.

**Important symbols / configuration**
- `MaxxStatus_t MaxxEffect_Process(MaxxEffect_t *effect, MaxxStream_t * const inputStreams[], MaxxStream_t * const outputStreams[])`.
- Stream format expectations are strict: all runtime streams must match the format used at initialization.
- Stream counters semantics:
  - Input `numProcessedSamples` is set to consumed samples.
  - Output `numAvailableSamples` is set to produced samples.
- Supports in-place processing (same buffer referenced by input/output streams) only when input/output sample rates match.
- Doxygen example highlights typical fixed-point stereo (`Q1.31`, interleaved, 48 kHz) and frame-size divisibility caveat.

**Dependencies**
- `MaxxEffect.h` for `MaxxEffect_t`.
- `MaxxStatus.h` for return type / error signaling.
- `MaxxStream.h` for stream struct and sample counters.
- C/C++ linkage guard via `extern "C"`.

**Integration role**
- Core data-path entry point called repeatedly by host/driver pipeline after initialization.
- Bridges external buffer management (`MaxxStream_t`) with internal DSP framing; caller must handle leftover samples and scheduling.

**Risks / edge cases**
- Format mismatch vs init format can cause failure or undefined behavior depending on implementation checks.
- In-place use with rate conversion is unsafe per contract.
- Non-divisible host frame sizes may leave unread input samples (explicitly documented).
- Caller must validate post-call counters; incorrect assumptions can desync pipeline bookkeeping.

**Study notes**
- Follow up with implementation source to confirm exact status codes and partial-frame behavior.
- Cross-reference docs for stream-array mapping (`CoreConcepts_DataPath_Streams`) and any resampling path rules.
- Verify whether function is real-time safe (allocation-free/lock-free) in implementation.

---

### FILE: `sources/multimedia/sof/src/include/sof/audio/MaxxEffect/Process/MaxxEffect_Reset.h`

**Purpose**
- Public API declaration for state reset: `MaxxEffect_Reset(...)`.
- Clears internal processing states/meters while preserving current configuration.

**Important symbols / configuration**
- `MaxxStatus_t MaxxEffect_Reset(MaxxEffect_t *effect)`.
- Explicit usage constraint: call only when effect is inactive (`MaxxEffect_GetActive == 0`) to avoid audio artifacts.

**Dependencies**
- `MaxxEffect.h` for effect handle/type.
- `MaxxStatus.h` for status return.
- Uses Doxygen links to internal state/meter documentation and active-state getter.

**Integration role**
- Lifecycle/control-plane API used during stop/reconfigure/restart flows.
- Allows deterministic restart of DSP history without full reinitialization.

**Risks / edge cases**
- Reset during active processing may produce audible glitches/artifacts (documented).
- If host does not enforce inactive precondition, behavior quality may degrade even if call succeeds.
- Potential race risk in multithreaded control/audio contexts unless caller serializes access.

**Study notes**
- Inspect implementation for what exactly is reset (delay lines, detector history, metering accumulators, etc.).
- Confirm whether reset is idempotent and whether it touches runtime counters visible in stream interfaces.
- Trace where host framework toggles `MaxxEffect_GetActive` to ensure safe reset sequencing.

