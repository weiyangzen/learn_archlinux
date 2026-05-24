# Research: sources/base-system/systemd/docs/_layouts/forward.html

Source group: `group-008422-ac3ba8202ada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/docs/_layouts/default.html`

**Purpose**
- Primary Jekyll layout wrapper for normal docs pages.
- Provides shared page chrome and injects page body via `{{ content }}`.

**Important symbols/configuration**
- `{% include head.html %}`: centralizes `<head>` metadata/assets.
- `{% include header.html %}` and `{% include footer.html %}`: shared nav/footer fragments.
- `<div class="container"> {{ content }} </div>`: consistent content width/layout.
- `<html lang="en">`: default language for generated pages.

**Dependencies**
- Jekyll/Liquid rendering engine.
- Include partials: `head.html`, `header.html`, `footer.html`.
- CSS expectations for `.container` likely defined in site stylesheet.

**Integration role**
- Acts as base layout for most docs pages; other pages inherit consistent structure without duplicating markup.
- Any include change propagates site-wide.

**Risks**
- Missing/invalid include files will fail build or break page structure.
- If `head.html` is misconfigured, global SEO/accessibility/performance regressions affect all pages.
- Hardcoded `lang="en"` may be limiting for localization.

**Study notes**
- Verify front matter in content pages maps to this layout.
- Inspect included partials to understand global metadata, script loading, and navigation behavior.
- Confirm `.container` styling in `style.css` for responsive constraints.

---

## `sources/base-system/systemd/docs/_layouts/forward.html`

**Purpose**
- Dedicated redirect layout for moved docs pages.
- Performs immediate client-side forwarding while showing a fallback link.

**Important symbols/configuration**
- `<meta http-equiv="refresh" content="0;url={{ page.target }}"/>`: zero-delay redirect.
- `{{ page.target }}`: required per-page front matter variable defining destination URL.
- `<meta name="robots" content="noindex,follow">`: avoid indexing redirect page while preserving crawl flow.
- `<link rel="canonical" href="{{ page.target }}"/>`: canonicalizes to destination.
- `<title>Redirecting to {{ page.target }}</title>` and body message provide human-readable fallback.

**Dependencies**
- Jekyll/Liquid for `page.target` substitution and include rendering.
- Shared include `header.html`.
- Site stylesheet at `{{ "/style.css" | prepend: site.baseurl }}`.
- Browser support for meta refresh (widely supported, but client-side behavior).

**Integration role**
- Supports docs URL migration without immediate hard server redirect rules.
- Preserves user navigation and some SEO signals during content moves.

**Risks**
- If `page.target` is missing/invalid, page becomes broken and may self-reference.
- Meta refresh is weaker than HTTP 301/308 for SEO and tooling; best as static-site fallback.
- `href="/favicon.png"` is absolute-root and may break when hosted under subpaths (unlike stylesheet using `site.baseurl`).

**Study notes**
- Check all pages using this layout enforce/validate `page.target`.
- Prefer server-side redirects where infrastructure allows; keep this for static hosting fallback.
- Review target URL format consistency (absolute vs relative) to avoid redirect loops.

