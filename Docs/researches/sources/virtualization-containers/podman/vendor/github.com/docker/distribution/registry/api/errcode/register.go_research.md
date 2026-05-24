# Research: sources/virtualization-containers/podman/vendor/github.com/docker/distribution/registry/api/errcode/register.go

Source group: `group-035224-f8a9ae00b865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/distribution/registry/api/errcode/errors.go`

**Purpose**
Defines the core error model for Docker Distribution API-style errors: typed error codes, rich error payloads, and multi-error envelopes with JSON/text serialization helpers.

**Important symbols/configuration**
- `type ErrorCode int`: canonical internal identifier; string form comes from registered descriptors.
- `type Error struct { Code, Message, Detail }`: structured API error payload unit.
- `type ErrorDescriptor`: metadata for each code (`Value`, `Message`, `Description`, `HTTPStatusCode`).
- `type Errors []error`: envelope type used for API responses and marshaling.
- `ParseErrorCode`, `MarshalText`/`UnmarshalText`: string ↔ code mapping via descriptor registries.
- `WithMessage`, `WithDetail`, `WithArgs`: immutable-style constructors for customized errors.

**Dependencies**
- Stdlib only: `encoding/json`, `fmt`, `strings`.
- Relies on package-level registries (`idToDescriptors`, `errorCodeToDescriptors`) populated in `register.go`.

**Integration role**
- Normalizes mixed error inputs (`ErrorCode`, `Error`, generic `error`) into wire-safe JSON.
- Preserves API compatibility by always emitting code/message/detail shape under `"errors"`.
- Bridges runtime errors and protocol errors while keeping HTTP concerns separate.

**Risks**
- `WithArgs` uses `fmt.Sprintf` with descriptor messages; format/arg mismatch can yield malformed messages.
- `Errors.MarshalJSON` converts unknown error types to `ErrorCodeUnknown` with raw detail; detail shape may be unstable for clients.
- `UnmarshalJSON` may downcast `Error` to `ErrorCode` when message/detail are “default”, which can lose explicit message intent.

**Study notes**
- `ErrorCode.Error()` intentionally avoids `Message()` to prevent unformatted template issues.
- Unknown code fallback is consistent across parsing/unmarshal (`ErrorCodeUnknown`).
- `Errors` is both container and `error`, enabling direct propagation in Go error flows.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/distribution/registry/api/errcode/handler.go`

**Purpose**
Provides HTTP response helper to emit errors in JSON envelope format with status derived from error codes.

**Important symbols/configuration**
- `ServeJSON(w http.ResponseWriter, err error) error`:
  - Sets `Content-Type: application/json; charset=utf-8`.
  - Derives status code from first error’s `ErrorCode` for `Errors`, or from single `ErrorCoder`.
  - Wraps non-enveloped errors into `Errors{err}`.
  - Defaults to `500` if status cannot be resolved.
  - Writes header then JSON-encodes payload.

**Dependencies**
- Stdlib: `encoding/json`, `net/http`.
- Package types/interfaces: `Errors`, `ErrorCoder`.

**Integration role**
- Main API boundary function connecting internal error model to HTTP output.
- Ensures clients consistently receive Docker Registry-style `{ "errors": [...] }` payloads.

**Risks**
- For `Errors`, status comes only from first element; mixed-status lists are flattened to one HTTP code.
- If passed `Errors{}` (empty), it falls back to `500` and encodes empty envelope semantics.
- Encoder errors (write failures) are returned but status/header may already be committed.

**Study notes**
- This function intentionally prioritizes protocol consistency over preserving arbitrary Go error shapes.
- Upstream callers should order `Errors` so primary/most relevant error is first.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/distribution/registry/api/errcode/register.go`

**Purpose**
Implements global registry for error descriptors and declares built-in base error codes used across registry APIs.

**Important symbols/configuration**
- Global maps:
  - `errorCodeToDescriptors map[ErrorCode]ErrorDescriptor`
  - `idToDescriptors map[string]ErrorDescriptor`
  - `groupToDescriptors map[string][]ErrorDescriptor`
- Built-ins registered at init-time:
  - `ErrorCodeUnknown`, `Unsupported`, `Unauthorized`, `Denied`, `Unavailable`, `TooManyRequests`.
- `Register(group string, descriptor ErrorDescriptor) ErrorCode`:
  - Mutex-protected.
  - Assigns sequential numeric code starting at `nextCode = 1000`.
  - Panics on duplicate `Value` or `Code`.
- Query helpers:
  - `GetGroupNames`, `GetErrorCodeGroup`, `GetErrorAllDescriptors`.
  - Sorting via `byValue` on `descriptor.Value`.

**Dependencies**
- Stdlib: `fmt`, `net/http`, `sort`, `sync`.

**Integration role**
- Backbone for all `ErrorCode` ↔ descriptor resolution used by `errors.go` and HTTP handling.
- Grouping supports documentation/discovery of API error catalogs.

**Risks**
- `Register` panics on duplicate registration; unsafe dynamic/plugin registration can crash process.
- `GetErrorCodeGroup` sorts the underlying slice from map directly (in-place), which mutates shared state.
- Read paths are mostly lock-free; concurrent registration with reads could be race-prone outside init-time assumptions.
- Numeric `ErrorCode` values are non-stable implementation detail (correctly hidden), so external persistence must use string `Value`.

**Study notes**
- String `Value` is the true wire identity; integer codes are internal allocation artifacts.
- Group-based organization is metadata-only; runtime matching uses `idToDescriptors`/`errorCodeToDescriptors`.
- Built-in status mappings align directly to HTTP semantics and drive `ServeJSON` behavior.

