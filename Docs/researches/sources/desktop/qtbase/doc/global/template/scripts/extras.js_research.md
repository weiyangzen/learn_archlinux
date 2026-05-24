# Research: sources/desktop/qtbase/doc/global/template/scripts/extras.js

Source group: `group-013404-b960d5dcdb27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/doc/global/template/scripts/extras.js`

**Purpose**
- Adds documentation-page interaction behavior: anchor scrolling with offset, hash navigation correction, and collapsible TOC/sidebar blocks.

**Important symbols / configuration**
- `vOffset_init = 65`, `vOffset`: scroll offset used when jumping to anchors; dynamically changed based on collapsed/expanded state.
- `c = 'collapsed'`: CSS class used to represent collapsed toggles.
- `toggleList(toggle, content, maxItems)`: central collapse/expand helper.
- Hash guard regex: `/[^a-z0-9_\.\#\-]/i` to reject suspicious hash chars before selector use.

**Dependencies**
- jQuery (`$`, event binding, DOM traversal, animation).
- Expected DOM structure/classes/IDs: `.sidebar .toc`, `#sidebar-content`, `.sectionlist`, `#toc-toggle`, `#sidebar-toggle`.

**Integration role**
- Works as presentation-layer glue for the generated docs template.
- Coordinates anchor scrolling with floating header spacing and responsive collapsed navigation lists.

**Risks / issues**
- Uses `$(window).load(...)` and `bind('hashchange', ...)`, both legacy jQuery patterns.
- Selector typo/oddity: `$('.sidebar toc')` likely intended `.sidebar .toc`; current check may fail and skip TOC toggle setup.
- `tgt.offset()` is used without guarding empty targets in `hashChanged`, which can throw if hash target not found.
- Global mutable `vOffset` can couple unrelated interactions and produce inconsistent anchor positioning.

**Study notes**
- Verify actual template HTML to confirm `.sidebar toc` vs `.sidebar .toc`.
- Trace all consumers of `collapsed` class in CSS to understand visual state contract.
- Check whether anchor IDs commonly include dots; escaping logic suggests they do.

---

## `sources/desktop/qtbase/doc/global/template/scripts/main.js`

**Purpose**
- Main site-theme behavior script: cookie banner handling, responsive nav toggles, sticky header/sidebar/footer behavior, tab UI, external SDK/feed loading, and menu link reshuffling for smaller widths.

**Important symbols / configuration**
- Cookie helpers: `createCookie`, `readCookie`, `eraseCookie`.
- `load_sdk(s,id,src)`: guarded dynamic script injection.
- `oneQt` namespace with core methods:
  - `stickySidebar`, `stickyHeader`, `footerPosition`
  - `tabContents`
  - `liveFeeds` / `blogFeed`
  - `extraLinksToMain` / `mainLinkstoExtra`
- Hardcoded values:
  - Mobile/layout threshold `1280`.
  - Header height `79`.
  - Cookie name/value: `cookies_nom = yum` (180 days).
  - External SDK URLs (Facebook/Twitter/Google JSAPI).
  - Facebook app ID embedded in URL.

**Dependencies**
- jQuery and jQuery effects (`slideToggle`, `fadeIn/Out`, `animate`).
- `Modernizr` (placeholder test + fallback loader).
- Google Feeds API (`google.load("feeds", "1", ...)`) and `google.feeds.Feed`.
- Globals expected from page template: `wpThemeFolder`, possibly `cookie_added`.

**Integration role**
- Central client-side behavior layer for the template’s navigation, layout stickiness, social/feed widgets, and responsive menu composition.
- Bridges static markup + external services to produce dynamic page chrome.

**Risks / issues**
- `cookie_added` scoping bug risk: assigned with `var` inside handlers/branches, but read in `stickyHeader`; likely not reliably global.
- Deprecated/legacy APIs: `escape/unescape`, `toGMTString`, `$(window).load`, Google Feeds API (historically sunset), protocol-relative URLs.
- Potential mixed-content/security concerns from external third-party scripts and hardcoded app ID.
- Performance risk: heavy `scroll`/`resize` handlers without throttling/debouncing.
- DOM mutation pattern in menu link transfer may reorder links repeatedly across resizes.

**Study notes**
- Confirm where `wpThemeFolder` and `cookie_added` are defined in template pipeline.
- Check whether Google feed rendering still works in current runtime; likely migration target.
- Audit CSP/SRI policy compatibility for injected third-party scripts.
- Consider modern replacements for deprecated cookie/date and load/event APIs.

