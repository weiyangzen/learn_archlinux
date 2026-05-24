# Research: sources/security/gnupg/artwork/banner/banner.svg

Source group: `group-026424-2b919b3d6efd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: [sources/security/gnupg/artwork/banner/banner.svg](/home/sansha/Github/learn_archlinux/sources/security/gnupg/artwork/banner/banner.svg)

**Purpose**
- Master Inkscape-authored SVG containing multiple GnuPG promotional banner layouts in one file (horizontal/full, skyscraper, rectangle, half).
- Appears intended as a source asset for exporting web campaign graphics with consistent branding/copy (“support online privacy now!”, “Trusted by activists, journalists and lawyers…”).

**Important symbols / configuration**
- Root metadata: Inkscape `0.92.1`, `viewBox="0 0 210 297"`, A4-sized canvas.
- Named banner groups (primary integration handles):
  - `g#banner-full`
  - `g#banner-skyscraper`
  - `g#banner-rectangle`
  - `g#banner-half`
- Per-group export hints: `inkscape:export-xdpi` / `inkscape:export-ydpi`.
- Reused brand colors: light background `#f7f7f7`, primary blue `#0093dd`.
- Text uses `Bungee`, `Raleway`, `Libre Baskerville`; some lettering is path-converted (large `path d=...`) rather than editable text.
- `<defs><style>` declares classes and an `@font-face` for `CastleT` (`src:url("#FontID0")`), but no obvious embedded `FontID0` glyph block in shown content.

**Dependencies**
- SVG renderer/browser support.
- Inkscape-specific attributes (`inkscape:*`, `sodipodi:*`, `flowRoot`) for editing fidelity.
- Local/system font availability for non-outlined text (`Bungee`, `Raleway`, `Libre Baskerville`, possibly `CastleT`).

**Integration role**
- Acts as a single source-of-truth artwork file for generating multiple ad/banner aspect ratios from named groups.
- Consumers likely export specific group IDs to PNG/SVG outputs rather than serving this full composite directly.

**Risks**
- Maintainability risk: very large path data is hard to review/edit safely.
- Portability risk: `flowRoot` and Inkscape-specific constructs are not broadly interoperable.
- Font risk: if fonts are unavailable (or `CastleT` embedding is incomplete), text rendering can drift.
- Accessibility risk: no meaningful `<title>`/`<desc>` for screen-reader/semantic use.
- Payload risk: shipping whole master SVG in production would be heavier than per-banner exports.

**Study notes**
- Prefer editing in Inkscape to preserve layer/group semantics and transforms.
- For deterministic output, outline final text or package fonts during export workflow.
- Treat this file as a design source; create derived, per-format deliverables for runtime use.

