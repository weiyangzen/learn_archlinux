# Research: sources/security/openssl/crypto/kdf/build.info

Source group: `group-026880-cb8c88ca46d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/kdf/build.info`

- **Purpose**: OpenSSL build metadata for the `crypto/kdf` area; declares what gets compiled into `libcrypto`.
- **Important symbols/configuration**:
  - `LIBS=../../libcrypto`: targets the `libcrypto` library.
  - `SOURCE[../../libcrypto]=kdf_err.c`: adds `kdf_err.c` to that library’s source list.
- **Dependencies**: Relies on OpenSSL’s `build.info`-driven build system and the existence of `../../libcrypto` as a build target.
- **Integration role**: Wires KDF error-module source into the main crypto library, ensuring link-time inclusion when enabled.
- **Risks**:
  - If source registration is wrong/missing, error-related object code may be omitted silently.
  - Path-sensitive config can break with directory layout changes.
- **Study notes**:
  - This file is declarative only; behavior is determined by OpenSSL’s top-level build generation.
  - Good place to confirm whether KDF error plumbing is included in a specific build variant.

## FILE: `sources/security/openssl/crypto/kdf/kdf_err.c`

- **Purpose**: Generated compatibility stub for KDF error-string loading.
- **Important symbols/configuration**:
  - `ERR_load_KDF_strings(void)`: returns `1` unconditionally.
  - Guarded by `#ifndef OPENSSL_NO_DEPRECATED_3_0`, so compiled only when deprecated 3.0 APIs are allowed.
  - Includes `<openssl/err.h>` and `<openssl/kdferr.h>`.
- **Dependencies**: Depends on OpenSSL error headers and compile-time deprecation macros.
- **Integration role**: Preserves legacy API surface without loading per-module string tables here; likely part of post-3.0 error handling simplification.
- **Risks**:
  - Callers may assume real initialization side effects, but this implementation is effectively a no-op success path.
  - Behavior differs across builds with `OPENSSL_NO_DEPRECATED_3_0` defined (symbol absent).
- **Study notes**:
  - Header comment indicates generated file (`util/mkerr.pl`), so manual edits are expected to be overwritten.
  - Investigate upstream error-system changes if tracing why legacy `ERR_load_*_strings` calls no longer populate strings explicitly.

