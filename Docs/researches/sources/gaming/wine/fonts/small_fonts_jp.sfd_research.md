# Research: sources/gaming/wine/fonts/small_fonts_jp.sfd

Source group: `group-019909-c7671e7e0e12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/fonts/small_fonts_jp.sfd`
- **Purpose:** FontForge source for Wine’s `Small Fonts` Japanese bitmap font variant (`UComments` references `jsmalle.fon` build target).
- **Important symbols/configuration:** `OnlyBitmaps: 1`; `BitmapFont: 11 ...` with BDF glyph payload; `Encoding: UnicodeBmp`; 228 chars; fixed-ish core width (`1303`) for many glyphs; OS/2 vendor `'Wine'`; `Lookup 'frac'` with ligatures for `onequarter`, `onehalf`, `threequarters`.
- **Dependencies:** FontForge/SplineFontDB format; downstream conversion to `.ttf`/`.fon`; consumers are Windows-compatible text stacks in Wine.
- **Integration role:** Source-of-truth editable artifact for tiny fallback UI/text rendering where legacy bitmap behavior matters.
- **Risks:** Mixed/odd metrics (e.g., negative/large values, `agrave` width `-25321`), placeholder glyphs (`NameMe-*`), bitmap-only scalability limits, fragile legacy encoding expectations.
- **Study notes:** Verify SFD→TTF/FON reproducibility, inspect glyph coverage vs CP932/WinANSI usage, and validate fractional GSUB behavior in real apps.

## `sources/gaming/wine/fonts/small_fonts_jp.ttf`
- **Purpose:** Compiled TrueType artifact corresponding to `small_fonts_jp.sfd`.
- **Important symbols/configuration:** Contains bitmap tables (`EBDT`, `EBLC`, `EBSC`), plus `cmap/glyf/head/hhea/hmtx/loca/maxp/name/post`, and `GDEF/GPOS/GSUB`; naming/version/license strings match `Small Fonts` / Wine metadata.
- **Dependencies:** Runtime font loaders (FreeType/GDI-compatible paths in Wine); produced by font build pipeline from SFD.
- **Integration role:** Shippable binary font used directly by Wine at runtime.
- **Risks:** Binary-only review is hard; malformed metrics or cmap quirks are easy to miss; compatibility depends on exact legacy mapping behavior.
- **Study notes:** Use `ttx`/fonttools diff against SFD intent (cmap, GSUB `frac`, strike data) and confirm glyph index/name alignment.

## `sources/gaming/wine/fonts/symbol.sfd`
- **Purpose:** FontForge source for Wine’s Symbol replacement (`FontName: WineSymbol`, `FamilyName: Symbol`).
- **Important symbols/configuration:** `Encoding: Custom`; `BeginChars: 257 192`; extensive Greek/math symbol set (e.g., `Alpha`, `Omega`, `integral*`, `arrowdbl*`, delimiter extension glyphs like `parenleftex`, `braceex`); OS/2 vendor `'Wine'`; `UComments: "#pragma makedep install"`.
- **Dependencies:** FontForge source format; expected conversion to TTF; consumed by apps requesting legacy Symbol semantics.
- **Integration role:** Core compatibility font for applications that depend on Symbol-encoded glyph indexing rather than normal Unicode text fonts.
- **Risks:** Custom encoding/cmap mismatch risks with modern Unicode expectations; many math/extender glyphs require precise metrics to avoid layout breakage.
- **Study notes:** Audit Adobe Symbol compatibility mapping, check `.notdef`/`AltUni2` strategy, and validate large-operator/extender assembly behavior in equation renderers.

## `sources/gaming/wine/fonts/symbol.ttf`
- **Purpose:** Compiled TrueType binary for the Wine Symbol font.
- **Important symbols/configuration:** Table set includes `FFTM`, `GDEF`, `OS/2`, `cmap`, `gasp`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`; embedded names/license/author URLs match the SFD metadata; glyph name list includes the same Symbol/math inventory.
- **Dependencies:** Wine runtime font path and platform font engines; generated from `symbol.sfd`.
- **Integration role:** Deployable compatibility font for legacy Symbol codepoints and math/Greek rendering in Wine-hosted apps.
- **Risks:** Any cmap or metric drift from SFD can cause visible symbol substitution/layout regressions; binary diffs are opaque without tooling.
- **Study notes:** Decompile with fonttools (`ttx`) to verify cmap encoding model, glyph order, and metrics consistency with `symbol.sfd`.

