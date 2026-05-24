# Research: sources/multimedia/ffmpeg/compat/atomics/dummy/stdatomic.h

Source group: `group-023267-c2b724e846b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/compat/atomics/dummy/stdatomic.h`

### Purpose
Compatibility shim that mimics a subset of C11 `<stdatomic.h>` for environments where real atomics are unavailable. It lets FFmpeg code compile by providing the same API surface, but with non-atomic fallback behavior.

### Important symbols / configuration
- Initialization and fence macros:
  - `ATOMIC_FLAG_INIT`, `ATOMIC_VAR_INIT`, `atomic_init`
  - `atomic_thread_fence`, `atomic_signal_fence` are no-ops.
- Type aliases:
  - All `atomic_*` typedefs map to `intptr_t` (including bool/integer/size/pointer-related atomic types).
- Core operations:
  - `atomic_store`, `atomic_load` are plain assignments/reads.
  - `atomic_exchange`, `atomic_compare_exchange_strong`, `atomic_fetch_{add,sub,or,xor,and}` implemented as simple read/modify/write inline code.
  - `_explicit` variants ignore memory-order arguments and delegate to base versions.
- Flags:
  - `atomic_flag_test_and_set` uses `atomic_exchange(..., 1)`.
  - `atomic_flag_clear` stores `0`.
- Capability reporting:
  - `atomic_is_lock_free(obj)` always `0`.

### Dependencies
- Only includes `<stdint.h>` for `intptr_t`.
- No compiler intrinsics, no pthreads, no platform atomics.

### Integration role
Part of FFmpeg’s `compat/atomics/dummy` layer. Acts as a last-resort portability header so atomics-using code paths build on constrained/older toolchains. Integration intent is API compatibility, not concurrency correctness.

### Risks
- Not thread-safe: all operations are non-atomic and can race under concurrent access.
- Memory-order semantics are discarded; fences are ineffective.
- `atomic_*` type fidelity is reduced (everything coerced to `intptr_t`), which may hide type-width/representation assumptions.
- Any code relying on true lock-free progress or synchronization guarantees may misbehave.

### Study notes
- Treat this as a compile-time compatibility stub, not a standards-compliant atomic implementation.
- Review build-system selection logic to see when this dummy backend is chosen; correctness depends on avoiding concurrent use in those builds.
- When auditing thread bugs on unusual platforms, confirm whether this header is active before trusting atomic call sites.

