# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/errcode/register.go

Source group: `group-033294-84cde2b58dff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [errors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/errcode/errors.go)

- **Purpose**: Defines the core error model for registry API responses: symbolic `ErrorCode`, rich `Error` payloads, and multi-error envelope `Errors` with JSON/text serialization helpers.
- **Important symbols/configuration**:
  - `ErrorCoder` interface: common abstraction to extract `ErrorCode`.
  - `ErrorCode` type: canonical ID carrier; string form comes from descriptor `Value`.
  - `Error` struct: `{code,message,detail}` API error object.
  - `ErrorDescriptor`: metadata (`Value`, message, docs text, HTTP status).
  - `ParseErrorCode`, `WithMessage`, `WithDetail`, `WithArgs`: factory/convenience APIs.
  - `Errors` (`[]error`): mixed container (`ErrorCode`, `Error`, generic `error`) with custom `MarshalJSON`/`UnmarshalJSON`.
- **Dependencies**:
  - Internal global maps (`errorCodeToDescriptors`, `idToDescriptors`) populated in `register.go`.
  - Standard libs: `encoding/json`, `fmt`, `strings`.
- **Integration role**:
  - Acts as serialization boundary type for API handlers and clients.
  - Enables graceful downgrade/upgrade between compact code-only errors and full detail errors during marshal/unmarshal.
- **Risks / edge cases**:
  - `WithArgs` uses `fmt.Sprintf(e.Code.Message(), args...)`; malformed format strings or wrong arg counts can produce unexpected messages.
  - Unknown codes silently map to `ErrorCodeUnknown` in `UnmarshalText`/`ParseErrorCode`, which can hide producer-side schema drift.
  - `Errors` stores `[]error`; heterogeneous runtime types rely on type switches, so custom error types lose structure and become `UNKNOWN` with `detail`.
- **Study notes**:
  - Message source of truth is descriptor; explicit `Error.Message` can override it.
  - `ErrorCode.Error()` intentionally avoids descriptor message formatting and derives a lowercased identifier string.

## [handler.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/errcode/handler.go)

- **Purpose**: HTTP helper `ServeJSON` that writes errors in registry JSON envelope format and sets status code.
- **Important symbols/configuration**:
  - `ServeJSON(w, err)`:
    - Sets `Content-Type: application/json; charset=utf-8`.
    - Determines status from first error’s `ErrorCode().Descriptor().HTTPStatusCode` when possible.
    - Wraps single `ErrorCoder` or generic `error` into `Errors` envelope.
    - Defaults status to `500` when unresolved.
- **Dependencies**:
  - `net/http`, `encoding/json`.
  - `ErrorCoder`, `Errors` from `errors.go`.
- **Integration role**:
  - Central response path for API endpoints to normalize error wire format.
- **Risks / edge cases**:
  - For `Errors`, only index `0` drives HTTP status; mixed-status batches collapse to first error semantics.
  - Empty `Errors` yields default `500` with possibly empty body envelope.
  - If JSON encoding fails, headers/status already sent; caller only gets returned encode error.
- **Study notes**:
  - This function is transport-focused; semantic mapping must be done before call by choosing appropriate `ErrorCode`.

## [register.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/api/errcode/register.go)

- **Purpose**: Global registry for error descriptors/codes, including built-in common API errors.
- **Important symbols/configuration**:
  - Global maps:
    - `errorCodeToDescriptors`
    - `idToDescriptors`
    - `groupToDescriptors`
  - Built-ins: `ErrorCodeUnknown`, `Unsupported`, `Unauthorized`, `Denied`, `Unavailable`, `TooManyRequests`.
  - `Register(group, descriptor)`:
    - Assigns numeric code from `nextCode` (starts at `1000`).
    - Enforces uniqueness of descriptor `Value` and assigned numeric code via panic.
    - Stores descriptor by group and lookup maps.
  - Query APIs: `GetGroupNames`, `GetErrorCodeGroup`, `GetErrorAllDescriptors`.
- **Dependencies**:
  - `sync.Mutex` for registration lock.
  - `sort` for deterministic descriptor/group ordering.
  - `net/http` for status constants.
- **Integration role**:
  - Backbone metadata source for code/string/status translation used by `errors.go` and response handling.
- **Risks / edge cases**:
  - Registration mutates package-global state; test isolation and init-order sensitivity can occur.
  - Duplicate `Value`/code causes panic (fail-fast but can crash process at init time).
  - `GetErrorCodeGroup` sorts in place on underlying slice from map; callers get shared backing data semantics.
- **Study notes**:
  - Numeric codes are intentionally opaque/internal; `Value` string is the external stable identifier.
  - Grouping supports documentation/export scenarios, not runtime dispatch.

