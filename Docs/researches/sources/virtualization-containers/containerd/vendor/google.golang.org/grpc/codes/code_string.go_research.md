# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/codes/code_string.go

Source group: `group-029203-fbc3b5fb9fbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/codes/code_string.go`

**Purpose**
- Implements string rendering for `codes.Code` in two forms:
  - `Code.String()` for Go-facing readable names (`Canceled`, `InvalidArgument`, etc.).
  - `canonicalString(Code)` for canonical gRPC token names (`CANCELLED`, `INVALID_ARGUMENT`, etc.).
- Wires canonical formatter into internal gRPC package via `init()` assignment.

**Important Symbols / Configuration**
- `func init()`: sets `internal.CanonicalString = canonicalString`.
- `func (c Code) String() string`: switch over known enum values; fallback is numeric wrapper `Code(<n>)`.
- `func canonicalString(c Code) string`: canonical uppercase/underscore names; fallback `CODE(<n>)`.
- Distinct spelling preserved: `Canceled` (Go identifier) vs canonical `"CANCELLED"`.

**Dependencies**
- `strconv` for integer fallback formatting.
- `google.golang.org/grpc/internal` for function injection point.

**Integration Role**
- Centralizes code-to-string mapping used by status/reporting/logging paths.
- `init`-time assignment suggests other gRPC internals call `internal.CanonicalString` without importing `codes` concrete logic directly.

**Risks**
- Mapping drift risk if `codes.Code` constants change and switch cases are not updated.
- `init` side-effect coupling can be fragile if package init order assumptions change.
- Unknown codes stringify but are still non-canonical (`Code(n)` / `CODE(n)`), which may surprise downstream parsers expecting only standard names.

**Study Notes**
- Compare this file with JSON parse table in `codes.go` to ensure naming consistency.
- Verify tests cover both human-readable and canonical spellings, especially `Canceled`/`CANCELLED` edge.

---

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/codes/codes.go`

**Purpose**
- Defines canonical gRPC status code type and enum values (`Code`).
- Documents semantic intent and retry/handling guidance per code.
- Implements JSON unmarshalling for numeric and string code representations.

**Important Symbols / Configuration**
- `type Code uint32`: constrained enum type.
- Constants `OK`..`Unauthenticated` with `_maxCode = 17` guard.
- `var strToCode map[string]Code`: maps JSON string literals (including quotes) to enum values.
- `func (c *Code) UnmarshalJSON(b []byte) error`:
  - No-op on `"null"` input.
  - Errors on nil receiver.
  - Accepts numeric JSON if `< _maxCode`.
  - Accepts known canonical string tokens.
  - Rejects unknown/out-of-range values.

**Dependencies**
- `fmt` for error formatting.
- `strconv` for numeric parsing.

**Integration Role**
- Foundational type used across gRPC status handling in vendored containerd dependency tree.
- JSON support enables config/state interchange where codes appear as either integers or canonical strings.

**Risks**
- `_maxCode` is a manual boundary; new constants require synchronized updates.
- `strToCode` keys are quoted strings (e.g., `"\"OK\""` form via raw literal); unusual style is correct for raw `UnmarshalJSON` bytes but easy to misuse in refactors.
- Canonical acceptance includes `"CANCELLED"` only; alternate spellings/casing will fail.
- Nil receiver handling is explicit; callers passing nil pointers will get runtime-path errors.

**Study Notes**
- The extensive comments encode operational guidance (retry semantics, framework-generated vs app-generated), useful for service error-mapping policy.
- Cross-check with `code_string.go` canonical output to ensure round-trip compatibility for string forms.

