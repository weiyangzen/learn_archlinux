# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/restjson/decoder_util.go

Source group: `group-032968-e8e1485d2a44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/restjson/decoder_util.go`

### Purpose
Utility helpers for REST-JSON error decoding in AWS SDK v2 vendored code:
- Extract error code/type/message from JSON response bodies.
- Normalize/sanitize error code formats.
- Build a `smithy.GenericAPIError` from decoded payload content.

### Important Symbols / Behavior
- `GetErrorInfo(decoder *json.Decoder) (errorType, message string, err error)`
  - Decodes into a local struct with `Code`, `__type`, and `Message`.
  - Treats `io.EOF` as non-fatal (returns empty fields, `nil` error).
  - Error type precedence: `Code` first, then `__type`.
  - Applies `SanitizeErrorCode` when non-empty.
- `SanitizeErrorCode(errorCode string) string`
  - If `:` exists, keeps substring before first `:`.
  - If `#` exists, keeps substring after first `#`.
  - Both rules can apply sequentially.
- `GetSmithyGenericAPIError(decoder, errorCode)`
  - Calls `GetErrorInfo`.
  - Uses provided `errorCode` override when non-empty; otherwise decoded/sanitized type.
  - Returns `*smithy.GenericAPIError`.

### Dependencies
- Stdlib: `encoding/json`, `io`, `strings`.
- External: `github.com/aws/smithy-go` (`GenericAPIError`).

### Integration Role
- Sits in REST-JSON protocol layer to translate wire-level error payloads into SDK-consumable error objects.
- Supports mixed AWS error field conventions (`Code` vs `__type`) and canonicalizes code values for downstream matching/handling.

### Risks / Edge Cases
- Decoder consumes JSON stream once; callers must pass appropriate body decoder state.
- Only `Message` (capital M) is captured; alternative field names (e.g., lowercase) are not handled here.
- `io.EOF` suppression may hide unexpectedly empty error bodies (intentional tolerance, but less strict validation).
- Sanitization order (`:` then `#`) affects results for compound forms.

### Study Notes
- This file is focused and protocol-specific; useful to trace alongside REST-JSON deserializer/error handling call sites.
- Key contract to remember: explicit `errorCode` argument in `GetSmithyGenericAPIError` overrides decoded type.

