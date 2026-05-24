# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/codes/code_string.go

Source group: `group-035938-42f381235f33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/codes/code_string.go`

- **Purpose**
  - Provides string renderings for `codes.Code` in two formats:
  - `Code.String()` for Go-facing human-readable names (`Canceled`, `InvalidArgument`, etc.).
  - `canonicalString(Code)` for canonical gRPC token names (`CANCELLED`, `INVALID_ARGUMENT`, etc.).
  - Registers canonical formatter via `init()` by assigning `internal.CanonicalString = canonicalString`.

- **Important symbols/configuration**
  - `func (c Code) String() string`: exhaustive switch over known codes; fallback `Code(<number>)`.
  - `func canonicalString(c Code) string`: exhaustive switch with canonical uppercase/underscore forms; fallback `CODE(<number>)`.
  - `init()` side effect wiring into `google.golang.org/grpc/internal`.

- **Dependencies**
  - `strconv` for numeric fallback formatting.
  - `google.golang.org/grpc/internal` for global hook assignment.

- **Integration role**
  - Central formatting layer used across gRPC status/error serialization and diagnostics.
  - The `internal.CanonicalString` hook allows internal packages to obtain canonical code strings without circular API surface expansion.

- **Risks**
  - Dual switch tables (`String` vs `canonicalString`) must stay synchronized with enum definitions.
  - `init()` global assignment is implicit coupling; behavior depends on package initialization order (normally stable in Go, but still non-local).
  - Unknown code fallback formatting differs (`Code(...)` vs `CODE(...)`), which can matter in text comparisons.

- **Study notes**
  - Canonical spelling is `CANCELLED` (double L) while Go constant is `Canceled` (single L), reflecting gRPC/proto convention.
  - This file is pure mapping logic; no validation of enum ranges happens here.

---

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/codes/codes.go`

- **Purpose**
  - Defines the `Code` enum (`uint32`) and canonical gRPC status code constants (`OK` through `Unauthenticated`).
  - Documents semantics and retry/usage guidance per code.
  - Implements JSON decoding for `Code` with strict validity checks.

- **Important symbols/configuration**
  - `type Code uint32` and constants `OK=0` ... `Unauthenticated=16`, `_maxCode=17`.
  - `var strToCode map[string]Code`: maps JSON string literals (including quotes) like `"UNAVAILABLE"` to codes.
  - `func (c *Code) UnmarshalJSON(b []byte) error`:
  - accepts `null` as no-op,
  - rejects nil receiver,
  - accepts numeric JSON if `< _maxCode`,
  - accepts canonical string tokens via `strToCode`,
  - otherwise returns explicit `invalid code` errors.

- **Dependencies**
  - `fmt` for error construction.
  - `strconv` for numeric parsing.

- **Integration role**
  - Core type contract for gRPC status handling in vendored Podman dependency tree.
  - JSON unmarshaling supports config/state interchange where status codes may appear as numbers or canonical strings.

- **Risks**
  - `_maxCode` and constants must be updated together when new gRPC codes are added; otherwise valid future codes are rejected.
  - `strToCode` keys include quoted JSON tokens (e.g., `` `"OK"` ``), so non-standard casing/spelling inputs fail hard.
  - Strict rejection of unknown codes can create forward-compatibility friction across mixed library versions.

- **Study notes**
  - Map includes `"CANCELLED"` comment-marked `[sic]`, intentionally preserving canonical external spelling.
  - File-level docs clarify framework-generated vs application-generated codes; useful for debugging responsibility boundaries.

