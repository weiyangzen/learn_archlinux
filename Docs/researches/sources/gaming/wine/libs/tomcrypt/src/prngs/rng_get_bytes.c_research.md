# Research: sources/gaming/wine/libs/tomcrypt/src/prngs/rng_get_bytes.c

Source group: `group-020247-d2f48cf9eece`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/prngs/rc4.c`

- **Purpose**: Implements LibTomCrypt PRNG descriptor `rc4_desc` using RC4 stream cipher state (`prng->rc4.s`) with lifecycle hooks (`start/add_entropy/ready/read/done/export/import/test`).
- **Important symbols/configuration**: Compiled under `LTC_RC4`; thread safety via `LTC_MUTEX_*`; pre-ready entropy is XOR-accumulated into a 256-byte buffer; post-ready entropy triggers rekey from generated keystream + new input; drops first 3072 bytes (12×256) after setup/rekey to mitigate early RC4 biases.
- **Dependencies**: `rc4_stream_setup`, `rc4_stream_keystream`, `rc4_stream_done`, `compare_testvector`, memory helpers (`XMEMSET`, `XMEMCPY`, `zeromem`), common error codes/macros (`CRYPT_*`, `LTC_ARGCHK`).
- **Integration role**: One selectable PRNG backend in `prng_descriptor[]`; supports state serialization via `export/import` (export emits fresh PRNG output bytes, import reseeds via `start` + `add_entropy`).
- **Risks/limitations**: RC4 is legacy and cryptographically weak by modern standards; `export` is not true internal-state export (it consumes stream output), so semantics are “reseed material export” rather than exact state snapshot; `rc4_import` does not call `ready`, so caller must finalize before reads.
- **Study notes**: Self-test validates deterministic checkpoints (`t1/t2/t3`) across reseed/export/import flow; readiness gate is strict (`rc4_read` returns 0 before `ready`).

### `sources/gaming/wine/libs/tomcrypt/src/prngs/rng_get_bytes.c`

- **Purpose**: Provides portable system-entropy acquisition API `rng_get_bytes(out, outlen, callback)` used to seed PRNGs or directly supply secure random bytes.
- **Important symbols/configuration**: `LTC_RNG_GET_BYTES` enables file; source priority is optional custom `ltc_rng` (`LTC_PRNG_ENABLE_LTC_RNG`) → platform RNG (`_rng_win32` or `_rng_nix`) → ANSI timing fallback (`_rng_ansic` when not `_WIN32_WCE`).
- **Dependencies**: Platform APIs/files (`RtlGenRandom` on Windows; `/dev/urandom` or `/dev/random` on Unix with `LTC_DEVRANDOM`), stdio for file reads unless `LTC_NO_FILE`, clock primitive `XCLOCK` for ANSI fallback.
- **Integration role**: Central entropy provider for `rng_make_prng` and `sprng_read`; abstraction point for embedding/custom RNG via global function pointer `ltc_rng`.
- **Risks/limitations**: ANSI fallback is entropy-quality sensitive and can be weak/predictable in low-jitter environments; `_rng_win32` ignores return status and always returns `len`; Unix path reads once and may return partial data without retry loop.
- **Study notes**: Callback is mainly meaningful for slow RNG scenarios but is unused in platform-specific `_rng_nix`/`_rng_win32` implementations here.

### `sources/gaming/wine/libs/tomcrypt/src/prngs/rng_make_prng.c`

- **Purpose**: High-level helper to initialize any registered PRNG from system RNG entropy (`rng_make_prng(bits, wprng, prng, callback)`).
- **Important symbols/configuration**: Guarded by `LTC_RNG_MAKE_PRNG`; validates PRNG index with `prng_is_valid`; accepts entropy request range 64..1024 bits; converts bits to bytes and doubles seed length (`*2`) before `add_entropy`.
- **Dependencies**: `prng_descriptor[wprng]` function table (`start`, `add_entropy`, `ready`), `rng_get_bytes`, shared error codes.
- **Integration role**: Standard creation path that bridges OS RNG and algorithm-specific PRNG implementations, ensuring consistent initialization sequence.
- **Risks/limitations**: On failure after `start`, function exits without explicit cleanup (`done` not called); fixed local seed buffer is 256 bytes, matching max doubled request (1024 bits => 256 bytes) with little safety margin for future range changes.
- **Study notes**: Seed-size rounding handles non-byte-aligned bit inputs; doubling likely intended as conservative oversampling before mixing into PRNG state.

### `sources/gaming/wine/libs/tomcrypt/src/prngs/sprng.c`

- **Purpose**: Implements `sprng_desc`, a “secure PRNG wrapper” that delegates reads directly to system RNG via `rng_get_bytes` rather than maintaining internal cipher state.
- **Important symbols/configuration**: Enabled by `LTC_SPRNG`; descriptor `export_size` is `0`; lifecycle methods (`start/add_entropy/ready/done/import/export`) are mostly no-ops returning `CRYPT_OK`.
- **Dependencies**: `rng_get_bytes`, common argument/error macros.
- **Integration role**: Lets APIs expecting a PRNG descriptor use direct OS randomness transparently; behaves as adapter between PRNG interface and RNG function.
- **Risks/limitations**: No internal state means `add_entropy/import/export` are semantic placeholders; output quality and availability fully depend on `rng_get_bytes` backend chain and compile-time configuration.
- **Study notes**: Self-test only checks that calls succeed and bytes can be read, not deterministic vectors (appropriate for non-deterministic system RNG wrapper).

