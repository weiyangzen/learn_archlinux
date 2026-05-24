# Research: sources/desktop/qtbase/src/3rdparty/android/qt_attribution.json

Source group: `group-013885-31b9697a2ec1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/android/LICENSE`
- **Purpose**: Carries the Apache License 2.0 text for the bundled Android-derived code in this directory.
- **Important symbols/configuration**: None (legal text only).
- **Dependencies**: Referenced by attribution/compliance metadata (`REUSE.toml`, `qt_attribution.json`).
- **Integration role**: Provides the authoritative license file required for third-party redistribution in Qt’s Android-related 3rdparty subtree.
- **Risks**: If missing/mismatched with metadata, compliance tooling and downstream license audits can fail.
- **Study notes**: Standard Apache-2.0 grant and warranty disclaimer; no code behavior impact.

### FILE: `sources/desktop/qtbase/src/3rdparty/android/REUSE.toml`
- **Purpose**: REUSE compliance mapping for files in this folder.
- **Important symbols/configuration**:
  - `version = 1`
  - Annotation for paths `["LICENSE", "extract.h"]`
  - `precedence = "closest"`
  - `SPDX-FileCopyrightText = "Copyright (C) 2005 The Android Open Source Project"`
  - `SPDX-License-Identifier = "Apache-2.0"`
- **Dependencies**: Consumed by SPDX/REUSE tooling; semantically tied to `LICENSE` and `extract.h`.
- **Integration role**: Ensures machine-readable licensing metadata for package/legal checks.
- **Risks**: Path drift or wrong SPDX IDs would create false compliance state.
- **Study notes**: This file is the local-source-of-truth for SPDX tagging in this directory.

### FILE: `sources/desktop/qtbase/src/3rdparty/android/extract.h`
- **Purpose**: Declares Android 9-patch data structures used to interpret serialized PNG 9-patch chunk metadata.
- **Important symbols/configuration**:
  - `struct Res_png_9patch`: pointer-based layout (`xDivs`, `yDivs`, `colors`), padding fields, color sentinel enum (`NO_COLOR`, `TRANSPARENT_COLOR`), `deserialize(const void*)`.
  - `struct Res_png_9patch20`: offset-based layout (`xDivsOffset`, `yDivsOffset`, `colorsOffset`), inline accessors `getXDivs()/getYDivs()/getColors()`, `deserialize(void*)`, marked `__attribute__((packed))`.
  - Ownership note: allocation/free for arrays is caller-managed.
- **Dependencies**:
  - Headers: `<cstdint>`, `<cstring>`.
  - Binary format coupling to Android 9-patch serialization conventions.
- **Integration role**: Likely adapter layer in Qt Android platform code for reading native-style drawable stretch/padding metadata.
- **Risks**:
  - Raw pointer/offset arithmetic is memory-safety sensitive.
  - Packed struct + reinterpret casts can cause alignment/portability pitfalls.
  - Deserialization contract is declared but not visible here; validation guarantees are unknown in this file alone.
  - Caller-owned allocations increase leak/double-free risk if lifecycle is mishandled.
- **Study notes**:
  - The large comment block is effectively the format spec; keep it when refactoring.
  - Distinguish legacy pointer form vs. v20 offset form when tracing call sites.

### FILE: `sources/desktop/qtbase/src/3rdparty/android/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest entry for this Android-derived component.
- **Important symbols/configuration**:
  - `Id`: `android-native-style`
  - `Name`: `Native Style for Android`
  - `QDocModule`: `qtgui`
  - `QtUsage`: `Used in Android platform plugin.`
  - License linkage: `LicenseId = "Apache-2.0"`, `LicenseFile = "LICENSE"`
- **Dependencies**: Consistency with local `LICENSE` and SPDX metadata in `REUSE.toml`.
- **Integration role**: Feeds Qt attribution/documentation/compliance pipelines for shipped third-party code.
- **Risks**: Metadata drift (wrong module/usage/license references) can misreport obligations in generated notices.
- **Study notes**: Contains legal/provenance context, not runtime logic.

