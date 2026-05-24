# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/jsonreference/internal/normalize_url.go

Source group: `group-033328-26a7b2d79936`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/go-openapi/jsonreference/internal/normalize_url.go`

**Purpose**
- Implements in-repo URL normalization (replacement for deprecated `purell` usage).
- Applies a limited “safe” normalization set: lowercase scheme/host, remove default port, collapse duplicate slashes in path, and clear `RawPath`/`RawFragment` so canonical encoded output is regenerated.

**Important symbols / configuration**
- Constants:
  - `defaultHTTPPort = ":80"`
  - `defaultHTTPSPort = ":443"`
- Regexes:
  - `rxPort = (:\d+)/?$` (detect terminal numeric port)
  - `rxDupSlashes = /{2,}` (collapse repeated `/` in path)
- Main entrypoint:
  - `NormalizeURL(u *url.URL)`
- Helpers:
  - `lowercaseScheme`, `lowercaseHost`, `removeDefaultPort`, `removeDuplicateSlashes`

**Dependencies**
- Standard library only: `net/url`, `regexp`, `strings`.
- No external normalization library dependency (explicitly replacing old `purell` call).

**Integration role**
- Internal canonicalization utility for JSON reference handling in vendored `go-openapi/jsonreference`.
- Likely used before comparing/resolving `$ref` URLs so equivalent URLs normalize to the same form.

**Risks / edge cases**
- Path slash collapsing may alter semantics for servers where `//` is meaningful.
- Port stripping only targets `http:80` and `https:443`; other scheme defaults are untouched.
- Clearing `RawPath`/`RawFragment` may change byte-level representation (while preserving semantic URL intent).
- Normalization scope is intentionally narrow (no query normalization, dot-segment cleanup, etc.), so callers must not assume full RFC-canonicalization.

**Study notes**
- Behavior intentionally mirrors a subset of previous `purell.FlagsSafe | FlagRemoveDuplicateSlashes`.
- Useful to verify downstream tests for:
  - `HTTP://Example.com:80//a//b` -> lowercased host/scheme, `:80` removed, path collapsed.
  - HTTPS `:443` removal.
  - Preservation of non-default ports and untouched query components.

