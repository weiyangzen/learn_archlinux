# Research: sources/security/gnupg/artwork/banner/Raleway-SemiBold.ttf

Source group: `group-026422-937c391a5ea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/artwork/banner/Raleway-SemiBold.ttf`
**Purpose**
- Bundled font asset for banner/artwork rendering (`Raleway SemiBold`), not executable code.

**Important symbols/configuration**
- TrueType/OpenType tables present: `cmap`, `glyf`, `GSUB`, `GPOS`, `kern`, `name`, `OS/2`, etc.
- Name/license strings indicate:
  - Family/style: `Raleway SemiBold` (Regular style record)
  - Version: `3.000`
  - Hinting metadata: `ttfautohint (v1.5)` parameters embedded.
- Feature tags visible include typography features like `liga`, `dlig`, `lnum`, `onum`, `smcp`, `salt`, `ss01`, `ss02`.
- Glyph naming indicates broad Latin + Cyrillic coverage (many `uni04xx` glyphs present).

**Dependencies / integration role**
- Dependency for visual fidelity of banner text where this font is referenced.
- Works together with the accompanying OFL license file for redistribution compliance.

**Risks**
- License obligations must be preserved (Reserved Font Name + OFL terms).
- Binary file: hard to review diffs; accidental replacement/corruption can silently alter rendering.
- Font rendering can vary by platform/font stack if fallback occurs.

**Study notes**
- Verify metadata/features with `fonttools ttx -l` / `otfinfo`.
- If edited/subsetted, re-check name tables and OFL requirements.

---

### `sources/security/gnupg/artwork/banner/Raleway-license.txt`
**Purpose**
- Carries legal terms for the bundled Raleway font.

**Important symbols/configuration**
- Declares **SIL Open Font License 1.1**.
- Includes copyright holders and **Reserved Font Name: Raleway**.
- Core conditions explicitly included (no selling font alone, preserve notices/license, rename modified versions, etc.).

**Dependencies / integration role**
- Legal companion to the `.ttf`; should ship with distributed artifacts using this font.

**Risks**
- Missing this file in distribution may create compliance issues.
- Modified font builds must not keep reserved name unless permission is granted.

**Study notes**
- Keep this text unchanged and colocated with font assets.
- If packaging artifacts, ensure OFL text is included in notices/licenses bundle.

---

### `sources/security/gnupg/artwork/banner/banner-full.png`
**Purpose**
- Final raster banner image asset (likely the rendered/assembled full banner).

**Important symbols/configuration**
- PNG with standard chunks (`IHDR`, `IDAT`, `IEND`).
- `IHDR` shows 8-bit RGBA (`color type 6`).
- `tEXt Software` indicates it was produced with **Inkscape**.
- `pHYs` chunk present (pixel density metadata embedded).

**Dependencies / integration role**
- Consumed directly as artwork output; independent from runtime code logic.
- Likely paired with font/source assets for reproducible design updates.

**Risks**
- Binary-only review: visual or metadata regressions are easy to miss in text diffs.
- Large image assets can impact repo size and downstream packaging.
- If regenerated, tooling/version changes (e.g., Inkscape) may produce noisy diffs.

**Study notes**
- Use `pngcheck`/`identify` for deterministic metadata checks.
- Prefer visual diffing (before/after renders) in addition to git diff for this file.

