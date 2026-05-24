# Research: sources/gaming/vkd3d-proton/libs/vkd3d-shader/3rdparty/md5/README.md

Source group: `group-018336-5584b61ec1b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/libs/vkd3d-shader/3rdparty/md5/README.md`

- **Purpose**: Provenance and license notice for a bundled MD5 implementation (Solar Designer/Openwall), fetched on **2021-07-07**.
- **Important symbols/configuration**: No code symbols; documents design goals: OpenSSL-compatible API, portability-first, no compile-time endianness config, uses 32-bit-or-wider unsigned type.
- **Dependencies**: Conceptual dependency on RFC 1321 behavior and OpenSSL-style function signatures.
- **Integration role**: Justifies inclusion of a small public-domain MD5 source in `3rdparty`, likely as a compatibility fallback when platform OpenSSL MD5 is unavailable.
- **Risks**:
  - MD5 is cryptographically broken for collision resistance; unsafe for security-sensitive integrity/authentication.
  - “No warranty” licensing language; consumers assume all risk.
- **Study notes**: Useful to understand why this copy exists (portability + API compatibility over maximal speed) and why code structure in `md5.c` favors compactness.

## `sources/gaming/vkd3d-proton/libs/vkd3d-shader/3rdparty/md5/md5.c`

- **Purpose**: Full MD5 hash implementation with OpenSSL-compatible functions: `MD5_Init`, `MD5_Update`, `MD5_Final`.
- **Important symbols/configuration**:
  - Compile guard: `#ifndef HAVE_OPENSSL` (build-time switch to skip this implementation if OpenSSL is present).
  - Core macros: `F/G/H/H2/I`, `STEP`, `SET/GET`, `OUT`.
  - Internal worker: `static const void *body(...)` processes 64-byte blocks and performs four MD5 rounds.
  - State handling: `ctx->{a,b,c,d,lo,hi,buffer,block}`; length tracked via `lo/hi`.
- **Dependencies**:
  - Standard C: `<string.h>` (`memcpy`, `memset`).
  - Local API/type contract: `"md5.h"`.
  - Architecture-specific optimization paths for `__i386__`, `__x86_64__`, `__vax__`.
- **Integration role**:
  - Provides deterministic digest functionality inside `vkd3d-shader` third-party code when external crypto backend is not used.
  - API shape mirrors OpenSSL, reducing call-site differences between internal/external MD5 providers.
- **Risks**:
  - **Security**: MD5 algorithm weaknesses (collisions).
  - **C aliasing/UB concern**: comment explicitly notes potential strict-aliasing violation in `SET` fast path; mitigated by keeping code in separate translation unit.
  - **Portability assumptions**: `MD5_u32plus` must be at least 32 bits; behavior relies on that contract.
  - **Side-channel hardening**: not designed as modern hardened crypto primitive.
- **Study notes**:
  - Padding and length encoding in `MD5_Final` follows classic MD5 framing.
  - `MD5_Update` supports streaming input with partial-block buffering and bit-count carry logic (`lo/hi`).

## `sources/gaming/vkd3d-proton/libs/vkd3d-shader/3rdparty/md5/md5.h`

- **Purpose**: Public interface and context struct for the bundled MD5 implementation.
- **Important symbols/configuration**:
  - Type alias: `typedef unsigned int MD5_u32plus;` (must be 32-bit or wider).
  - Context: `MD5_CTX` with counters, digest state words, input buffer, and 16-word block scratch.
  - API: `MD5_Init`, `MD5_Update`, `MD5_Final`.
  - Include guard: `_MD5_H`.
- **Dependencies**: Pure C declarations; consumed by `md5.c` and any call sites needing MD5 hashing.
- **Integration role**: Defines a small, OpenSSL-like ABI surface to keep internal MD5 usage simple and swappable.
- **Risks**:
  - Publicly exposes mutable context layout; ABI-sensitive if altered.
  - Inherits MD5 algorithm-level security limitations.
- **Study notes**: Header intentionally minimal; most behavioral nuances (endianness handling, aliasing caveat) are documented in `md5.c`.

