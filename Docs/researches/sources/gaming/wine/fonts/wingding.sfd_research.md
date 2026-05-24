# Research: sources/gaming/wine/fonts/wingding.sfd

Source group: `group-019912-ea37df40d671`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/fonts/tahomabd.ttf`
- **Purpose:** Binary TrueType bold face distributed as `Wine Tahoma Bold`/`WineTahomaBold`, used as a replacement font in Wine.
- **Important symbols/config:** Standard font tables present (`cmap`, `glyf`, `head`, `hhea`, `hmtx`, `OS/2`, `name`, `post`, plus shaping/layout tables like `GSUB`/`GPOS`); name/license strings indicate version `0.001`, Wine branding, and provenance from Bitstream Vera Sans with LGPL text.
- **Dependencies:** Consumed by Wine text rendering via system font engines (e.g., FreeType/GDI path). No editable `.sfd` source is shown in this work item.
- **Integration role:** Provides a Tahoma-compatible bold asset so Windows apps in Wine can render expected UI/text without proprietary Microsoft Tahoma files.
- **Risks:** Binary-only maintenance (hard to diff/review), possible source/artifact drift, licensing/provenance compliance risk, and silent metric/coverage regressions.
- **Study notes:** Use `ttx -l/ttx` or `otfinfo` to inspect metrics/cmap coverage and compare against expected Windows Tahoma Bold behavior.

## FILE: `sources/gaming/wine/fonts/webdings.sfd`
- **Purpose:** FontForge source for `WineWebdings`.
- **Important symbols/config:** `Encoding: Symbol`, `UnicodeInterp: none`, `OS2Vendor: 'Wine'`, `UComments: "#pragma makedep install"`, ascent/descent `2048/0`; defines a very small glyph set (8 symbols + `.notdef`), mostly UI/navigation icons (`UIminimize`, `UImaximize`, `UItile`, arrows, back/forward).
- **Dependencies:** FontForge-based build pipeline to generate `.ttf`; Wine packaging/install rules via makedep pragma.
- **Integration role:** Source-of-truth editable file for Webdings replacement shipped by Wine.
- **Risks:** Very limited glyph inventory; symbol-encoding compatibility issues if applications expect broader Webdings mapping.
- **Study notes:** Validate codepoint mapping against real Webdings usage in Wine app tests; track reproducibility when regenerating `.ttf`.

## FILE: `sources/gaming/wine/fonts/webdings.ttf`
- **Purpose:** Compiled TrueType artifact for `WineWebdings`.
- **Important symbols/config:** Minimal table set and glyph set consistent with the `.sfd`; name table shows `Copyright (C) 2020 Dmitry Timoshkov`, `Version 001.000`, Wine/LGPL metadata.
- **Dependencies:** Runtime font consumed directly by Wine; generated from `webdings.sfd`.
- **Integration role:** Installable/bundled binary font used at runtime.
- **Risks:** Artifact drift from source `.sfd`, accidental binary corruption, and missing symbols for apps expecting full Webdings.
- **Study notes:** Compare glyph order/encodings with `webdings.sfd` after rebuilds to ensure deterministic output.

## FILE: `sources/gaming/wine/fonts/wingding.sfd`
- **Purpose:** FontForge source for `WineWingdings`.
- **Important symbols/config:** `Encoding: Symbol`, ascent/descent `1638/410`, `UComments: "#pragma makedep install"`, `OS2Vendor: 'Wine'`; defines 50 glyphs including geometric symbols, arrows/barbs, boxes/check marks, and clock-face icons (`oneoclock`…`twelveoclock`).
- **Dependencies:** FontForge compile/export flow; Wine build/install integration.
- **Integration role:** Editable master for the Wingdings replacement used by Wine.
- **Risks:** Symbol encoding correctness is critical; many glyphs use `Refer` transforms (mirrors/rotations), so base-glyph edits can cascade unexpectedly.
- **Study notes:** Maintain a mapping sheet from Wingdings byte values to glyph names and run screenshot-based regressions for common symbol strings.

## FILE: `sources/gaming/wine/fonts/wingding.ttf`
- **Purpose:** Compiled TrueType artifact for `WineWingdings`.
- **Important symbols/config:** Includes expected TrueType tables (`cmap`, `glyf`, `OS/2`, etc.); name/license metadata indicates Wine/LGPL branding and `Version 001.000`; embedded glyph names align with the Wingdings source set.
- **Dependencies:** Loaded directly by Wine runtime text stack; generated from `wingding.sfd`.
- **Integration role:** Production binary font delivered to users.
- **Risks:** Source/binary divergence, non-deterministic rebuild output, and symbol mapping regressions that break UI/doc rendering.
- **Study notes:** For audits, diff decompiled TTX output against prior known-good builds and verify key glyph metrics/encodings for compatibility.

