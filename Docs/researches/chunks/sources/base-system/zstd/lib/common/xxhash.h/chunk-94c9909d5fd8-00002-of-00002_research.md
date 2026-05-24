## CHUNK: `sources/base-system/zstd/lib/common/xxhash.h` (bytes 262144–262488)

### Purpose
This fragment is the header epilogue that closes conditional compilation and C/C++ linkage scopes for `xxhash.h`. It finalizes compile-option handling and ends feature guards.

### Important symbols / configuration
- `__GNUC__`, `!__clang__`, `__OPTIMIZE__`, `XXH_SIZE_OPT <= 0`:
  - Used to gate `#pragma GCC pop_options` so GCC-only option state is restored under matching optimization conditions.
- `__cplusplus`:
  - Closes `extern "C"` block for C++ consumers.
- `XXH_NO_LONG_LONG`, `XXH_NO_XXH3`, `XXH_IMPLEMENTATION`:
  - Closing `#endif` guards indicate major feature/implementation toggles were active earlier in the file.

### Dependencies
- Compiler preprocessor behavior (GCC vs Clang detection).
- GCC pragma stack semantics (`push_options`/`pop_options` pairing expected from earlier code).
- C/C++ linkage conventions (`extern "C"`).

### Integration role
- Acts as structural closure for the whole header’s macro/feature layout.
- Ensures translation units including this file exit with balanced preprocessor scopes and restored compiler options.

### Risks
- If earlier `#pragma GCC push_options` conditions diverge from this `pop_options` guard, pragma stack imbalance could occur.
- Misconfigured feature macros (`XXH_NO_XXH3`, `XXH_NO_LONG_LONG`, etc.) can exclude code paths unexpectedly.
- Partial edits near closing guards are high-risk for mismatched `#if/#endif` nesting.

### Study notes
- Verify matching `push_options` block earlier in the same header under identical conditions.
- Trace where `XXH_SIZE_OPT` is defined to understand optimization-path behavior.
- Because this is only the file tail, functional hashing logic is not visible in this chunk.
