# Research: sources/desktop/qtbase/src/3rdparty/wasm/qt_attribution.json

Source group: `group-014048-37a94035a532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wasm/DEJAVU-LICENSE`
- **Purpose:** Canonical license text for bundled DejaVu-related fonts in this WASM third-party folder.
- **Important symbols/configuration:** Declares multiple legal origins: Bitstream Vera, Arev (Tavmjong Bah), TeX Gyre DJV Math additions, and AMSFonts-derived material; includes rename requirements for modified fonts; prohibits selling font files standalone; includes warranty disclaimer.
- **Dependencies:** Legally governs `DejaVuSans.ttf` / `DejaVuSansMono.ttf` and is referenced by attribution metadata.
- **Integration role:** Primary legal artifact used by Qt third-party attribution and SPDX/REUSE metadata to justify redistribution in WebAssembly builds.
- **Risks:** License obligations are conditional (notably rename-on-modification and notice retention). Any font edits or repackaging without mirrored legal updates can create compliance issues.
- **Study notes:** Keep this file synchronized with `REUSE.toml` and `qt_attribution.json`; verify that all copyright lines and composite-origin notes remain represented.

### FILE: `sources/desktop/qtbase/src/3rdparty/wasm/DejaVuSansMono.ttf`
- **Purpose:** Binary TrueType font asset (DejaVu Sans Mono) shipped for text rendering on the WASM platform.
- **Important symbols/configuration:** TTF table structure is present (`cmap`, `GSUB`, `GPOS`, `glyf`, `name`, `OS/2`, etc.), with internal naming indicating **DejaVu Sans Mono / Book** and embedded licensing/copyright strings.
- **Dependencies:** Consumed by Qt font/text stack at runtime; legal provenance depends on `DEJAVU-LICENSE`, `REUSE.toml`, and `qt_attribution.json`.
- **Integration role:** One of the concrete third-party payload files listed in attribution and SPDX annotations.
- **Risks:** Binary assets are opaque in review; provenance/version drift is easy to miss. Internal name-table version text appears as `2.12` while attribution states `2.37`, which should be validated as intentional packaging/versioning context.
- **Study notes:** Track checksums/source origin in release processes; avoid manual binary edits; if replaced, update attribution + SPDX metadata in lockstep.

### FILE: `sources/desktop/qtbase/src/3rdparty/wasm/REUSE.toml`
- **Purpose:** REUSE-compliance mapping for SPDX metadata on bundled font files.
- **Important symbols/configuration:** `version = 1`; annotation scoped to `DejaVuSans.ttf` and `DejaVuSansMono.ttf`; `precedence = "closest"`; `SPDX-License-Identifier = "Bitstream-Vera"` plus three copyright entries.
- **Dependencies:** Used by REUSE/SPDX tooling and CI/license scans.
- **Integration role:** Machine-readable compliance layer bridging binary font files to SPDX licensing.
- **Risks:** Metadata is condensed relative to the long-form license file; if file names/paths change, annotation scope can silently break.
- **Study notes:** Run REUSE lint in CI; ensure copyright strings and license identifier remain aligned with the actual bundled font set.

### FILE: `sources/desktop/qtbase/src/3rdparty/wasm/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest entry for DejaVu fonts used by the WASM platform.
- **Important symbols/configuration:** Contains `Id`, `Name`, `QDocModule`, `QtUsage`, `Files`, `Homepage`, `Version`, `PURL`, `LicenseId`, `LicenseFile`, and copyright list.
- **Dependencies:** Consumed by Qt documentation/attribution generation and legal notice pipelines.
- **Integration role:** Human/tool-facing declaration tying files to license and usage context.
- **Risks:** `Id`/`PURL` use `dejayvu` spelling (not `dejavu`), which may reduce discoverability or break strict matching in external tooling. Version (`2.37`) should be reconciled with embedded TTF metadata if required by policy.
- **Study notes:** Validate naming consistency and PURL correctness against project conventions; keep `Files`, `LicenseFile`, and `REUSE.toml` synchronized.

