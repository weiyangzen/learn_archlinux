# Research: sources/graphics/mesa/docs/_extra/_redirects

Source group: `group-020581-99dc2fc1f6bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/docs/_extra/_redirects`

- **Purpose**
  - Defines URL redirect rules for Mesa documentation/site pages, mainly to preserve old paths and forward users to current locations (internal docs paths and a few external URLs).

- **Important symbols / configuration**
  - Each line follows a redirect rule pattern: `from-path to-path [status]`.
  - Entries with explicit `301` are permanent redirects (e.g., `/versions.html -> /relnotes.html 301`).
  - Some rules omit status (e.g., `/shading.html /glsl.html`, external redirects); behavior then depends on hosting parser defaults.
  - Includes both internal path rewrites and full external targets:
    - `https://www.mesa3d.org/...`
    - `https://gitlab.freedesktop.org/.../amber/docs/thanks.rst`

- **Dependencies**
  - Consumed by the static hosting/deployment layer that supports `_redirects` syntax (Netlify-style format is implied by file naming/syntax).
  - Depends on destination pages continuing to exist at listed internal paths and external URLs.

- **Integration role**
  - Acts as compatibility glue between historical doc URLs and the current doc structure.
  - Helps avoid broken links from bookmarks, search indexes, and third-party references.

- **Risks**
  - Mixed explicit/implicit status codes can create inconsistent SEO/caching behavior.
  - External destination URLs may drift or go stale (especially branch-specific GitLab links like `amber`).
  - Chained redirects are possible if destination paths are later redirected again elsewhere.

- **Study notes**
  - Verify redirect precedence/order semantics in the deploy platform (many parsers apply top-to-bottom first match).
  - Normalize intent by explicitly setting status codes where permanence matters.
  - Periodically audit all targets (internal and external) with link checks during docs release cycles.

