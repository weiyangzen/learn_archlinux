# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/exported/response_error.go

Source group: `group-032852-e777494c55a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/exported/exported.go`
- **Purpose:** Shared “export bridge” types/utilities used by public `azcore/policy/runtime` APIs while living in an internal package.
- **Important symbols/configuration:** `NopCloser`, `HasStatusCode`, `AccessToken`, `TokenRequestOptions` (`Claims`, `EnableCAE`, `Scopes`, `TenantID`), `TokenCredential`, `DecodeByteArray`, `KeyCredential`/`SASCredential` with atomic-backed `Update`/`Get`.
- **Dependencies:** `context`, `net/http`, `encoding/base64`, `sync/atomic`, `time`, `io`.
- **Integration role:** Central compatibility layer for auth/token abstractions and byte-array encoding behavior used across HTTP pipeline and service clients.
- **Risks:** No validation of empty/invalid key/SAS values; `DecodeByteArray` is strict to known `Base64Encoding` values; CAE flag can cause client retry loops if higher layers don’t handle CAE challenges.
- **Study notes:** Track all call sites of `KeyCredential.Update`/`SASCredential.Update` to confirm runtime credential rotation behavior and thread-safety assumptions.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/exported/pipeline.go`
- **Purpose:** Minimal HTTP pipeline abstraction with policy chaining plus final transport adapter.
- **Important symbols/configuration:** `Policy.Do(*Request)`, `Pipeline{policies}`, `Transporter.Do(*http.Request)`, `transportPolicy`, `NewPipeline()` appending transport as last policy, `Pipeline.Do()` assigning request policy chain then calling `Next()`.
- **Dependencies:** `net/http`, `errors`.
- **Integration role:** Execution backbone: all request mutation/retry/auth/logging policies run before transport sends the raw request.
- **Risks:** `Pipeline.Do(nil)` hard-fails; nil transporter or nil transport response converted to errors; request object mutation (`req.policies`) means request reuse across goroutines is unsafe.
- **Study notes:** Review upstream retry policy behavior that relies on `"received nil response"` to trigger retries.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/exported/request.go`
- **Purpose:** Request wrapper over `*http.Request` adding rewindable body handling, policy progression, and per-operation typed value storage.
- **Important symbols/configuration:** `Base64Encoding` enum, `EncodeByteArray`, `Request` (`req`, `body`, `policies`, `values`), `NewRequest` URL/scheme validation, `NewRequestFromRequest` body normalization to `io.ReadSeekCloser`, `Next`, `SetOperationValue`/`OperationValue`, `SetBody`/`RewindBody`, `Clone` vs `WithContext`, `PolicyFunc`.
- **Dependencies:** stdlib HTTP/IO/reflect/base64/strconv plus internal `shared` header constants.
- **Integration role:** Core request state machine used by all pipeline policies; enforces seekable body semantics needed for retries.
- **Risks:** `SetBody` and `GetBody` reuse one seekable stream instance (not independent readers), so concurrent use/retries can race; operation values are keyed by concrete type (collisions/overwrites by same type); body must support `Seek` or setup fails.
- **Study notes:** Inspect retry and logging policies to verify expectations around `RewindBody`, `GetBody`, and `Clone` body-sharing semantics.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/exported/response_error.go`
- **Purpose:** Normalize non-success HTTP responses into rich `ResponseError` with extracted service error code and formatted message.
- **Important symbols/configuration:** `NewResponseError`, `NewResponseErrorWithErrorCode`, JSON/XML error-code extractors, `ResponseError` fields (`ErrorCode`, `StatusCode`, `RawResponse`, cached `errMsg`), custom `MarshalJSON`/`UnmarshalJSON`.
- **Dependencies:** `encoding/json`, `regexp`, `bytes`, `net/http`, internal `log`, `shared`, and `sdk/internal/exported.Payload` for cached body access.
- **Integration role:** Standard error object for azcore callers; provides consistent diagnostics and logging event (`EventResponseError`).
- **Risks:** XML extractor regex is narrow (`\w+`) and may miss valid codes containing non-word chars; `Error()` caches mutable `errMsg` without synchronization; full body inclusion in message/log path may expose sensitive payloads if upstream logging policy is permissive.
- **Study notes:** Validate how `exported.Payload` caches/restores body streams and whether logging configuration redacts secrets before `ResponseError.Error()` is emitted.

