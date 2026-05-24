# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go

Source group: `group-037716-5fe27f362e20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/compressor.go`
- **Purpose:** Maintains/query compressor names known to gRPC internals.
- **Important symbols/config:** `RegisteredCompressorNames []string` (package-global registry view), `IsCompressorNameRegistered(name)`, `RegisteredCompressors()` (comma-joined header-friendly list).
- **Dependencies:** Standard library `strings`.
- **Integration role:** Likely used by transport/header logic to validate or advertise supported compression algorithms.
- **Risks:** Global slice is mutable and unsynchronized; concurrent writes/reads would race. Membership check is O(n), fine for short lists but not scalable.
- **Study notes:** Track where `RegisteredCompressorNames` is populated; this file only reads/serializes, not lifecycle-managing registration.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go`
- **Purpose:** Encodes Go `time.Duration` into gRPC `grpc-timeout` wire format.
- **Important symbols/config:** `maxTimeoutValue = 99999999` (8-digit protocol cap), `div(d,r)` (round-up integer division), `EncodeDuration(t)` selecting units `n/u/m/S/M/H`.
- **Dependencies:** `strconv`, `time`.
- **Integration role:** Converts deadlines/timeouts to HTTP/2 request metadata according to gRPC protocol expectations.
- **Risks:** Intentional “simplistic” encoding may be bandwidth-suboptimal; always rounds up so timeout sent can exceed requested by <1 unit. Very large durations rely on hour fallback.
- **Study notes:** Unit-selection priority is smallest-to-largest unit while respecting 8-digit cap; `t<=0` maps to `"0n"`.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/grpcutil.go`
- **Purpose:** Package anchor/documentation file for `grpcutil`.
- **Important symbols/config:** No runtime symbols; package comment declares scope: shared internal gRPC utilities.
- **Dependencies:** None.
- **Integration role:** Organizes multiple helper files under one internal package.
- **Risks:** None in logic; only maintenance risk is utility sprawl without clear ownership boundaries.
- **Study notes:** Use this as package entry point; behavior lives in sibling files.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/metadata.go`
- **Purpose:** Attaches and retrieves extra incoming metadata in `context.Context`.
- **Important symbols/config:** Unexported key type `mdExtraKey{}` for collision-safe context keying; `WithExtraMetadata(ctx, md)`; `ExtraMetadata(ctx) (metadata.MD, ok)`.
- **Dependencies:** `context`, `google.golang.org/grpc/metadata`.
- **Integration role:** Side-channel for propagating metadata through internal call paths without changing function signatures.
- **Risks:** Returned `metadata.MD` must be treated read-only; mutation can cause data races/aliasing bugs.
- **Study notes:** Because key type is unexported and zero-sized, only this package can set/read this specific context value.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/method.go`
- **Purpose:** Parses RPC method paths and handles gRPC content-type/subtype parsing/building.
- **Important symbols/config:** `ParseMethod("/service/method")`; `baseContentType = "application/grpc"`; `ContentSubtype(contentType)` validator/extractor; `ContentType(subtype)` constructor.
- **Dependencies:** `errors`, `strings`.
- **Integration role:** Supports request routing (`service`, `method`) and protocol header handling (`content-type`) in transport/server logic.
- **Risks:** Assumes lowercase `contentType`/`contentSubtype`; callers must normalize. `ParseMethod` uses last slash, so extra slashes in service segment are accepted by design.
- **Study notes:** `ContentSubtype` accepts `application/grpc+` and `application/grpc;` as valid with empty subtype, matching prior gRPC behavior comments.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcutil/regex.go`
- **Purpose:** Checks full-string regex match semantics.
- **Important symbols/config:** `FullMatchWithRegex(re, text)`; uses `re.Longest()` and compares `FindString(text)` length to input length.
- **Dependencies:** `regexp`.
- **Integration role:** Internal helper when callers want full match without requiring explicit `^...$` anchors in every regex.
- **Risks:** `Regexp.Longest()` mutates regexp matching mode and may affect shared regex behavior if reused elsewhere; potential subtle side effects under shared/global regex use.
- **Study notes:** Empty-string special case calls `MatchString` directly; for non-empty strings, full coverage is inferred by matched substring length.

