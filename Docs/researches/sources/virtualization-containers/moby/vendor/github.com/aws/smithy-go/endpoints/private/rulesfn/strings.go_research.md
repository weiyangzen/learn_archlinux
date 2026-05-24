# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/endpoints/private/rulesfn/strings.go

Source group: `group-033035-ec7192d02043`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/endpoints/private/rulesfn/doc.go`
**Purpose**
- Package doc stub: declares `rulesfn` as the home for endpoint rule-evaluation helper functions.

**Important symbols/config**
- `package rulesfn` only; no runtime logic.

**Dependencies**
- None.

**Integration role**
- Provides package-level documentation for vendored Smithy endpoint rule helpers used by higher-level endpoint resolution code.

**Risks**
- None functionally; documentation can drift from implementation intent.

**Study notes**
- Treat this file as package metadata, not behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/endpoints/private/rulesfn/split.go`
**Purpose**
- Implements rule function `Split` for deterministic string splitting semantics in endpoint rules.

**Important symbols/config**
- `func Split(input, delimiter string, limit int) []string`
- Behavior details:
  - Empty `input` returns `[]string{""}` (explicit special-case).
  - `limit > 0` uses `strings.SplitN`.
  - Otherwise uses `strings.Split`.

**Dependencies**
- Go stdlib: `strings`.

**Integration role**
- Utility function likely mapped to Smithy rules engine string operations; gives consistent split behavior across generated endpoint rules.

**Risks**
- Empty-input behavior differs from some callers’ expectations (`[""]` vs `[]`), so downstream logic must assume this contract.
- `limit <= 0` means unlimited split; rule authors must set positive limits intentionally.

**Study notes**
- Compare with native `strings.Split`/`SplitN` semantics when debugging rule output mismatches.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/endpoints/private/rulesfn/strings.go`
**Purpose**
- Provides substring extraction with bounds checks and optional reverse indexing mode.

**Important symbols/config**
- `func SubString(input string, start, stop int, reverse bool) *string`
- Validation rejects:
  - `start < 0`, `stop < 1`, `start >= stop`, `len(input) < stop`.
  - Any non-ASCII rune (`r > 127`).
- Returns `*string` on success, `nil` on invalid input.
- `reverse=true` computes indices from end (`len(input)-stop` to `len(input)-start`) then recurses with `reverse=false`.

**Dependencies**
- None beyond language built-ins.

**Integration role**
- Endpoint rule helper for safe substring checks/extractions, especially patterns needing suffix-relative slicing.

**Risks**
- ASCII-only guard prevents Unicode-safe use; multibyte strings always fail if any rune >127.
- Indexing is byte-based (`input[start:stop]`), so even without explicit rune check it would not be rune-aware.
- Returns `nil` without error context in this implementation (despite comments mentioning error collector).

**Study notes**
- Reverse mode is index transformation + reuse of forward logic, reducing duplicated boundary logic.
- Caller must always nil-check result before dereference.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/endpoints/private/rulesfn/uri.go`
**Purpose**
- URI/host utilities for endpoint rule evaluation: host label validation, URL parsing/normalization, percent-encoding.

**Important symbols/config**
- `IsValidHostLabel(input string, allowSubDomains bool) bool`
  - Uses `smithyhttp.ValidHostLabel` per label.
  - If `allowSubDomains`, splits on `.` and validates each label.
- `ParseURL(input string) *URL`
  - Requires successful parse.
  - Rejects non-empty query (`RawQuery != ""`).
  - Allows only `http`/`https`.
  - Produces `NormalizedPath` with both leading and trailing `/`.
  - Re-escapes `%` in authority (IPv6 zone handling).
  - Sets `IsIp` using `net.ParseIP(hostnameWithoutZone(u))`.
- `type URL struct { Scheme, Authority, Path, NormalizedPath string; IsIp bool }`
- `URIEncode(input string) string`
  - Leaves RFC3986 unreserved bytes (`A-Z a-z 0-9 - _ . ~`) unchanged.
  - Percent-encodes all others with uppercase hex via `fmt.Fprintf("%%%X", c)`.
- `hostnameWithoutZone(u *url.URL) string`
  - Strips `%zone` from hostnames to keep IPv6 parseable on older Go compatibility constraints.

**Dependencies**
- Stdlib: `fmt`, `net`, `net/url`, `strings`.
- External vendored dep: `github.com/aws/smithy-go/transport/http` (`ValidHostLabel`).

**Integration role**
- Core normalization/validation primitives feeding Smithy endpoint resolution decisions (valid host checks, endpoint URL acceptance, canonical path handling, encoding for template/string building).

**Risks**
- `ParseURL` rejects URLs with query strings entirely; callers must not pass full request URLs if query is expected.
- `URIEncode` operates byte-wise, so non-ASCII input becomes UTF-8 byte percent sequence (correct for URI encoding, but worth noting for expectations).
- `NormalizedPath` is computed but `Path` in returned struct remains raw `u.Path`; consumers must choose field deliberately.
- Comments mention error collection, but functions here return bool/nil only.

**Study notes**
- IPv6 zone re-escape (`%` -> `%25`) is intentional for round-trippable authority in builders.
- Host label validation delegation centralizes RFC-ish correctness in Smithy HTTP helper, reducing duplicate regex logic.

