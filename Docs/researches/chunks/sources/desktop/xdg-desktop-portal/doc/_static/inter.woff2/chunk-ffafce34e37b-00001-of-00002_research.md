### Chunk Notes: `sources/desktop/xdg-desktop-portal/doc/_static/inter.woff2` (bytes 0–262144)

- **Purpose**
  - Binary webfont asset (`wOF2` signature) used by generated documentation UI for typography (likely Inter family).

- **Important symbols/configuration seen in chunk**
  - File starts with WOFF2 magic: `wOF2`.
  - OpenType variation-related table tags are visible (e.g., `HVAR`, `MVAR`, `STAT`), which strongly suggests this is a **variable font** build rather than a static single-instance TTF/OTF.
  - No source-level symbols/functions are extractable from this chunk because content is compressed binary font data.

- **Dependencies**
  - Browser WOFF2 decoding support.
  - CSS `@font-face` references in the docs static bundle.
  - Docs theme/static asset pipeline that serves `_static/inter.woff2`.

- **Integration role**
  - Presentation-layer dependency only: affects text rendering in docs, not portal runtime logic.
  - Sits in docs static assets path, so it is tied to documentation build/output distribution.

- **Risks**
  - **Licensing/compliance risk** if font license metadata is missing or mismatched with redistribution.
  - **Integrity risk**: binary corruption is hard to review in diffs.
  - **Performance risk**: large font payload can impact docs load time if not subsetted/cached well.
  - **Compatibility risk** on older/non-WOFF2 user agents (if no fallback font chain is configured).

- **Study notes / next checks**
  - Use font tooling on the full file (`woff2_info`, `ttx`/fonttools) to extract real metadata/tables.
  - Verify where docs CSS references this asset and whether fallbacks/subsetting are configured.
  - Confirm license/NOTICE coverage for this bundled font in the repository.
