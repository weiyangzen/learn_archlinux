# Research: sources/virtualization-containers/podman/docs/source/_static/versions.json

Source group: `group-034619-8554e7b7bd88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/docs/source/_static/api.html`

**Purpose**
- Standalone API reference page that renders Podman OpenAPI docs with ReDoc and lets users switch API spec versions.

**Important symbols / configuration**
- `#versionSelect`: fixed-position version dropdown (bottom-right).
- Inline module script:
  - `fetch("versions.json")` loads available versions.
  - Populates dropdown with `v${version}` options, plus default `latest`.
  - `load()` rebuilds `#redoc-container` and calls `Redoc.init(...)`.
  - Spec URL pattern: `https://storage.googleapis.com/libpod-master-releases/swagger-${versionSelect.value}.yaml`.
  - `history.pushState(..., '?version=' + versionSelect.value)` keeps version in query string.
  - `document.title = 'Reference ' + versionSelect.value`.

**Dependencies**
- External JS: `https://cdn.jsdelivr.net/npm/redoc@v2/bundles/redoc.standalone.js`.
- External font CSS: Google Fonts (Montserrat/Roboto).
- Local static file: `versions.json`.
- Remote spec hosting: Google Cloud Storage `libpod-master-releases`.

**Integration role**
- Sits under docs static assets and provides a custom API-doc viewer separate from normal Sphinx page flow.
- Explicitly hides `readthedocs-flyout` so RTD’s version selector does not conflict with API version selection.

**Risks**
- Runtime dependency on external CDN/font/spec endpoints (offline or blocked network breaks rendering).
- No explicit fetch/error handling for `versions.json` or missing YAML versions.
- Query parameter handling trusts `?version=...` and may point to non-existent specs.
- Variable `version` is initialized but not used after query parse (minor maintainability smell).

**Study notes**
- Replacing the entire ReDoc container is an intentional perf workaround for repeated `Redoc.init` calls.
- Version list source of truth is local JSON; availability of remote `swagger-<version>.yaml` must stay aligned.

---

### FILE: `sources/virtualization-containers/podman/docs/source/_static/custom.css`

**Purpose**
- Overrides Sphinx heading sizing so non-`h1` headings used for flag names are not oversized.

**Important symbols / configuration**
- Selector: `h2,h3,h4,h5,h6`.
- Rule: `font-size: 120% !important;`.

**Dependencies**
- Relies on Sphinx-generated HTML heading tags and existing theme CSS precedence behavior.

**Integration role**
- Global docs style correction applied via static custom CSS.

**Risks**
- Broad selector can unintentionally shrink/enlarge headings across unrelated pages/components.
- `!important` makes future theme-level tuning harder.

**Study notes**
- Comment documents a specific Sphinx rendering quirk (header level progression not respected in desired way).

---

### FILE: `sources/virtualization-containers/podman/docs/source/_static/versions.json`

**Purpose**
- Declares supported API doc versions for the dropdown in `api.html`.

**Important symbols / configuration**
- JSON array of version strings, descending from `"5.7"` to `"3.1"`.

**Dependencies**
- Consumed directly by `api.html` via `fetch("versions.json")`.
- Implicit dependency on corresponding remote files `swagger-vX.Y.yaml` or `swagger-latest.yaml` naming scheme used by UI.

**Integration role**
- Acts as a lightweight release/version index for API documentation navigation.

**Risks**
- Manual list can drift from actual published spec artifacts.
- No metadata (e.g., EOL, prerelease, aliases), so UI cannot express lifecycle state.

**Study notes**
- Ordering appears newest-to-oldest; UI preserves this order when appending options.

