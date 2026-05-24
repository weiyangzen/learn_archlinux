# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go

Source group: `group-029228-189d36fd14f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/compressor.go`
- **Purpose:** Maintains a simple package-level registry view of known compressor names and exposes lookup/serialization helpers.
- **Important symbols/configuration:**
  - `RegisteredCompressorNames []string`: global list (mutable, package scope).
  - `IsCompressorNameRegistered(name string) bool`: linear membership check.
  - `RegisteredCompressors() string`: comma-joined list for headers/logging/debug output.
- **Dependencies:** Go stdlib `strings`.
- **Integration role:** Supports gRPC transport/negotiation paths that need to validate or advertise available compressors.
- **Risks:** Global slice has no synchronization in this file; concurrent mutation/read elsewhere could race. Lookup is O(n), acceptable for small registries.
- **Study notes:** This file is intentionally minimal; actual population of `RegisteredCompressorNames` happens in other gRPC internals.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go`
- **Purpose:** Encodes `time.Duration` into gRPC `grpc-timeout` header wire format.
- **Important symbols/configuration:**
  - `maxTimeoutValue = 100000000 - 1`: enforces 8-digit timeout value limit.
  - `div(d, r time.Duration) int64`: integer division with round-up, overflow-safer than `(d+r-1)/r`.
  - `EncodeDuration(t time.Duration) string`: chooses smallest unit (`n`,`u`,`m`,`S`,`M`,`H`) fitting max value.
- **Dependencies:** Go stdlib `strconv`, `time`.
- **Integration role:** Used when outbound requests attach timeout metadata compatible with gRPC HTTP/2 protocol.
- **Risks:** Comment notes non-optimal bandwidth strategy; may not choose shortest textual representation globally. Non-positive durations collapse to `"0n"` (semantic edge case to understand in callers).
- **Study notes:** Unit selection prioritizes precision first, then escalates units only when value exceeds max bound.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/grpcutil.go`
- **Purpose:** Package marker/documentation file for `grpcutil`.
- **Important symbols/configuration:** No runtime symbols; only package doc comment.
- **Dependencies:** None.
- **Integration role:** Establishes package-level intent: shared utility functions across gRPC codebase.
- **Risks:** None directly.
- **Study notes:** Useful as entry point when mapping responsibilities of nearby utility files.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/metadata.go`
- **Purpose:** Adds/retrieves extra incoming metadata on `context.Context`.
- **Important symbols/configuration:**
  - `type mdExtraKey struct{}`: unexported key type prevents key collisions.
  - `WithExtraMetadata(ctx, md)`: stores `metadata.MD` via `context.WithValue`.
  - `ExtraMetadata(ctx) (metadata.MD, bool)`: typed retrieval.
- **Dependencies:** `context`, `google.golang.org/grpc/metadata`.
- **Integration role:** Internal side-channel for passing metadata through call handling stack where direct API fields are unavailable.
- **Risks:** Retrieved `metadata.MD` must be treated as read-only; mutation can race (explicitly documented).
- **Study notes:** Pattern follows Go context key best practices (private key type, typed accessor functions).

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/method.go`
- **Purpose:** Utilities for parsing RPC method paths and handling gRPC content-type/subtype rules.
- **Important symbols/configuration:**
  - `ParseMethod("/service/method")`: validates leading slash, splits at last `/`.
  - `baseContentType = "application/grpc"`.
  - `ContentSubtype(contentType) (string, bool)`: validates prefix and extracts subtype after `+` or `;`.
  - `ContentType(contentSubtype) string`: constructs canonical content type.
- **Dependencies:** `errors`, `strings`.
- **Integration role:** Used in request validation/routing and content negotiation for codec/subtype behavior.
- **Risks:** Assumes lowercase content-type input; callers must normalize first. Accepts `application/grpc+` / `application/grpc;` as valid with empty subtype, which may be surprising.
- **Study notes:** `ParseMethod` uses last slash, so service portion may itself contain `/` segments.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcutil/regex.go`
- **Purpose:** Provides full-string regex match helper.
- **Important symbols/configuration:**
  - `FullMatchWithRegex(re, text) bool`: checks whether regex match spans entire input.
  - Uses `re.Longest()` then `FindString(text)` and length equality.
- **Dependencies:** `regexp`.
- **Integration role:** Internal validation/filtering helper where full-match semantics are required but regex may not be anchored.
- **Risks:** Calling `re.Longest()` mutates regexp matching mode; if shared regexp is reused concurrently in different expectations, behavior coupling is possible.
- **Study notes:** Empty string path uses direct `MatchString` to preserve correct zero-length behavior.

