# Research: sources/multimedia/gstreamer/subprojects/gst-docs/scripts/assets/js/sitemap-rs-fixer.js

Source group: `group-023957-6d85b844de5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/assets/js/language-menu.js`

**Purpose**
- Extends hotdoc-generated navigation for Rust docs integration:
  - Injects a `rust` option into the Language dropdown when navbar DOM is created.
  - Rewrites API version menu entries to Rustdoc URLs.
  - Propagates `gi-language` query param into the sidenav iframe.

**Important symbols / configuration**
- `language_observer` (`MutationObserver`): waits for dynamically inserted `.dropdown` nodes and patches language menu.
- `transformVersionMenu(versions)`: removes default reset/divider items in `API versions-menu`, then rewrites existing links via `versions` map.
- `hotdoc-rust-info` element:
  - Presence indicates a Rustdoc page.
  - Attribute `hotdoc-rustdoc-versions` provides versions map (single quotes normalized before `JSON.parse`).
- `createTagsDropdown({ "API versions": ... })`: external helper used before link rewrite.
- `syncSidenavIframeParams()`: syncs `gi-language` URL param into `#sitenav-frame` src.

**Dependencies**
- Browser APIs: `MutationObserver`, `URL`, `URLSearchParams`, DOM APIs.
- External/global symbols not defined here: `assert`, `createTagsDropdown`.
- Required DOM structure/IDs/classes:
  - `#navbar-wrapper`, `.dropdown`, `a.dropdown-toggle`, `ul.dropdown-menu`
  - `#API versions-menu`
  - `#hotdoc-rust-info` with `hotdoc-rustdoc-versions`
  - `#sitenav-frame`

**Integration role**
- Acts as client-side glue between hotdoc navigation UI and Rustdoc content/versioning.
- Ensures language/version state is consistent across top navbar and iframe-based side navigation.

**Risks**
- `document.getElementById('hotdoc-rust-info').getAttribute(...)` is unconditional in `DOMContentLoaded`; missing element causes runtime error on non-Rust pages.
- `assert(link)` hard-fails if menu labels don’t exactly match `versions` keys.
- `language_observer.disconnect()` only runs when rust link is newly created; if already present, observer may continue running unnecessarily.
- String replacement for JSON parsing (`'`→`"`) is fragile if attribute content contains embedded quotes.

**Study notes**
- Verify where `assert`/`createTagsDropdown` come from and load order guarantees.
- Check whether this script is included on pages without Rust metadata; if yes, add guards.
- Confirm expected format contract for `hotdoc-rustdoc-versions` (JSON-like vs strict JSON).


## `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/assets/js/sitemap-rs-fixer.js`

**Purpose**
- Rewrites the “libs” side panel into a Rust-oriented crate index when `gi-language=rust` (or stored language is rust).

**Important symbols / configuration**
- `modifyLibsPanel()`:
  - Reads language from URL param, falls back to `utils.getStoredLanguage()`.
  - Rebrands main libs entry (`gi-extension-GStreamer-libs.html`) to “Rust crates”.
  - Uses `CRATES_LIST` and `CRATES_RENAMES` (templated by Python) to rewrite first-level panel links and labels.
  - Removes excess panels, child subtrees, and expand/collapse glyphicons to flatten nav.

**Dependencies**
- External/global symbols: `utils.getStoredLanguage`, `CRATES_LIST`, `CRATES_RENAMES`.
- Expected DOM anchors:
  - `a[data-nav-ref="gi-extension-GStreamer-libs.html"]`
  - `div[data-nav-ref="gi-extension-GStreamer-libs.html"]`
  - `:scope > div.sidenav-panel-body` structure.
- Event dependencies: listens to `DOMContentLoaded`, `popstate`, and custom `pushstate`/`replacestate` events (must be emitted elsewhere).

**Integration role**
- Converts generic GStreamer library sitemap UI into Rust crate navigation without rebuilding server-side docs.
- Keeps behavior reactive to SPA-like URL/history transitions.

**Risks**
- `apiref` is used without null-check; missing link causes crash.
- Assumes panel order aligns exactly with `CRATES_LIST`; mismatch can mislabel/remove wrong entries.
- Relies on custom history events that are nonstandard unless patched elsewhere.
- Destructive DOM removals are one-way; repeated calls may encounter partially modified state.

**Study notes**
- Trace where `CRATES_LIST`/`CRATES_RENAMES` are injected in build pipeline.
- Confirm whether `pushstate`/`replacestate` events are shimmed globally.
- Consider idempotence hardening for repeated invocations.


## `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/assets/js/theme-sync.js`

**Purpose**
- Synchronizes Rustdoc theme with Hotdoc theme selection and disables Rustdoc system-theme mode.

**Important symbols / configuration**
- `syncThemeWithHotdoc()`:
  - Detects active hotdoc style via global `getActiveStyleSheet()`.
  - Maps to `dark`/`light` and calls `window.switchTheme(newThemeName, true)` (Rustdoc API).
- On `DOMContentLoaded`:
  - `localStorage.setItem("rustdoc-use-system-theme", false)`.
  - Runs initial sync.
  - Sets `MutationObserver` on hotdoc frontend stylesheet `disabled` attribute to re-sync on theme toggles.

**Dependencies**
- External/global symbols: `getActiveStyleSheet`, `window.switchTheme`.
- DOM assumption: a stylesheet link matching `link[rel="stylesheet"][href*="frontend"]`.
- Browser APIs: `MutationObserver`, `localStorage`.

**Integration role**
- Provides visual consistency between host docs shell (Hotdoc) and embedded/linked Rustdoc presentation.

**Risks**
- Hard-disables system theme preference globally via localStorage, which may conflict with user expectation.
- Observes only one stylesheet link; alternate theme-switch implementations may not trigger.
- Assumes Rustdoc `switchTheme` exists when script runs.

**Study notes**
- Validate theme sync behavior across all supported doc layouts (embedded vs standalone Rustdoc pages).
- Check if `rustdoc-use-system-theme` should be scoped/conditional rather than always forced off.

