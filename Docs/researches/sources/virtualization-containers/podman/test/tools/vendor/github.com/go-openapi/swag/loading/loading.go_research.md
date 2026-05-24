# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/loading.go

Source group: `group-034928-564190879cab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/LICENSE`
- **Purpose**: Declares Apache License 2.0 terms for this vendored `go-openapi/swag/loading` code.
- **Important terms/config**: Grants copyright + patent license; requires preservation of license/notice on redistribution; includes patent-termination clause on litigation.
- **Dependencies**: Legal dependency, not runtime code dependency.
- **Integration role**: Enables Podman test tooling to vendor and redistribute this package under compliant terms.
- **Risks**: Compliance risk if NOTICE/license propagation or modification notices are omitted in downstream redistribution.
- **Study notes**: Pay attention to Sections 3 (patents), 4 (redistribution conditions), 7–8 (warranty/liability disclaimers).

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/doc.go`
- **Purpose**: Package doc stub; states package loads files from HTTP or local filesystem.
- **Important symbols/config**: `package loading` declaration; SPDX metadata.
- **Dependencies**: None.
- **Integration role**: Provides package-level documentation entrypoint for Go tooling.
- **Risks**: None functionally.
- **Study notes**: Use as orientation only; behavior lives in `loading.go`, `options.go`, and format-specific helpers.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/errors.go`
- **Purpose**: Defines package-scoped sentinel-style error type/value.
- **Important symbols/config**: `type loadingError string`, `const ErrLoader`, `func (loadingError) Error()`.
- **Dependencies**: None external.
- **Integration role**: Normalizes loader-related failures and is wrapped/joined by higher-level functions.
- **Risks**: String-based sentinel can be less expressive than structured error types; callers should use `errors.Is` patterns where wrapping is used.
- **Study notes**: Track where `ErrLoader` is wrapped (`errors.Join` / `%w`) to understand error matching behavior.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/json.go`
- **Purpose**: JSON-specific path matcher and document loader.
- **Important symbols/config**: `JSONMatcher` accepts `.json`, `.jsn`, `.jso`; `JSONDoc` loads bytes via shared loader and returns `json.RawMessage`.
- **Dependencies**: `encoding/json`, `path/filepath`, shared `LoadFromFileOrHTTP`, `ErrLoader`.
- **Integration role**: Format adapter that reuses common transport/path logic.
- **Risks**: No JSON validation here; returns raw bytes as JSON message, so malformed JSON may fail only in downstream consumers.
- **Study notes**: Error handling uses `errors.Join(err, ErrLoader)` for classification while preserving underlying cause.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/loading.go`
- **Purpose**: Core transport/path strategy for loading bytes from local paths or HTTP(S).
- **Important symbols/config**:
  - `LoadFromFileOrHTTP`: chooses strategy using options.
  - `LoadStrategy`: selects remote loader for paths prefixed `http`, else local loader with URI/path normalization.
  - `loadHTTPBytes`: HTTP GET with timeout, optional basic auth, custom headers, status check (`200` required), reads response body.
  - Special handling for `file://` and Windows/UNC cases; embed FS path cleanup.
- **Dependencies**: `net/http`, `net/url`, `context`, `io`, `path/filepath`, `runtime`, `embed`, options from `options.go`.
- **Integration role**: Central plumbing used by JSON/YAML helpers and any consumer needing unified local/remote file fetch.
- **Risks**:
  - Scheme detection is `strings.HasPrefix(pth, "http")` (coarse; non-HTTP strings starting with `http` may misroute).
  - `file://` handling is intentionally liberal; host parsing on non-Windows may yield surprising local paths.
  - Only `200 OK` is accepted; other successful codes (e.g., `204`, `206`, some redirects after client policy) treated as failure.
  - Logs body close errors via global logger, which may be noisy in strict test environments.
- **Study notes**: This file is the behavior hotspot; test matrix should emphasize URI normalization, Windows path variants, embed FS semantics, and HTTP option interactions.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/options.go`
- **Purpose**: Defines configurable loader options for HTTP and filesystem behavior.
- **Important symbols/config**:
  - `Option func(*options)` pattern.
  - HTTP options: `WithTimeout` (default 30s), `WithBasicAuth`, `WithCustomHeaders`, `WithHTTPClient`.
  - FS option: `WithFS` supporting any `fs.FS`, optimized for `fs.ReadFileFS`.
  - `optionsWithDefaults` sets `http.DefaultClient` + default timeout.
- **Dependencies**: `net/http`, `time`, `io/fs`, `os`.
- **Integration role**: Injects transport/auth/header/filesystem configuration into core loader logic.
- **Risks**:
  - `WithCustomHeaders` merges into existing map; repeated calls accumulate state (intentional but easy to overlook).
  - Passing custom HTTP client can bypass desired defaults if caller misconfigures timeouts/transport.
- **Study notes**: Option composition order matters when multiple setters target same field; last write wins except header map merge.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/loading/yaml.go`
- **Purpose**: YAML-specific helpers for detection, parse, and YAML→JSON conversion.
- **Important symbols/config**:
  - `YAMLMatcher` accepts `.yaml`/`.yml`.
  - `YAMLData` loads bytes then parses via `yamlutils.BytesToYAMLDoc`.
  - `YAMLDoc` converts parsed YAML to JSON via `yamlutils.YAMLToJSON`.
- **Dependencies**: Internal loader + `github.com/go-openapi/swag/yamlutils`, `encoding/json`.
- **Integration role**: Bridges YAML sources into JSON-oriented downstream flows (common in OpenAPI tooling).
- **Risks**:
  - YAML parsing/coercion semantics come from `yamlutils`; type normalization surprises may appear during YAML→JSON conversion.
  - No schema validation at this layer.
- **Study notes**: For behavior debugging, inspect `yamlutils` conversion rules (maps, numbers, anchors/aliases handling) since this file is mostly orchestration.

