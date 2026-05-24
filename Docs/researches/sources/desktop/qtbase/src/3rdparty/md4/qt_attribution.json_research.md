# Research: sources/desktop/qtbase/src/3rdparty/md4/qt_attribution.json

Source group: `group-014014-e9f2758c8e09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/md4/REUSE.toml`
- **Purpose**: REUSE metadata for the bundled `md4` third-party subtree.
- **Important configuration**:
  - `version = 1` (REUSE spec version).
  - One `[[annotations]]` block applies to `path = ["**"]` with `precedence = "closest"`.
  - Declares copyright and `SPDX-License-Identifier = "CC0-1.0"` for all files unless overridden.
- **Dependencies**: Consumed by license/compliance tooling, not runtime code.
- **Integration role**: Ensures Qt’s vendored MD4 files are machine-readable for license audits and packaging.
- **Risks**:
  - “Public domain” is normalized to CC0; downstream legal policy may treat those as non-identical in some jurisdictions.
- **Study notes**:
  - This file is the licensing anchor for the entire `3rdparty/md4` folder.

### `sources/desktop/qtbase/src/3rdparty/md4/md4.cpp`
- **Purpose**: Core MD4 implementation (RFC 1320 style) with init/update/final flow.
- **Important symbols/configuration**:
  - Round macros: `F`, `G`, `H`, and `STEP`.
  - Endianness/load macros: `SET(n)`/`GET(n)`; optimized direct unaligned loads on `__i386__`/`__x86_64__`, portable byte-assembly path otherwise.
  - State machine functions: `md4_init`, `md4_update`, `md4_final`, and block compressor `body`.
  - Uses `md4_context` fields `a,b,c,d`, `lo,hi`, `buffer`, `block`.
  - `/* @UNSAFE */` annotations around buffer/length-manipulation functions.
- **Dependencies**:
  - Local header `md4.h` (types and API).
  - Qt base types/macros via header (`quint32`, namespace macros).
  - C library memory ops (`memcpy`, `memset`).
- **Integration role**:
  - Provides the concrete digest engine used by Qt Core hashing path (per attribution, via `QCryptographicHash` for MD4 mode).
- **Risks**:
  - **Cryptographic weakness**: MD4 is broken for collision resistance; unsafe for security decisions/signatures.
  - Potential portability/compiler concerns from cast-based word loads (`const quint32*`) on strict-aliasing/unaligned-sensitive environments (mitigated by x86-only guard, but still a maintenance hotspot).
  - Legacy code style (macros, manual bit/length accounting) is error-prone if modified.
- **Study notes**:
  - Follows classic Merkle–Damgård pattern: initialize IV, process 64-byte blocks, append `0x80` + zero padding + 64-bit bit length, output little-endian digest, then zeroize context.

### `sources/desktop/qtbase/src/3rdparty/md4/md4.h`
- **Purpose**: Internal interface and context definition for the MD4 implementation.
- **Important symbols/configuration**:
  - `MD4_RESULTLEN` = 16 bytes.
  - `struct md4_context` with counters (`lo`,`hi`), chaining state (`a..d`), 64-byte buffer, and 16-word block scratch.
  - Function declarations: `md4_init`, `md4_update`, `md4_final` declared `static`.
- **Dependencies**:
  - `#include <qglobal.h>` for Qt integer types/macros.
- **Integration role**:
  - Shared contract between MD4 implementation unit(s) inside Qt namespace.
- **Risks**:
  - `static` declarations in a header give internal linkage per translation unit; this is fine if only used in one TU, but can surprise maintainers expecting external symbols.
- **Study notes**:
  - API mirrors classic OpenSSL-style incremental hash lifecycle (init/update/final).

### `sources/desktop/qtbase/src/3rdparty/md4/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest entry for MD4.
- **Important symbols/configuration**:
  - `Id: "md4"`, `QDocModule: "qtcore"`, `QtUsage: "Used in Qt Core (QCryptographicHash)."`
  - Licensing fields align to `LicenseId: "CC0-1.0"` plus public-domain copyright statement.
  - `Comment` marks component as effectively frozen (“final version; no upstream known”).
- **Dependencies**: Consumed by Qt documentation/release/compliance tooling.
- **Integration role**:
  - Connects source bundle to product-level disclosure and module usage metadata.
- **Risks**:
  - “No upstream known” implies limited patch provenance and potentially slower response for future maintenance/security review.
- **Study notes**:
  - Confirms this is a vendored legacy algorithm retained for compatibility in Qt Core rather than modern cryptographic recommendations.

