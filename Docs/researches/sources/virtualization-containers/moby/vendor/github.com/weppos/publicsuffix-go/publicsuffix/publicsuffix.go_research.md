# Research: sources/virtualization-containers/moby/vendor/github.com/weppos/publicsuffix-go/publicsuffix/publicsuffix.go

Source group: `group-034061-c18f10d400c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/weppos/publicsuffix-go/publicsuffix/publicsuffix.go`

### Purpose
Core implementation of a Public Suffix List (PSL) parser and domain decomposition library. It loads PSL rules, finds the best-matching rule for a hostname, and derives `TLD/SLD/TRD` plus registrable domain (`SLD.TLD`).

### Important Symbols / Configuration
- `Version = "0.30.0"`: library version tag.
- Rule types:
  - `NormalType` (`com`)
  - `WildcardType` (`*.com`)
  - `ExceptionType` (`!foo.com`)
- Defaults:
  - `DefaultList`, `DefaultRule` (`*`)
  - `DefaultParserOptions` (`PrivateDomains: true`, `ASCIIEncoded: false`)
  - `DefaultFindOptions` (`IgnorePrivate: false`, `DefaultRule: DefaultRule`)
- `List`:
  - internal `rules map[string]*Rule`
  - load methods: `Load`, `LoadString`, `LoadFile`, parser in `parse(...)`
  - lookup: `Find(name, options)`
- `Rule`:
  - parse constructors: `NewRule`, `NewRuleUnicode`, `MustNewRule`
  - matching/decomposition: `Match`, `Decompose`
- Domain APIs:
  - `Domain`, `Parse` (use globals)
  - `DomainFromListWithOptions`, `ParseFromListWithOptions`
- Normalization / IDNA:
  - `normalize` (lowercase, non-empty, no leading dot)
  - `ToASCII`, `ToUnicode` wrappers around `x/net/idna`
- Cookie integration:
  - `CookieJarList` implements `net/http/cookiejar.PublicSuffixList`.

### Dependencies
- Stdlib: `bufio`, `fmt`, `io`, `os`, `strings`, `net/http/cookiejar`
- External: `golang.org/x/net/idna`
- Generated/data coupling:
  - `//go:generate go run ../cmd/gen/gen.go`
  - `cookiejarList.String()` returns `ListVersion`, likely defined in generated companion code.

### Integration Role
Vendored utility used by Moby/container stack for correct public-suffix behavior in domain parsing and HTTP cookie handling. `CookieJarList` provides a ready adapter for Go cookie jar policy decisions.

### Risks / Edge Cases
- `NewRule(content)` indexes `content[0]`; empty rule lines would panic if ever passed through (parser currently trims/skips blanks/comments, so this relies on parser discipline).
- `List.rules` is a plain map with no synchronization; concurrent writes/reads are unsafe.
- `Find` uses suffix-walk plus `Rule.Match`; correctness depends on normalized input and loaded rule set quality.
- `normalize` does not perform full hostname validation (only lowercase/blank/leading dot checks).
- `DomainFromListWithOptions` always returns `dn.SLD + "." + dn.TLD`; if parsing yields empty `SLD`, output shape may be surprising.
- IDNA compatibility workaround in `ToASCII` is intentionally “patchy”; behavior tied to historical upstream `idna` changes.

### Study Notes
- Rule lookup strategy: iterative right-stripping (`a.b.c` -> `b.c` -> `c`) with post-check via `Match`.
- `Rule.Length` is stored at parse time but not used in this file; likely consumed elsewhere.
- Private PSL section handling is explicit via token `===BEGIN PRIVATE DOMAINS===`.
- Generated assets should be inspected next (`ListVersion`, default PSL contents/loading path) to complete behavior mapping.

