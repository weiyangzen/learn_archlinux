# Research: sources/desktop/qtbase/src/3rdparty/blake2/0001-mark-the-API-static-so-it-cant-be-exported-from-QtCore.patch

Source group: `group-013886-9d0094ff3219`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/blake2/0001-mark-the-API-static-so-it-cant-be-exported-from-QtCore.patch`

**Purpose**
- Qt-local patch to BLAKE2 headers that changes selected function declarations in `blake2.h` from external linkage to `static`.
- Commit message states motivation: avoid export of these symbols from `QtCore`, especially relevant for static builds where visibility attributes are ineffective.

**Important symbols/configuration**
- Affected APIs:
  - Streaming: `blake2s_*`, `blake2b_*` init/update/final variants.
  - Simple APIs: `blake2s`, `blake2b`, alias `blake2`.
- Unchanged (still non-static in snippet): `blake2sp`, `blake2bp`, `blake2xs`, `blake2xb` families.
- Patch metadata: author Thiago Macieira, date `2024-12-19`, git-format patch against vendored 3rdparty source.

**Dependencies**
- Depends on C linkage block (`extern "C"`) and downstream compilation model of Qt’s vendored BLAKE2 sources.
- Assumes definitions are compatible with internal linkage declarations from headers included in C translation units.

**Integration role**
- Protects QtCore symbol surface from accidental third-party crypto symbol exposure/collision.
- Acts as a vendor delta that must be re-applied or re-evaluated when bumping upstream BLAKE2 snapshot.

**Risks**
- `static` in a header alters linkage semantics; if declarations are consumed inconsistently vs definitions, it can cause compile/link warnings or behavior differences.
- Partial change scope (only some APIs) may leave mixed linkage expectations.
- Upstream sync risk: future upstream header changes may conflict with this patch.

**Study notes**
- Verify actual function definitions in `src/blake2{b,s}-ref.c` against these declarations.
- Check whether the unaffected `*p/*x` variants are intentionally still external.
- Confirm final exported symbol set in QtCore static and shared builds.

---

## `sources/desktop/qtbase/src/3rdparty/blake2/COPYING`

**Purpose**
- License bundle for vendored BLAKE2 reference implementation, containing full texts of:
  - `CC0 1.0 Universal`
  - `Apache License 2.0`

**Important symbols/configuration**
- Encodes dual-licensing option (`CC0-1.0 OR Apache-2.0`), later mirrored by SPDX metadata.
- Includes standard warranty/liability disclaimers and Apache patent grant/termination clauses.

**Dependencies**
- Compliance metadata files (`REUSE.toml`, `qt_attribution.json`) point to this file as canonical license text source.

**Integration role**
- Legal basis allowing Qt to redistribute and modify vendored BLAKE2 code.
- Supports downstream packaging, audit, and attribution workflows.

**Risks**
- Compliance risk if downstream distributions omit this file or mismatch SPDX expressions elsewhere.
- Dual-license interpretation should remain consistent across all attribution artifacts.

**Study notes**
- Treat as authoritative for legal text; avoid editing unless upstream/legal policy requires.
- Cross-check that all listed BLAKE2 files are covered by matching SPDX identifiers.

---

## `sources/desktop/qtbase/src/3rdparty/blake2/REUSE.toml`

**Purpose**
- REUSE compliance metadata declaring SPDX copyright/license for specific BLAKE2 files and the Qt patch.

**Important symbols/configuration**
- `version = 1`.
- Single `[[annotations]]` block with:
  - `path` list: `src/blake2b-ref.c`, `src/blake2s-ref.c`, `src/blake2.h`, `src/blake2-impl.h`, and the patch file.
  - `precedence = "override"` and comment: copyright line is mixed with other text.
  - `SPDX-FileCopyrightText`: Samuel Neves copyright.
  - `SPDX-License-Identifier`: `CC0-1.0 OR Apache-2.0`.

**Dependencies**
- Depends on REUSE/SPDX tooling expectations.
- Should align with `COPYING` and `qt_attribution.json`.

**Integration role**
- Machine-readable compliance layer for Qt’s vendored third-party code and local patch.
- Prevents scanner ambiguity when source headers are not clean SPDX-formatted.

**Risks**
- Path drift risk: file moves/renames can silently invalidate coverage.
- If additional BLAKE2 files are added without annotation updates, compliance becomes incomplete.

**Study notes**
- Run REUSE checks during vendor updates.
- Keep annotation path list synchronized with actual vendored file set and Qt patches.

---

## `sources/desktop/qtbase/src/3rdparty/blake2/qt_attribution.json`

**Purpose**
- Qt third-party attribution manifest entry for BLAKE2 in `qtcore`.

**Important symbols/configuration**
- Key fields:
  - `"Id": "blake2"`, `"Name": "BLAKE2 (reference implementation)"`.
  - `"QDocModule": "qtcore"`, `"QtUsage": "Used in Qt Core (QCryptographicHash)."`.
  - `"Files"` list limited to core BLAKE2 source/header files.
  - Upstream pin: `"Version": "ed1974ea..."` and matching GitHub `"DownloadLocation"`.
  - Security/package metadata: `PURL`, `CPE`.
  - License metadata: `"LicenseId": "CC0-1.0 OR Apache-2.0"`, `"LicenseFile": "COPYING"`.

**Dependencies**
- Consumes canonical license text from `COPYING`.
- Should remain consistent with REUSE SPDX annotations and actual imported commit.

**Integration role**
- Drives Qt documentation/compliance reporting for bundled third-party code.
- Provides traceability to upstream snapshot used by Qt.

**Risks**
- Metadata drift risk if upstream commit changes but `Version`/`DownloadLocation`/`Files` are not updated together.
- `Files` does not include the local patch; patch tracking relies on other processes/files (e.g., REUSE annotation, patch directory).

**Study notes**
- On vendor refresh, update `Version`, `DownloadLocation`, and verify `PURL` formatting.
- Confirm `QtUsage` remains accurate if hashing backend integration changes in `QCryptographicHash`.

