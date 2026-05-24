# Research: sources/desktop/xdg-desktop-portal/doc/website/assets/docs-button-dark.png

Source group: `group-017751-ed8e7fce61ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [404.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/404.png)
- **Purpose:** Likely the 404-page visual asset (small banner-sized PNG).
- **Important symbols/config:** PNG RGBA (`IHDR`), `120x41`, `sRGB`, contains `eXIf` metadata.
- **Dependencies:** None at runtime beyond browser PNG decoding.
- **Integration role:** Probably referenced by 404 template/CSS as a fixed-size image.
- **Risks:** Raster-only; poor scaling on high-DPI if reused at larger sizes. EXIF/metadata can add noisy diffs.
- **Study notes:** Keep exact dimensions if used in layout constraints; verify visual alignment after replacement.

### [card.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/card.png)
- **Purpose:** Large card/preview image (likely social/share/docs preview).
- **Important symbols/config:** PNG RGBA, `1200x800`, includes `pHYs` and `tEXt Software=www.inkscape.org`.
- **Dependencies:** Generated artifact; likely derived from `card.svg`.
- **Integration role:** Used where raster card previews are required (OpenGraph-like cards or docs tiles).
- **Risks:** Source-of-truth drift if SVG is edited but PNG not regenerated.
- **Study notes:** Treat as build/export output; prefer editing `card.svg` then re-export consistently.

### [card.svg](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/card.svg)
- **Purpose:** Editable source for branded card artwork.
- **Important symbols/config:** `viewBox="0 0 158.75 105.83334"`, exports to `card.png` at `192 DPI`; key IDs include `filter62647...` (“Better Shadow”), `Gradient`, `alpha-to-white`, `child-svg`.
- **Dependencies:** SVG filter pipeline (`feFlood`, `feGaussianBlur`, `feOffset`, `feComposite`, `feColorMatrix`), `xlink:href` use reference, Inkscape metadata.
- **Integration role:** Design source for the `card.png` raster; contains logo mark + outlined “XDG Desktop Portal” path.
- **Risks:** Heavy filter chains can render slightly differently across engines; `xlink:href` is legacy syntax.
- **Study notes:** Text is already path data (not editable as plain text); edits should preserve export size/aspect to avoid downstream regressions.

### [docs-button-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/docs-button-dark.png)
- **Purpose:** Dark-theme docs button graphic.
- **Important symbols/config:** PNG RGBA, `362x64`, `sRGB`.
- **Dependencies:** None runtime; pairs with light variant.
- **Integration role:** Theme-specific CTA/button image in docs website.
- **Risks:** Raster text/logo can blur if CSS scales it; mismatch risk with light variant updates.
- **Study notes:** Keep parity with `docs-button.png` dimensions and visual spacing.

### [docs-button.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/docs-button.png)
- **Purpose:** Light-theme docs button graphic.
- **Important symbols/config:** PNG RGBA, `362x64`, `sRGB`.
- **Dependencies:** None runtime; likely alternate for dark counterpart.
- **Integration role:** Default/light CTA button asset.
- **Risks:** Theme switching bugs if one variant updates without the other.
- **Study notes:** Validate contrast and legibility in both themes after any branding tweaks.

### [page-logo-i.svg](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/page-logo-i.svg)
- **Purpose:** Inverted/light logo variant for dark backgrounds.
- **Important symbols/config:** `240x32`; fill is white (`#ffffff`) for both text path and icon group; contains `alpha-to-white` filter definition.
- **Dependencies:** SVG renderer; Inkscape metadata and guides.
- **Integration role:** Navbar/header logo when background is dark.
- **Risks:** Unused defs/metadata increase noise; path-based text is hard to edit semantically.
- **Study notes:** File mirrors `page-logo.svg` structure; maintain lockstep geometry between variants.

### [page-logo.svg](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/page-logo.svg)
- **Purpose:** Default/dark logo variant for light backgrounds.
- **Important symbols/config:** `240x32`; fill is black (`#000000`); includes icon group titled `xdg-portal` and outlined wordmark path.
- **Dependencies:** SVG renderer; similar structure to inverted variant.
- **Integration role:** Primary site logo asset in standard theme.
- **Risks:** Any shape change must be duplicated to inverted variant to avoid brand drift.
- **Study notes:** Text is path geometry, so typography changes require vector editing, not font substitution.

### [readme.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/readme.png)
- **Purpose:** Large README-facing preview/screenshot asset.
- **Important symbols/config:** PNG RGBA, `780x416`, `sRGB`.
- **Dependencies:** None runtime.
- **Integration role:** Likely embedded in project docs/README pages as a showcase image.
- **Risks:** Large binary churn in version control; unclear edit source if no matching SVG exists.
- **Study notes:** If content updates are frequent, consider keeping an editable source file path documented.

### [splash-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/splash-dark.png)
- **Purpose:** Dark-mode splash/hero image.
- **Important symbols/config:** PNG RGBA, `260x168`, `sRGB`.
- **Dependencies:** None runtime; dark/light pair relationship.
- **Integration role:** Theme-aware hero/splash element in docs landing or section header.
- **Risks:** Small raster may pixelate if stretched; visual mismatch with light variant can look inconsistent.
- **Study notes:** Keep identical framing/composition with `splash.png` for seamless theme switching.

### [splash.png](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal/doc/website/assets/splash.png)
- **Purpose:** Light-mode splash/hero image.
- **Important symbols/config:** PNG RGBA, `260x168`, `sRGB`.
- **Dependencies:** None runtime.
- **Integration role:** Default splash asset where dark mode is not active.
- **Risks:** Same scaling and consistency risks as dark variant.
- **Study notes:** Treat `splash.png` and `splash-dark.png` as a coordinated pair; test both in final layout.

