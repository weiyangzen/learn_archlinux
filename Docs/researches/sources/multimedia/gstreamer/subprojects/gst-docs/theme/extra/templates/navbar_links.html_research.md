# Research: sources/multimedia/gstreamer/subprojects/gst-docs/theme/extra/templates/navbar_links.html

Source group: `group-023961-41a4129b8939`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/theme/extra/templates/brand-logo.html`

### Purpose
Provides the brand logo markup for the docs theme header/navigation, linking visual identity to a local SVG asset.

### Important symbols/configuration
- `<img src="assets/images/gstreamer-logo.svg" alt="Home">`
- `alt="Home"` signals the logo doubles as “home” affordance contextually (even though no `<a>` wrapper is shown in this snippet).

### Dependencies
- Static asset: `assets/images/gstreamer-logo.svg`.
- Template inclusion point in the docs theme (not shown here) must place this partial in a clickable or visible header area.

### Integration role
Acts as a tiny reusable template partial for branding; likely injected by the docs generator theme into top navigation.

### Risks
- If the asset path changes, logo silently breaks.
- Accessibility is only partial: `alt` exists, but without surrounding link semantics users may not get expected “go home” behavior.
- No responsive attributes (`width`, `height`, `srcset`) in snippet; layout shift/perf tuning depends on external CSS.

### Study notes
- Verify where this partial is included and whether parent template wraps it in `<a href="/">...`.
- Check static asset pipeline copies `assets/images/gstreamer-logo.svg` to output root expected by this relative path.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/theme/extra/templates/extra_head.html`

### Purpose
Injects favicon and touch icon metadata into `<head>` for cross-platform browser/device icon support.

### Important symbols/configuration
- Multiple `<link rel="icon" type="image/png" ... sizes="..."/>` entries (`16x16` through `228x228`).
- Android-specific shortcut icon:
  - `<link rel="shortcut icon" sizes="196x196" .../>`
- iOS touch icons:
  - `<link rel="apple-touch-icon" ... sizes="120x120|152x152|180x180"/>`

### Dependencies
- Static files under `assets/images/` matching every referenced size.
- Browser/platform behavior for icon selection; relies on correct `sizes` values and availability.

### Integration role
Theme-level head partial to standardize branding across tabs, bookmarks, homescreen shortcuts on multiple platforms.

### Risks
- Missing any referenced PNG yields 404s in generated docs.
- Uses only PNG links in this snippet; no SVG favicon fallback shown.
- Large list can drift from actual generated assets if icon build process changes.

### Study notes
- Audit actual asset directory for one-to-one size coverage.
- Confirm whether manifest/web app metadata is defined elsewhere; this file handles only link tags.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/theme/extra/templates/navbar_links.html`

### Purpose
Defines top navbar links, including an “API References” dropdown and direct links to manuals/tutorials.

### Important symbols/configuration
- `@require(page)` indicates template engine expects a `page` context object.
- Dropdown structure:
  - Label: `API References`
  - Iterated tuples:
    - `("gstreamer/gi-index.html","GStreamer core")`
    - `("libs.html","GStreamer Libraries")`
    - `("plugins_doc.html","GStreamer Plugins")`
- Additional links:
  - `application-development/index.html` (“Application manual”)
  - `tutorials/index.html` (“Tutorials”)

### Dependencies
- Template engine supporting `@require`, `@for`, `@end` directives.
- Frontend behavior/classes tied to dropdown:
  - `dropdown`, `dropdown-toggle`, `data-toggle="dropdown"`, `caret` (likely Bootstrap-style JS/CSS).
- Target HTML pages must exist in generated docs output.

### Integration role
Primary navigation composition for docs UX; routes users to API docs, manual, and tutorials from a common navbar.

### Risks
- Hardcoded relative paths can break if doc output layout changes.
- Dropdown depends on JS/CSS framework; if not loaded, menu may be non-functional.
- Minor structural correctness concern should be verified in full file: snippet shows no explicit closing `</ul>` before `</li>` in the dropdown block.

### Study notes
- Validate rendered HTML output to catch template/markup mismatches.
- Confirm accessibility behavior (`aria-*`, keyboard nav) provided by loaded navbar framework, not just static attributes here.

