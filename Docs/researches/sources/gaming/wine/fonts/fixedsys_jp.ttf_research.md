# Research: sources/gaming/wine/fonts/fixedsys_jp.ttf

Source group: `group-019907-d9920d79f1b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/fonts/Makefile.in`
- Purpose: Declares the font source manifest for this directory.
- Important symbols/configuration: `SOURCES` lists `.sfd` masters (`courier`, `fixedsys`, `marlett`, `symbol`, `tahoma`, etc.), including JP variants.
- Dependencies: Relies on the parent Wine build rules to consume `SOURCES`; no local build logic here.
- Integration role: Controls which font masters are included in repository builds/packaging for Wine font assets.
- Risks: Missing/extra entries silently change shipped font set; ordering can affect deterministic outputs in some build systems.
- Study notes: Treat this as the authoritative inclusion list when auditing font coverage.

### `sources/gaming/wine/fonts/courier.sfd`
- Purpose: FontForge source for Wine’s bitmap Courier-compatible font.
- Important symbols/configuration: `OnlyBitmaps: 1`, `BitmapFont: 13`, fixed advance `Width: 1260`, `Encoding: UnicodeBmp`, `OS2Vendor: 'Wine'`, and `#pragma makedep font ...` lines for multiple `.fon` outputs/codepages (`1250`–`1257`).
- Dependencies: Built by FontForge; ties into `.fon` generation directives embedded in `UComments`.
- Integration role: Provides monospaced Courier fallback with broad Latin/Cyrillic/Greek coverage and GSUB ligatures (`liga`, `frac`).
- Risks: Source is large/manual; accidental glyph metric changes break text layout compatibility; codepage mappings are easy to regress.
- Study notes: Focus on `UComments` makedep directives, GSUB ligature records, and bitmap strike section when validating compatibility.

### `sources/gaming/wine/fonts/courier.ttf`
- Purpose: Generated TrueType binary artifact of Courier for runtime consumption.
- Important symbols/configuration: Contains bitmap tables (`EBDT/EBLC/EBSC`), shaping tables (`GDEF/GPOS/GSUB`), and `name` metadata matching `courier.sfd` (FontForge 1.0, version `001.000`, Wine vendor strings).
- Dependencies: Produced from `.sfd` via FontForge tooling.
- Integration role: Shippable runtime font loaded by Wine/GDI-compatible text stack.
- Risks: Binary can drift from source if regenerated inconsistently; hard to review in diff form.
- Study notes: Use `ttx`/fonttools diff against prior build to verify table-level stability after source edits.

### `sources/gaming/wine/fonts/fixedsys.sfd`
- Purpose: FontForge source for Fixedsys-style bitmap font (classic VGA look).
- Important symbols/configuration: `OnlyBitmaps: 1`, `DisplaySize: 15`, `Width: 1092`, `OS2Version: 1`, explicit Windows/hhea ascender/descender values, and `#pragma makedep font vgafix.fon -d 128 15,1252,8`.
- Dependencies: FontForge plus makedep path for `.fon` generation.
- Integration role: Legacy UI/console compatibility font for apps expecting Fixedsys metrics/appearance.
- Risks: Many high-byte/control codepoints map to repeated placeholder bitmaps; subtle compatibility issues if altered.
- Study notes: Validate CP1252-era behavior and strike metrics first; this font is mostly metric-compatibility critical.

### `sources/gaming/wine/fonts/fixedsys.ttf`
- Purpose: Generated TrueType binary for Fixedsys.
- Important symbols/configuration: Bitmap-centric table set (`EBDT/EBLC/EBSC` present), `name` table identifies `Fixedsys`, FontForge 2.0 metadata, Wine vendor metadata.
- Dependencies: Built from `fixedsys.sfd`.
- Integration role: Runtime font binary used by Wine instead of parsing `.sfd`.
- Risks: Binary/source mismatch risk; regressions are opaque without table dumps.
- Study notes: Compare glyph count, cmap coverage, and strike tables against `fixedsys.sfd` expectations during audits.

### `sources/gaming/wine/fonts/fixedsys_jp.sfd`
- Purpose: JP-targeted FixedSys bitmap source variant.
- Important symbols/configuration: `#pragma makedep font jvgafix.fon -d 160 18,932,8`, `DisplaySize: 18`, `Width: 910`, `OS2_UseTypoMetrics: 1`, `OnlyBitmaps: 1`.
- Dependencies: FontForge and CP932-oriented `.fon` generation path.
- Integration role: Japanese locale compatibility font variant with tuned strike/metrics.
- Risks: Limited glyph set (`BeginChars ... 252`) and heavy placeholder reuse imply narrow compatibility scope; codepage assumptions are fragile.
- Study notes: Verify CP932 consumer expectations and whether missing/fullwidth behavior is handled outside this file.

### `sources/gaming/wine/fonts/fixedsys_jp.ttf`
- Purpose: Generated TrueType binary for JP FixedSys.
- Important symbols/configuration: Bitmap table stack (`EBDT/EBLC/EBSC`) and `name` metadata (`fixedsys_jp` / `FixedSys`).
- Dependencies: Output of `fixedsys_jp.sfd` generation.
- Integration role: Deployable JP runtime font in Wine environments.
- Risks: Binary edits are impractical; regeneration tool/version changes can alter output unexpectedly.
- Study notes: Keep regeneration reproducible and verify cmap/codepage behavior with locale-specific smoke tests.

### `sources/gaming/wine/fonts/genttf.ff`
- Purpose: Minimal FontForge script to convert `.sfd` inputs to `.ttf`.
- Important symbols/configuration: `Open($1)`, conditional `flags = 0x2000` for `symbol.sfd`, `Generate($2, "ttf", flags)`.
- Dependencies: FontForge scripting runtime and caller-supplied input/output paths.
- Integration role: Shared conversion helper for build automation across multiple font sources.
- Risks: Special-casing only `symbol.sfd` means other font-specific flags must be handled elsewhere.
- Study notes: Check what `0x2000` maps to in FontForge generation flags before changing behavior.

### `sources/gaming/wine/fonts/marlett.sfd`
- Purpose: FontForge source for Marlett-compatible UI symbol font.
- Important symbols/configuration: `Encoding: Symbol`, custom glyphs (including `f020` in private-use area), vector `SplineSet` geometry, `ShortTable: cvt`, and `#pragma makedep install`.
- Dependencies: FontForge; unlike bitmap-only fonts, this contains vector outlines.
- Integration role: Supplies Windows-style UI symbol glyphs (titlebar/control-style iconography) expected by some applications/themes.
- Risks: Symbol encoding and PUA mappings are compatibility-sensitive; visual regressions are likely if outlines are edited without reference rendering.
- Study notes: Prioritize cmap/mapping validation and screenshot-based visual diffs of UI controls after any change.

### `sources/gaming/wine/fonts/marlett.ttf`
- Purpose: Generated TrueType binary for Marlett.
- Important symbols/configuration: Vector-font table profile (`glyf`, `cvt `, `gasp`, no bitmap `EBDT/EBLC`), name metadata (`Marlett`, version `0.2`), and symbol-oriented glyph names.
- Dependencies: Built from `marlett.sfd`.
- Integration role: Runtime-delivered UI symbol font used by Wine at render time.
- Risks: Binary drift from source; symbol-font mapping bugs can appear as wrong UI icons rather than obvious text corruption.
- Study notes: Validate with UI-level rendering tests (window buttons, menu/check/radio symbols) rather than text-only tests.

