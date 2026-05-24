# Research: sources/virtualization-containers/libvirt/docs/js/virt-tools-blog-planet.js

Source group: `group-029549-24380e69b0f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/docs/js/main.js`

**Purpose**
- Handles docs-site UI behavior on page load:
  - Shrinks/hides top navigation while scrolling.
  - Enables advanced search UI.
  - Rewrites a simple search form submission into a target-specific query (website/wiki/mailing lists).

**Important symbols / configuration**
- `pageload()`: wires scroll listener and search form behavior.
- Scroll threshold: `shrinkOn = 94`; toggles `"navhide"` class on `body`, `home`, `jumplinks`, `search`.
- `advancedsearch(e)`: intercepts submit, builds a new GET form dynamically.
- Search target source: radio inputs named `"what"`; defaults to `"website"`.

**Dependencies**
- DOM IDs must exist: `home`, `jumplinks`, `search`, `body`, `advancedsearch`, `simplesearch`, `searchq`.
- External endpoints:
  - `https://duckduckgo.com/` with hidden `sites` parameter.
  - `https://lists.libvirt.org/archives/search` with hidden `mlist` parameter.

**Integration role**
- Frontend behavior layer for docs pages; expects accompanying CSS class semantics (`navhide`, `advancedsearch`) and matching HTML structure/forms.

**Risks / issues**
- Logic bug: `else if (what == "devs" || "users")` is always truthy because `"users"` is a non-empty string; effectively routes all non-website/wiki searches to mailing-list endpoint.
- Direct `className` replacement can clobber other classes.
- No null checks for several required elements; missing elements can throw errors.

**Study notes**
- Verify where/when `pageload()` is invoked (likely HTML `onload`).
- Confirm intended behavior for `"users"` branch; likely should be `what == "devs" || what == "users"`.


### `sources/virtualization-containers/libvirt/docs/js/meson.build`

**Purpose**
- Declares JavaScript docs assets, installs them, and copies them into build tree for uninstalled browsing.

**Important symbols / configuration**
- `docs_js_files = ['main.js', 'virt-tools-blog-planet.js']`.
- `install_data(..., install_dir: docs_html_dir / 'js')`.
- Version-gated copy behavior:
  - `fs.copyfile(file)` for Meson `>=0.64.0`.
  - `configure_file(..., copy: true)` for older Meson.
- Appends source:dest mapping into `install_web_files`.

**Dependencies**
- Meson build system and `docs_html_dir`/`install_web_files` defined in parent build context.
- Meson feature availability (`fs.copyfile` by version).

**Integration role**
- Build/install bridge for docs JS assets; also supports local viewing from uninstalled build tree.

**Risks / issues**
- Depends on correct upstream initialization of `install_web_files`; silent integration break if not present.
- Dual-path version logic adds maintenance overhead for old Meson compatibility.

**Study notes**
- Check top-level docs build to see how `install_web_files` is consumed (packaging vs test tooling).


### `sources/virtualization-containers/libvirt/docs/js/virt-tools-blog-planet.js`

**Purpose**
- Fetches Atom feed from `planet.virt-tools.org` and renders a short recent-entry list into docs page element `#planet`.

**Important symbols / configuration**
- `fetchRSS()` early-returns for `file:` protocol and missing `#planet`.
- `XMLHttpRequest` GET to `https://planet.virt-tools.org/atom.xml`.
- Selector: `feed > entry:not(:nth-of-type(1n+5))` (effectively first 4 entries).
- Render output: `<dl>` containing linked titles (`<dt>`) and metadata (`<dd>` with author/date).
- Load hook: `window.addEventListener("load", ...)`.

**Dependencies**
- Browser DOM/XHR APIs and XML parsing via `responseXML`.
- Feed schema assumptions: `author > name`, `title`, `updated`, `link[href]`.
- Presence of page container with id `planet`.

**Integration role**
- Optional dynamic content module for docs/home page to surface latest virt-tools blog activity.

**Risks / issues**
- Cross-origin request requires feed server CORS compatibility.
- No timeout/retry/fallback UI; failures only log to console.
- Assumes feed fields exist; missing nodes would throw when accessing `.textContent`.
- Uses locale `"default"` for date formatting, so output varies by user environment.

**Study notes**
- Confirm target browsers support `NodeList.forEach` and template literals for this docs site baseline.
- Check whether strict CSP or network constraints in docs hosting can block feed loading.

