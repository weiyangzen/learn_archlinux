# Research: sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/errcode/register.go

Source group: `group-027679-09d0d9bab3d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/errcode/errors.go`

**Purpose**
- Defines the core error model for Docker Distribution API error handling:
  - `ErrorCode` (stable string-facing code, internal int backing)
  - `Error` (code + message + optional detail)
  - `Errors` (multi-error envelope used for JSON API responses)

**Important symbols / configuration**
- `type ErrorCoder interface { ErrorCode() ErrorCode }`: abstraction used across code to extract canonical code.
- `ErrorCode` methods:
  - `String()` returns descriptor `Value` (canonical API token).
  - `Message()` returns default human text from descriptor.
  - `MarshalText`/`UnmarshalText` map to/from string identifiers via registry maps.
  - `WithMessage`, `WithDetail`, `WithArgs` produce immutable-style `Error` values.
- `Error`:
  - `Error()` formats `"code: message"`.
  - `WithArgs` does `fmt.Sprintf` against descriptor message template.
- `Errors`:
  - Implements `error`.
  - Custom `MarshalJSON` always emits envelope `{"errors":[...]}` and normalizes unknown error types to `ErrorCodeUnknown` with detail.
  - `UnmarshalJSON` compacts entries without detail/default message back to plain `ErrorCode`.

**Dependencies**
- Standard library: `encoding/json`, `fmt`, `strings`.
- Internal dependency on descriptor registries: `errorCodeToDescriptors`, `idToDescriptors`, `ErrorCodeUnknown` (from `register.go`).

**Integration role**
- Central data contract for registry API error responses and transport encoding/decoding.
- Enables callers to work with either lightweight `ErrorCode` or richer `Error` while preserving wire format consistency.

**Risks / edge cases**
- Global descriptor maps are read without locking here; assumes registration is effectively init-time and read-mostly.
- `WithArgs` uses `fmt.Sprintf` on descriptor message; mismatched formatting args can yield awkward output.
- Unknown code text silently maps to `ErrorCodeUnknown`, potentially hiding upstream typo/version drift.
- `Errors.UnmarshalJSON` detail handling depends on JSON decode types (`map[string]interface{}`, etc.), so typed detail round-tripping is lossy.

**Study notes**
- Trace descriptor map population in `register.go` to fully understand `ErrorCode.String()/Message()` behavior.
- Verify API compatibility expectations: envelope always `errors[]`, even for single-error cases.

---

### `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/errcode/handler.go`

**Purpose**
- Provides HTTP helper `ServeJSON` to serialize errors in Docker Registry API style and set status code/content type.

**Important symbols / configuration**
- `ServeJSON(w, err)`:
  - Sets `Content-Type: application/json; charset=utf-8`.
  - If `err` is `Errors`, derives HTTP status from first entry if it is `ErrorCoder`.
  - If `err` is `ErrorCoder`, wraps into `Errors{err}` envelope and uses descriptor status.
  - Otherwise wraps unknown errors in `Errors{err}` and defaults status.
  - Fallback status: `500 Internal Server Error`.
  - Writes status then `json.NewEncoder(w).Encode(err)`.

**Dependencies**
- Standard library: `encoding/json`, `net/http`.
- Internal types: `Errors`, `ErrorCoder`.

**Integration role**
- Boundary adapter between internal errors and HTTP response layer.
- Encapsulates status derivation policy and JSON envelope formatting in one place.

**Risks / edge cases**
- For `Errors`, status only inspects first error; mixed-code lists may produce non-representative status.
- Unknown non-`ErrorCoder` errors always become 500 + unknown envelope, losing original semantic status unless mapped beforehand.
- If body encoding fails after `WriteHeader`, partial/empty response risk (standard Go HTTP behavior).

**Study notes**
- Check callers for expectations around multi-error ordering since first error controls status.
- Confirm middleware/logging captures original underlying errors before envelope conversion.

---

### `sources/virtualization-containers/buildah/vendor/github.com/docker/distribution/registry/api/errcode/register.go`

**Purpose**
- Implements global registration and lookup infrastructure for API error descriptors and declares core built-in error codes.

**Important symbols / configuration**
- Global maps:
  - `errorCodeToDescriptors map[ErrorCode]ErrorDescriptor`
  - `idToDescriptors map[string]ErrorDescriptor`
  - `groupToDescriptors map[string][]ErrorDescriptor`
- Built-ins via `Register("errcode", ...)`:
  - `UNKNOWN`, `UNSUPPORTED`, `UNAUTHORIZED`, `DENIED`, `UNAVAILABLE`, `TOOMANYREQUESTS`.
- Code allocation:
  - `nextCode` starts at `1000`; each `Register` assigns incrementing integer code.
  - Guarded by `registerLock sync.Mutex`.
  - Panics on duplicate descriptor `Value` or duplicate numeric code.
- Query helpers:
  - `GetGroupNames()` sorted names.
  - `GetErrorCodeGroup(name)` sorted by descriptor `Value`.
  - `GetErrorAllDescriptors()` flattened + sorted.

**Dependencies**
- Standard library: `fmt`, `net/http`, `sort`, `sync`.

**Integration role**
- Authoritative catalog backing all conversions in `errors.go` (`String`, `Message`, parsing, marshal/unmarshal).
- Grouping supports documentation/discovery of registered API errors.

**Risks / edge cases**
- Registration panics on conflicts: safe for init-time programming errors, unsafe if misused dynamically.
- `GetErrorCodeGroup` sorts slice returned from map in place; mutates stored group ordering globally.
- Read paths in query functions/maps are unlocked; concurrent runtime registration + reads could race.
- Numeric `ErrorCode` stability is not guaranteed externally; string `Value` is the wire contract.

**Study notes**
- Treat `ErrorDescriptor.Value` as API-stable identifier; int code is internal-only.
- Review where non-core packages call `Register` to map full error universe and assess collision discipline.

