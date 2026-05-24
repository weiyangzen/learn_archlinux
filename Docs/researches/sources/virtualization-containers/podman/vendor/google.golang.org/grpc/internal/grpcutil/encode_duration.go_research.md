# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go

Source group: `group-035960-95f3ec1d9a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/compressor.go

- **Purpose:** Tracks and exposes gRPC compressor names registered elsewhere in process state.
- **Important symbols/configuration:** `RegisteredCompressorNames []string` (package-global registry snapshot), `IsCompressorNameRegistered(name)`, `RegisteredCompressors()` (comma-joined list).
- **Dependencies:** Standard library `strings`.
- **Integration role:** Utility helpers likely used by transport/encoding paths when validating or reporting compression capabilities.
- **Risks:** Global slice has no synchronization here; concurrent mutation/reads could race if callers do not coordinate. Membership check is O(n).
- **Study notes:** This file does not perform registration itself; search for writers to `RegisteredCompressorNames` to understand lifecycle/thread-safety guarantees.

## sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/encode_duration.go

- **Purpose:** Encodes Go `time.Duration` into gRPC `grpc-timeout` header wire format.
- **Important symbols/configuration:** `maxTimeoutValue = 99999999` enforces 8-digit limit; `div(d,r)` rounds up; `EncodeDuration(t)` chooses smallest unit fitting the limit in order `n,u,m,S,M,H`.
- **Dependencies:** Standard library `strconv`, `time`.
- **Integration role:** Used when outbound RPC deadlines/timeouts are serialized into HTTP/2 metadata.
- **Risks:** Intentional rounding up can extend effective timeout slightly; TODO notes suboptimal bandwidth efficiency; very large durations fall back to hours with potential loss of precision.
- **Study notes:** Unit ordering is key behavior; negative/zero durations normalize to `"0n"`.

## sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/grpcutil.go

- **Purpose:** Package doc anchor for `grpcutil`.
- **Important symbols/configuration:** No executable symbols; declares package-level intent (“utility functions used across gRPC codebase”).
- **Dependencies:** None.
- **Integration role:** Organizes miscellaneous internal helpers under one package.
- **Risks:** None in this file.
- **Study notes:** Real behavior lives in sibling files; this is structural/documentation-only.

## sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/metadata.go

- **Purpose:** Attaches and retrieves extra incoming metadata via `context.Context`.
- **Important symbols/configuration:** Unexported key type `mdExtraKey{}`; `WithExtraMetadata(ctx, md)`; `ExtraMetadata(ctx) (metadata.MD, ok)`.
- **Dependencies:** `context`, `google.golang.org/grpc/metadata`.
- **Integration role:** Internal channel for carrying metadata through call stacks without colliding with other context keys.
- **Risks:** Returned `metadata.MD` is shared and documented as read-only; mutation can cause data races.
- **Study notes:** Typed unexported key pattern prevents cross-package key collisions; callers should clone before modifying.

## sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/method.go

- **Purpose:** Parses RPC method paths and handles gRPC content-type/subtype utilities.
- **Important symbols/configuration:** `ParseMethod("/service/method")`; `baseContentType = "application/grpc"`; `ContentSubtype(contentType)` validator/parser; `ContentType(contentSubtype)` builder.
- **Dependencies:** `errors`, `strings`.
- **Integration role:** Core protocol string handling for method routing and HTTP content-type negotiation.
- **Risks:** Assumes lowercase `contentType`/`contentSubtype`; `ParseMethod` uses last slash (service may include slashes); accepts `application/grpc+` and `application/grpc;` as valid with empty subtype.
- **Study notes:** `ContentSubtype` validity is prefix + delimiter based, not full MIME parse; verify callers normalize case before invoking.

## sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/grpcutil/regex.go

- **Purpose:** Provides “full-string match” helper around Go regex API.
- **Important symbols/configuration:** `FullMatchWithRegex(re, text)`; empty-text fast path; uses `re.Longest()` then `FindString(text)` and length equality.
- **Dependencies:** `regexp`.
- **Integration role:** Convenience for internal match sites needing full coverage without manually anchoring patterns.
- **Risks:** `re.Longest()` mutates regexp matching mode and affects subsequent uses of the same `*Regexp`; this can create subtle shared-state behavior if regex objects are reused concurrently or across call sites.
- **Study notes:** Full-match semantics are implemented via longest substring length comparison, not explicit `^...$` anchoring.

