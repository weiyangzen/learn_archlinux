# Research: sources/base-system/btrfs-progs/crypto/blake2b-ref.c

## Purpose
Primary BLAKE2b implementation: reference compressor, streaming API, keyed init, and runtime SIMD dispatch.

## Important symbols/config
- Constants: `blake2b_IV`, `blake2b_sigma`.
- State helpers: `blake2b_set_lastnode`, `blake2b_set_lastblock`, `blake2b_increment_counter`, `blake2b_init0`.
- Compression core: `blake2b_compress_ref` with `G`/`ROUND` macros.
- Function pointer dispatch: `blake2b_compress` selected in `blake2_init_accel()` via `cpu_has_feature` and `HAVE_CFLAG_*`.
- Public API implementations: `blake2b_init*`, `blake2b_update`, `blake2b_final`.

## Dependencies
- `blake2.h`, `blake2-impl.h`, `common/cpu-utils.h`.
- Optional optimized symbols from SIMD compilation units.

## Integration role
- Canonical behavior and fallback path; all providers using builtin BLAKE2 pass through this API.

## Risks
- Correct counter/finalization semantics are critical; regressions here affect all backends.
- Function-pointer dispatch must track available compiled objects and CPU flags.

## Study notes
- Key wiping is done for temporary key block and final buffer, but long-lived `blake2b_state` lifetime is caller-managed.
