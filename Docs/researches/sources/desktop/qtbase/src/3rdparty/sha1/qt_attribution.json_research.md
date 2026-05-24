# Research: sources/desktop/qtbase/src/3rdparty/sha1/qt_attribution.json

Source group: `group-014039-37ceb1c58436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/sha1/REUSE.toml`

- **Purpose**: REUSE SPDX metadata for the bundled SHA-1 third-party subtree.
- **Important config/symbols**:
  - `version = 1`
  - One `[[annotations]]` block with `path = ["**"]` and `precedence = "closest"`: applies licensing/copyright defaults to all files in this subtree unless a closer annotation overrides.
  - `SPDX-License-Identifier = "LicenseRef-SHA1-Public-Domain"`.
- **Dependencies**: REUSE/SPDX tooling and Qt’s license compliance pipeline.
- **Integration role**: Machine-readable legal metadata consumed during attribution/compliance generation.
- **Risks**:
  - Custom license id (`LicenseRef-*`) requires matching internal definition/process; tooling mismatch can break compliance checks.
  - Broad wildcard can hide per-file exceptions if not carefully maintained.
- **Study notes**: Treat as compliance control-plane data, not build/runtime code.

## `sources/desktop/qtbase/src/3rdparty/sha1/qt_attribution.json`

- **Purpose**: Qt third-party attribution record for the SHA-1 component.
- **Important fields**:
  - `Id: "sha1"`, `Name`, `Description`, `Homepage`, `PURL`.
  - `QDocModule: "qtcore"` and `QtUsage: "Used in Qt Core (QCryptographicHash)."` define where/how it is surfaced.
  - License fields align with REUSE: `License: "Public Domain"`, `LicenseId: "LicenseRef-SHA1-Public-Domain"`.
- **Dependencies**: Qt attribution/documentation tooling that aggregates third-party notices.
- **Integration role**: Connects this bundled code to Qt Core docs, legal notices, and package metadata.
- **Risks**:
  - Homepage uses plain `http` and may become stale/unreachable.
  - Attribution drift risk if code usage/license changes but this JSON is not updated.
- **Study notes**: Cross-check `LicenseId`/copyright strings against `REUSE.toml` for consistency.

## `sources/desktop/qtbase/src/3rdparty/sha1/sha1.cpp`

- **Purpose**: Low-level SHA-1 implementation (public-domain origin, Qt-adapted) with block processing, update, finalize, and digest serialization helpers.
- **Important symbols/configuration**:
  - `Sha1State`: hash words `h0..h4`, `messageSize`, 64-byte buffer.
  - `Sha1Chunk` union (`bytes[64]`/`words[16]`) for schedule expansion.
  - Round helpers: `sha1Round0..sha1Round4`, `sha1Word`, `rol32`.
  - Lifecycle helpers: `sha1InitState`, `sha1Update`, `sha1FinalizeState`, `sha1ToHash`.
  - `SHA1_WIPE_VARIABLES` enabled: wipes temporaries and buffer/state remnants.
- **Dependencies**:
  - Qt endian helpers: `qFromBigEndian`, `qToBigEndian` (`QtCore/qendian.h`).
  - Optional MSVC rotate intrinsic `_rotl`.
  - C memory ops (`memcpy`, `memset`).
- **Integration role**:
  - Internal cryptographic primitive used by Qt Core hashing path (per attribution note referencing `QCryptographicHash`).
  - Namespaced with `QT_BEGIN_NAMESPACE`; functions are `static inline` (internal linkage style).
- **Risks**:
  - **Algorithmic/security**: SHA-1 is collision-broken; safe for legacy compatibility, not for new security-sensitive designs.
  - `sha1Update` accepts signed `qint64 len`; negative lengths are not guarded in this code path (caller contract must enforce valid non-negative input).
  - Heavy manual unrolling/bitwise logic is fast but harder to audit/modify safely.
- **Study notes**:
  - Padding/finalization follows standard SHA-1 (`0x80`, zero pad, 64-bit bit-length big-endian).
  - Test vectors are documented in comments (FIPS PUB 180-1) and useful for regression verification.

