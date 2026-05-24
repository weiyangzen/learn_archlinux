# Research: sources/desktop/qtbase/src/3rdparty/rfc6234/qt_attribution.json

Source group: `group-014037-ffa3eca8e6bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/LICENSE`
- **Purpose:** Third-party license grant/disclaimer for RFC 6234 code bundled in Qt.
- **Important symbols/configuration:** BSD-3-Clause style terms (source/binary redistribution, no endorsement, warranty/liability disclaimer).
- **Dependencies:** None (legal metadata only).
- **Integration role:** Governs redistribution/compliance for this vendored crypto implementation in Qt.
- **Risks:** Compliance risk if notices/disclaimer are omitted in downstream binary/source distributions.
- **Study notes:** Matches IETF Trust copyright statement used across this directory.

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/REUSE.toml`
- **Purpose:** REUSE/SPDX annotation for license scanning automation.
- **Important symbols/configuration:**  
  - `version = 1`  
  - `path = ["**"]` with `precedence = "closest"`  
  - `SPDX-License-Identifier = "BSD-3-Clause"`
- **Dependencies:** REUSE tooling / SPDX-aware compliance checks.
- **Integration role:** Ensures all files under this subtree inherit SPDX metadata unless overridden.
- **Risks:** Broad glob can hide per-file licensing exceptions if they appear later and are not explicitly annotated.
- **Study notes:** Licensing metadata is consistent with `LICENSE` and `qt_attribution.json`.

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/qt_attribution.json`
- **Purpose:** Qt attribution manifest entry for this third-party component.
- **Important symbols/configuration:**  
  - `Id: "rfc6234"`, `QDocModule: "qtcore"`  
  - `QtUsage`: used by `QCryptographicHash` and `QMessageAuthenticationCode`  
  - `LicenseId: "BSD-3-Clause"`, `LicenseFile: "LICENSE"`
- **Dependencies:** Qt’s attribution/documentation and release-compliance pipelines.
- **Integration role:** Bridges code subtree to Qt module docs and legal reporting.
- **Risks:** `Description` says “SHA-521” (likely typo for SHA-512), which can cause documentation inaccuracy.
- **Study notes:** Comment indicates code was extracted from RFC text rather than a normal upstream package artifact.

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/sha-private.h`
- **Purpose:** Internal boolean-function macros shared by SHA implementations.
- **Important symbols/configuration:**  
  - `SHA_Ch`, `SHA_Maj`, `SHA_Parity`  
  - `USE_MODIFIED_MACROS` toggles algebraically equivalent, potentially faster forms.
- **Dependencies:** Included by algorithm source files (`sha224-256.c`, non-`USE_32BIT_ONLY` path in `sha384-512.c`).
- **Integration role:** Centralizes low-level primitive definitions to keep compression code aligned with FIPS formulas.
- **Risks:** Macro-based expressions can be sensitive to argument side effects (safe here because callers pass variables).
- **Study notes:** This file is purely internal helpers; public API lives in `sha.h`.

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/sha.h`
- **Purpose:** Public header for SHA-1/224/256/384/512, unified SHA API, HMAC, and HKDF.
- **Important symbols/configuration:**  
  - Error codes: `shaSuccess`, `shaNull`, `shaInputTooLong`, `shaStateError`, `shaBadParam`  
  - Context structs: `SHA1Context`, `SHA256Context`, `SHA512Context`, `USHAContext`, `HMACContext`, `HKDFContext`  
  - Compile-time switches: `USE_32BIT_ONLY`, `USE_MODIFIED_MACROS`  
  - Size constants and `SHAversion` enum.
- **Dependencies:** `<stdint.h>` plus C integer-width assumptions; implementation files must provide declared functions.
- **Integration role:** Stable C ABI surface used by higher-level Qt crypto wrappers.
- **Risks:**  
  - API uses `int`/`unsigned int` lengths (legacy style, potential mismatch with very large buffers).  
  - Conditional layout (`USE_32BIT_ONLY`) changes internals; ABI expectations must match compile flags.
- **Study notes:** Header declares more than shown implementations (e.g., SHA-1/HMAC/HKDF helpers likely in other files).

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/sha224-256.c`
- **Purpose:** Implements SHA-224/SHA-256 reset/input/finalbits/result and shared compression/padding helpers.
- **Important symbols/configuration:**  
  - Core macros: `SHA256_SIGMA*`, `SHA256_sigma*`, rotates/shifts.  
  - IV arrays: `SHA224_H0`, `SHA256_H0`.  
  - Internal helpers: `SHA224_256Reset`, `...ProcessMessageBlock`, `...Finalize`, `...PadMessage`, `...ResultN`.
- **Dependencies:** `sha.h` for types/API and `sha-private.h` for `SHA_Ch`/`SHA_Maj`.
- **Integration role:** Backend digest engine for SHA-224/256 paths used by unified API and higher-level Qt hashing/MAC code.
- **Risks:**  
  - Comments indicate Nokia thread-safety edits around static temporaries; macro naming (`...AddLengthM` vs calls to `...AddLength`) should be verified in full integration context.  
  - Not constant-time by design (hash primitive), so only appropriate where standard SHA behavior is acceptable.
- **Study notes:** Defensive state machine is present (`Computed`, `Corrupted`, null checks, length overflow handling).

### FILE: `sources/desktop/qtbase/src/3rdparty/rfc6234/sha384-512.c`
- **Purpose:** Implements SHA-384/SHA-512 with dual code paths for native 64-bit and `USE_32BIT_ONLY`.
- **Important symbols/configuration:**  
  - Two major branches:  
    - `USE_32BIT_ONLY`: emulated 64-bit ops via 32-bit word-pairs and many helper macros.  
    - default: native `uint64_t` operations with `sha-private.h` macros.  
  - IV arrays: `SHA384_H0`, `SHA512_H0`.  
  - Internal helpers mirror 224/256 file (`Reset`, `ProcessMessageBlock`, `Finalize`, `PadMessage`, `ResultN`).
- **Dependencies:** `sha.h`; `sha-private.h` in native 64-bit branch.
- **Integration role:** Provides large-digest SHA primitives and shared machinery for APIs requiring SHA-384/512.
- **Risks:**  
  - `USE_32BIT_ONLY` branch uses multiple file-scope static temporaries in macros; this is reentrancy/thread-safety sensitive.  
  - Macro-heavy emulation path is harder to audit/maintain and more regression-prone than native 64-bit path.
- **Study notes:** Length tracking differs by branch (4x32-bit vs high/low 64-bit), so tests should cover both build modes.

