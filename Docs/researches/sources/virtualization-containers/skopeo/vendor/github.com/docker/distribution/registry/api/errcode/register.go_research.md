# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/errcode/register.go

Source group: `group-037290-d6e97a8f9023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/errcode/errors.go`

**Purpose**
Defines the core error model for Docker Distribution API errors: typed codes (`ErrorCode`), rich errors (`Error`), and multi-error envelopes (`Errors`) with JSON/text serialization behavior.

**Important symbols / configuration**
- `type ErrorCoder interface { ErrorCode() ErrorCode }`: common contract used across code paths.
- `type ErrorCode int`: canonical internal code; string identity comes from descriptor lookup.
- `ErrorCode` methods:
  - `Descriptor()`, `String()`, `Message()`: map code -> metadata (`ErrorDescriptor`).
  - `MarshalText` / `UnmarshalText`: text-wire representation uses descriptor `Value`.
  - `WithMessage`, `WithDetail`, `WithArgs`: builders for `Error`.
- `type Error struct { Code, Message, Detail }`: API-facing single error payload.
  - `WithArgs` formats message from `Code.Message()` template.
- `type Errors []error`: aggregate error type with:
  - `MarshalJSON`: normalizes mixed `error` values into `{"errors":[...]}`.
  - `UnmarshalJSON`: compacts back to `ErrorCode` when detail/message are default.

**Dependencies**
- `encoding/json` for API envelope marshal/unmarshal.
- `fmt` for message formatting.
- `strings` for fallback human-readable `ErrorCode.Error()`.
- Relies on global descriptor registries (`errorCodeToDescriptors`, `idToDescriptors`) populated in `register.go`.

**Integration role**
- Acts as the canonical conversion layer between internal errors and registry API error JSON.
- Enables handlers to return either simple code-only errors or richer structured errors without changing response schema.

**Risks / edge cases**
- `WithArgs` uses `fmt.Sprintf` with message templates; bad format strings/arg mismatch can produce undesirable output.
- `Errors` stores `[]error` (interface) and downcasts during marshal; unknown error types become `ErrorCodeUnknown` with detail payload.
- `Get` behavior for unknown text/code silently maps to `ErrorCodeUnknown`, which may hide classification issues.
- `ErrorCode.Error()` is derived from descriptor value formatting, not `Message`.

**Study notes**
- Distinguish `String()` (`Value`, machine ID) vs `Message()` (human text) vs `Error()` (fallback formatted phrase).
- JSON compaction in `UnmarshalJSON` is intentional to reduce verbosity for code-only cases.


## `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/errcode/handler.go`

**Purpose**
Provides HTTP response helper `ServeJSON` to emit errors in the registry API JSON envelope and set status code from error descriptors.

**Important symbols / configuration**
- `ServeJSON(w http.ResponseWriter, err error) error`:
  - Sets `Content-Type: application/json; charset=utf-8`.
  - Determines status from first error when `Errors`, or directly from `ErrorCoder`.
  - Wraps single/unknown errors into `Errors{...}` envelope.
  - Defaults status to `500` if no descriptor-derived code is found.
  - Writes status then JSON body via `json.NewEncoder(w).Encode(err)`.

**Dependencies**
- `net/http` for response writer and status constants.
- `encoding/json` for body encoding.
- Depends on `ErrorCoder` and `Errors` semantics from `errors.go`.

**Integration role**
- Central bridge from application error returns to wire-level HTTP error responses compatible with Docker Registry error schema.

**Risks / edge cases**
- For `Errors`, status is inferred only from `errs[0]`; mixed-code collections may surface non-representative status.
- Empty `Errors` yields fallback `500` and empty/default JSON encoding behavior.
- If encoding fails after headers written, caller only gets returned encode error; status/body may already be partially committed.

**Study notes**
- Envelope normalization is built-in; callers can pass plain `error`, `ErrorCode`, `Error`, or `Errors`.


## `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/registry/api/errcode/register.go`

**Purpose**
Implements global registration and lookup of error descriptors, including built-in common registry error codes and grouping utilities.

**Important symbols / configuration**
- Global maps:
  - `errorCodeToDescriptors map[ErrorCode]ErrorDescriptor`
  - `idToDescriptors map[string]ErrorDescriptor`
  - `groupToDescriptors map[string][]ErrorDescriptor`
- Built-ins registered at init time via `Register("errcode", ...)`:
  - `ErrorCodeUnknown`, `Unsupported`, `Unauthorized`, `Denied`, `Unavailable`, `TooManyRequests`.
- `nextCode = 1000`: starting numeric ID for assigned codes.
- `registerLock sync.Mutex`: serializes registration.
- `Register(group, descriptor) ErrorCode`:
  - assigns numeric code, enforces unique `Value` and code, updates maps, increments `nextCode`.
- Query helpers:
  - `GetGroupNames()`, `GetErrorCodeGroup(name)`, `GetErrorAllDescriptors()`.
- `byValue` sort adapter sorts descriptors by `Value`.

**Dependencies**
- `net/http` for status constants in default descriptors.
- `sort` for stable ordered outputs.
- `sync` mutex for thread-safe registration.
- `fmt` for panic message formatting.

**Integration role**
- Supplies the canonical metadata used everywhere else (`errors.go`, `handler.go`) for parsing, serialization, and HTTP status mapping.

**Risks / edge cases**
- `Register` panics on duplicate descriptor IDs/codes; runtime-extensible systems must avoid conflicting registrations.
- `GetErrorCodeGroup` sorts the underlying slice in place (shared map-backed slice), potentially affecting concurrent readers.
- Global mutable registries can complicate tests if registration state leaks across test cases.

**Study notes**
- `ErrorCode` numeric values are intentionally non-exported implementation detail; external identity is descriptor `Value`.
- Grouping supports documentation/introspection use cases beyond request handling.

