# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go

Source group: `group-034445-0c5d5ba90688`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/compressor.go`
- Purpose: Maintains and queries a package-level list of registered gRPC compressor names.
- Important symbols/config:
  - `var RegisteredCompressorNames []string`: global registry snapshot (names only).
  - `IsCompressorNameRegistered(name string) bool`: linear scan membership check.
  - `RegisteredCompressors() string`: comma-joined list for reporting/logging/header text.
- Dependencies: Go stdlib `strings`.
- Integration role: Shared internal utility used by other gRPC internals when validating or exposing available compression codecs.
- Risks:
  - Global mutable slice has no synchronization here; concurrent writes/reads must be controlled by callers.
  - Membership check is O(n), fine for small registries but not ideal for large dynamic sets.
- Study notes: This file is intentionally minimal and assumes registration lifecycle/control happens elsewhere.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go`
- Purpose: Encodes `time.Duration` into the wire format expected by gRPC `grpc-timeout` header.
- Important symbols/config:
  - `const maxTimeoutValue = 100000000 - 1`: max 8-digit timeout field limit.
  - `div(d, r time.Duration) int64`: integer division with round-up, overflow-safer than `(d+r-1)/r`.
  - `EncodeDuration(t time.Duration) string`: picks smallest unit (`n`,`u`,`m`,`S`,`M`,`H`) that fits max value.
- Dependencies: Go stdlib `strconv`, `time`.
- Integration role: Core formatting bridge between internal timeout handling and HTTP/2 gRPC protocol header requirements.
- Risks:
  - For very large durations, fallback hour conversion may still create huge values (though intentionally avoids `maxTimeoutValue*time.Hour` overflow issue).
  - Comment notes algorithm is not bandwidth-efficient; representation may be longer than optimal in some cases.
- Study notes: Non-positive duration encodes as `"0n"`; precision is rounded up when converting to coarser units to avoid under-timeout behavior.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/grpcutil.go`
- Purpose: Package anchor and documentation file for `grpcutil`.
- Important symbols/config: No executable symbols; only package comment.
- Dependencies: None.
- Integration role: Declares package-level intent: shared utility functions across gRPC codebase.
- Risks: None in code behavior.
- Study notes: Useful as module entry point when navigating vendored gRPC internals.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/metadata.go`
- Purpose: Attaches and retrieves extra incoming metadata via `context.Context`.
- Important symbols/config:
  - `type mdExtraKey struct{}`: unexported context key type to avoid collisions.
  - `WithExtraMetadata(ctx, md) context.Context`: stores `metadata.MD` in context.
  - `ExtraMetadata(ctx) (metadata.MD, bool)`: typed retrieval with presence flag.
- Dependencies:
  - Go stdlib `context`.
  - gRPC package `google.golang.org/grpc/metadata`.
- Integration role: Internal propagation channel for metadata across gRPC call handling paths without changing external APIs.
- Risks:
  - Returned `metadata.MD` should not be mutated directly; code comment warns about races.
  - Context value usage hides data flow; call sites must consistently use these helpers.
- Study notes: Pattern follows Go context key best practice (private key type).

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/method.go`
- Purpose: Utilities for gRPC method-path parsing and content-type/subtype handling.
- Important symbols/config:
  - `ParseMethod(methodName string)`: expects `"/service/method"`, returns service/method or descriptive errors.
  - `const baseContentType = "application/grpc"`.
  - `ContentSubtype(contentType string) (string, bool)`: validates gRPC content-type prefix and extracts subtype after `+` or `;`.
  - `ContentType(contentSubtype string) string`: builds `application/grpc` or `application/grpc+<subtype>`.
- Dependencies: Go stdlib `errors`, `strings`.
- Integration role: Protocol-shape validation/parsing utility used around RPC routing and HTTP/2 metadata handling.
- Risks:
  - `ParseMethod` accepts last `/` split, so extra slashes in service portion are tolerated; correctness depends on upstream validation expectations.
  - `ContentSubtype` assumes lowercase input; callers must normalize beforehand.
  - `ContentSubtype` treats `"application/grpc+"` / `"application/grpc;"` as valid with empty subtype.
- Study notes: Behavior aligns with linked gRPC HTTP/2 protocol conventions and intentionally separates syntactic validity from semantic subtype meaning.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/grpcutil/regex.go`
- Purpose: Performs full-string regex matching using a provided compiled regex.
- Important symbols/config:
  - `FullMatchWithRegex(re *regexp.Regexp, text string) bool`.
  - Uses `re.Longest()` then `FindString(text)` and compares matched length to input length.
- Dependencies: Go stdlib `regexp`.
- Integration role: Internal helper where full-match semantics are needed but regex may not be explicitly anchored.
- Risks:
  - Calls `Longest()` on shared regexp object; this mutates matching mode and may affect other users of the same `*Regexp`.
  - Full-match check is length-based; for complex Unicode/empty-match edge cases, behavior depends on Go regexp engine details.
- Study notes: Empty string path uses `MatchString` directly; non-empty path enforces total coverage by matched substring length.

