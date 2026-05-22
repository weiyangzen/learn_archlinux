# Research: sources/base-system/btrfs-progs/Documentation/index.rst

## Purpose
Top-level documentation landing page organizing Btrfs docs into overview, feature, developer, and TODO sections.

## Important symbols/config
- Three-column layout via raw HTML table wrapping multiple `toctree` blocks.
- Primary navigation buckets:
  - Overview: intro/status/version docs and references.
  - Features: topical chapters (compression, scrub, subvolumes, zoned, etc.).
  - Developer docs: design notes, internal APIs, workflow docs.
- Help channels and issue tracker links are embedded.

## Dependencies
- Depends on existence/consistency of all referenced doc names.
- Render behavior relies on theme support for included raw HTML.

## Integration role
- Main sitemap entrypoint for built docs; controls discoverability/order.

## Risks
- Raw HTML table layout may be brittle across themes and non-HTML builders.
- Broken toctree entries can block or degrade Sphinx builds/navigation.

## Study notes
- Keep this file aligned with actual curated doc scope; stale entries degrade UX.
- Consider alternate layout fallback if raw HTML portability becomes an issue.
