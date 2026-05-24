# Research: sources/virtualization-containers/moby/vendor/google.golang.org/api/googleapi/googleapi.go

Source group: `group-034369-663b6658d23f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/api/googleapi/googleapi.go`

**Purpose**
- Core shared runtime utilities for Google API Go clients: HTTP error normalization, JSON body helpers, media upload options, URL/template expansion, partial-response fields, and generic call options.

**Important symbols / configuration**
- `ServerResponse`: embedded metadata (`HTTPStatusCode`, `Header`) for successful API responses.
- Versioning and upload constants:
  - `Version`, `UserAgent`
  - `DefaultUploadChunkSize` (16 MiB), `MinUploadChunkSize` (256 KiB)
- Error model:
  - `Error` (`Code`, `Message`, `Details`, `Body`, `Header`, `Errors`, wrapped `err`)
  - `ErrorItem` (`Reason`, `Message`)
  - `CheckResponse`, `CheckResponseWithBody`, `CheckMediaResponse`, `IsNotModified`
- JSON marshaling modes:
  - `MarshalStyle`, `WithDataWrapper`, `WithoutDataWrapper`
  - `JSONBuffer` / `JSONReader` for optional `{"data": ...}` wrapping
- Media upload option system:
  - `MediaOption` + `ProcessMediaOptions`
  - `ContentType`, `ChunkSize` (rounded up to `MinUploadChunkSize`), `ChunkTransferTimeout`, `ChunkRetryDeadline`, `EnableAutoChecksum`
  - `MediaOptions` struct stores resolved upload behavior
- URL helpers:
  - `ResolveRelative` (panic-on-parse-failure; unescapes `{}`, `*`)
  - `Expand` (URI template expansion via `RawPath`/`Path`)
- Response-body handling:
  - `CloseBody` drains a few bytes before close to improve connection reuse.
- Variant/partial response utilities:
  - `VariantType`, `ConvertVariant`
  - `Field`, `CombineFields`
- Cross-API request options:
  - `CallOption`, `MultiCallOption`
  - `QuotaUser`, `UserIP`, `Trace`, `QueryParameter`

**Dependencies**
- Standard libs: `net/http`, `net/url`, `encoding/json`, `io`, `time`, etc.
- External internal dep: `google.golang.org/api/internal/third_party/uritemplates` for URI-template expansion.

**Integration role**
- Acts as shared infrastructure used by generated Google API client code in this vendored tree.
- Centralizes behavior that needs consistency across many services: request option encoding, upload chunk policy, and HTTP error parsing.

**Risks / sharp edges**
- `ResolveRelative` panics on parse failure; unsafe for untrusted inputs.
- `CheckResponse` consumes `res.Body`; callers must not expect to reread it unless they buffered separately.
- `ChunkSize` silently rounds up; caller-requested exact size may not be honored.
- `CloseBody` reads from body before close; unusual readers could behave unexpectedly.
- Error parsing assumes Google-style JSON shapes; non-JSON or alternate structures fall back to raw body text.

**Study notes**
- Follow `Error.Wrap`/`Unwrap` usage in generated code to understand modern wrapped API errors.
- Trace where `ProcessMediaOptions` is invoked in upload call paths to map retry/timeout/checksum behavior.
- Compare `CallOption` vs `MultiCallOption` handling in request builders to see parameter serialization order/overrides.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/api/googleapi/types.go`

**Purpose**
- Type adapters and pointer helpers for JSON interoperability with Google APIs, especially numeric fields encoded as quoted strings.

**Important symbols / configuration**
- Quoted numeric slice types with custom JSON behavior:
  - `Int64s`, `Int32s`, `Uint64s`, `Uint32s`, `Float64s`
  - `UnmarshalJSON` expects JSON string arrays and parses element-wise.
  - `MarshalJSON` emits quoted numbers using shared `quotedList`.
- `RawMessage`:
  - Similar intent to `json.RawMessage`, but with custom marshal/unmarshal behavior and nil-pointer guard in `UnmarshalJSON`.
- Optional-field pointer helpers:
  - `Bool`, `Int32`, `Int64`, `Float64`, `Uint32`, `Uint64`, `String`

**Dependencies**
- Standard libs only: `encoding/json`, `strconv`, `errors`.

**Integration role**
- Supports generated structs that must preserve API wire formats (notably string-encoded numeric arrays).
- Pointer helper funcs reduce boilerplate when setting optional request fields in client code.

**Risks / sharp edges**
- `UnmarshalJSON` for numeric slice types fails hard if JSON contains unquoted numbers or malformed strings.
- Float formatting uses `'g'` with `-1`; textual representation may vary but remains valid JSON string numeric text.
- `RawMessage.MarshalJSON` returns raw bytes directly; invalid JSON payloads can propagate if callers misuse it.

**Study notes**
- Check generated model fields to see where these slice aliases are used; behavior is schema-driven.
- Validate expectations in tests around quoted numeric arrays, since strict parsing can surface compatibility issues quickly.

