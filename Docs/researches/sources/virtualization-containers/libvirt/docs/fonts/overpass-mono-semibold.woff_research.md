# Research: sources/virtualization-containers/libvirt/docs/fonts/overpass-mono-semibold.woff

Source group: `group-029542-b6c63fcd056c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/docs/fonts/overpass-mono-semibold.woff`
- **Purpose**: Bundled webfont asset for libvirt docs; filename indicates **Overpass Mono, Semibold** (likely for code-ish/monospaced UI text in docs).
- **Important symbols/configuration**: WOFF v1 container (`wOFF`) wrapping TrueType/OpenType tables. Notable tables present: `cmap`, `glyf`, `loca`, `head`, `hhea`, `hmtx`, `maxp`, `name`, `post`, plus layout/shaping tables `GDEF`, `GPOS`, `GSUB`, and hinting tables `cvt `, `fpgm`, `prep`, `gasp`.
- **Dependencies**: Consumed by browser font stack via CSS `@font-face`; relies on docs theme/static asset pipeline and path correctness. No code dependency inside libvirt runtime.
- **Integration role**: Static documentation frontend asset under `docs/fonts/`; participates in typography consistency when docs are served locally or published.
- **Risks**: Binary asset is opaque in review/diff; potential licensing/compliance drift if source/license metadata is missing nearby; possible larger payload/slow first paint versus `woff2`; broken rendering if CSS references mismatch filename/weight.
- **Study notes**: Confirm where this exact file is referenced in docs CSS and whether `font-weight: 600` is mapped; verify fallback stack and preload behavior; verify Overpass license text is committed in docs assets.

### `sources/virtualization-containers/libvirt/docs/fonts/overpass-regular.woff`
- **Purpose**: Bundled webfont asset for libvirt docs; filename indicates **Overpass Regular** (likely primary proportional body/UI text face).
- **Important symbols/configuration**: Also WOFF v1 with standard sfnt tables (`cmap`, `glyf`, `loca`, `head`, `hhea`, `hmtx`, `maxp`, `name`, `post`) and advanced text layout support (`GDEF`/`GPOS`/`GSUB`) plus TrueType hinting (`cvt `, `fpgm`, `prep`, `gasp`).
- **Dependencies**: Browser font loading + docs CSS declarations (`@font-face`, style/weight mapping). Served as static file by docs hosting/build output.
- **Integration role**: Core typography asset for documentation pages; pairs with other Overpass variants for visual hierarchy.
- **Risks**: Same binary-review and licensing visibility risks; potential duplicate/legacy format overhead if `woff2` exists elsewhere; regressions in text metrics if replaced without rechecking layout.
- **Study notes**: Trace CSS usage for regular weight (`400`) and style; check if both `woff` and `woff2` are shipped and whether `woff` is fallback-only; validate cache headers/fingerprinting strategy for doc static assets.

