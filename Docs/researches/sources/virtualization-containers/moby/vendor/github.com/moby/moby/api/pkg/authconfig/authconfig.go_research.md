# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/pkg/authconfig/authconfig.go

Source group: `group-033726-84d8ed80b8d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/pkg/authconfig/authconfig.go`

**Purpose**
- Provides encode/decode helpers for Docker/Moby registry auth payloads used in `X-Registry-Auth`.
- Normalizes auth parsing behavior for both current header-based flow and legacy JSON-body flow.
- Emphasizes compatibility: decode paths return an empty `AuthConfig` even on error.

**Important Symbols / Behavior**
- `Encode(authConfig registry.AuthConfig) (string, error)`
  - JSON-marshals `AuthConfig`, then base64url-encodes it (`base64.URLEncoding`, RFC4648 §5).
  - Returns `errInvalidParameter` on marshal failure.
- `Decode(authEncoded string) (*registry.AuthConfig, error)`
  - `""` -> empty config, no error.
  - Base64url decode failure:
    - `base64.CorruptInputError` mapped to stable message.
    - Other decode errors wrapped similarly.
  - Special-cases decoded `"{}"` -> empty config, no error.
  - Otherwise delegates to `decode(io.Reader)`.
- `DecodeRequestBody(r io.ReadCloser) (*registry.AuthConfig, error)`
  - Legacy compatibility path for JSON in request body.
- `decode(r io.Reader)`
  - Decodes one JSON object into `registry.AuthConfig`.
  - Rejects trailing additional JSON docs via `dec.More()`.
- Error helpers:
  - `invalid(err)` wraps as `errInvalidParameter` with prefix `invalid X-Registry-Auth header: ...`.
  - `errInvalidParameter` implements `InvalidParameter()`, plus `Cause()` and `Unwrap()`.

**Dependencies**
- Stdlib: `bytes`, `encoding/base64`, `encoding/json`, `errors`, `fmt`, `io`.
- Internal type: `github.com/moby/moby/api/types/registry.AuthConfig`.

**Integration Role**
- Sits at API boundary for registry authentication transport format.
- Lets handlers/callers consistently parse auth regardless of client age/API version.
- Provides structured invalid-parameter errors that upper layers can classify as client input errors.

**Risks / Edge Cases**
- `DecodeRequestBody` does not close `io.ReadCloser`; caller must manage lifecycle.
- Compatibility choice (return empty config + error) can be misused if callers ignore errors in contexts that require auth.
- `dec.More()` enforces single-document JSON; strictness may reject malformed-but-previously-tolerated payloads.
- FIXME note in `Encode` indicates unresolved behavior around empty config handling in old daemon/registry paths.

**Study Notes**
- Compare with API handlers using this package to see when decode errors are ignored vs enforced.
- Verify how `InvalidParameter()` is consumed in error-to-HTTP mapping.
- Check whether base64url padding expectations match all clients (uses `URLEncoding`, not raw variant).


