# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/loglist3/logstatus_string.go

Source group: `group-033421-d7fbc1f2bdfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/loglist3/logfilter.go`

- **Purpose**: Implements filtering operations on `LogList` for CT logs by certificate time window, accepted root CAs, and log status.
- **Important symbols/configuration**:
  - `type LogRoots map[string]*x509util.PEMCertPool`: per-log URL trust roots.
  - `(*LogList).Compatible(cert, certRoot, roots)`: composed filter (`TemporallyCompatible` then optional `RootCompatible`).
  - `(*LogList).SelectByStatus(lstats)`: keeps logs whose `l.State.LogStatus()` matches target statuses.
  - `(*LogList).RootCompatible(certRoot, roots)`: root-acceptance filter with special behavior for missing root-set entries.
  - `(*LogList).TemporallyCompatible(cert)`: checks `cert.NotAfter` against each log’s `TemporalInterval` (`[StartInclusive, EndExclusive)` semantics).
- **Dependencies**:
  - `github.com/google/certificate-transparency-go/x509` for cert model (`IsCA`, `NotAfter`).
  - `github.com/google/certificate-transparency-go/x509util` for PEM cert pool membership checks.
  - Internal types from `loglist3` (`LogList`, `Log`, `LogStates`).
- **Integration role**:
  - Acts as policy selection layer after log list parsing: narrows candidate logs before SCT submission/validation workflows.
  - Preserves operator grouping while cloning operator structs and rebuilding log slices.
- **Risks / edge cases**:
  - If `certRoot` is non-CA, `RootCompatible` returns an empty list immediately (hard fail behavior).
  - Logs absent from `roots` map are treated as compatible; this is permissive by design but can widen results.
  - `Compatible` skips root filtering entirely when `certRoot == nil`.
  - Temporal check relies only on `NotAfter`, not full chain validity period logic.
- **Study notes**:
  - Filtering is non-mutating on original slices but reuses existing `Log` pointers.
  - Inclusion boundaries are explicit: start inclusive, end exclusive.

## `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/loglist3/loglist3.go`

- **Purpose**: Core data model + parsing + signature verification + lookup utilities for CT log list v3 schema.
- **Important symbols/configuration**:
  - Constants: `LogListURL`, `LogListSignatureURL`, `AllLogListURL`, `AllLogListSignatureURL` (Google-hosted canonical endpoints).
  - Data types: `LogList`, `Operator`, `Log`, `TiledLog`, `LogStates`, `LogState`, `ReadOnlyLogState`, `TreeHead`, `TemporalInterval`.
  - Enum: `LogStatus` values (`Pending`, `Qualified`, `Usable`, `ReadOnly`, `Retired`, `Rejected`, etc.).
  - Methods:
    - `LogStates.LogStatus()`, `String()`, `Active()`.
    - `Operator.GoogleOperated()` (email substring heuristic).
    - Constructors: `NewFromJSON`, `NewFromSignedJSON`.
    - Finders: `FindLogByName/URL/KeyHash/KeyHashPrefix/Key`.
    - `FuzzyFindLog(input)` with name/url/base64/hex/prefix matching strategy.
- **Dependencies**:
  - Standard libs: crypto (`rsa`, `ecdsa`, `sha256`), encoding (`json`, `base64`, `hex`), `regexp`, `strings`, `time`, `unicode`.
  - `github.com/google/certificate-transparency-go/tls` for signature container + `VerifySignature`.
- **Integration role**:
  - Entry point for loading trusted CT log metadata (with optional signature verification).
  - Provides ergonomic lookup APIs consumed by higher-level CT client logic.
- **Risks / edge cases**:
  - `NewFromSignedJSON` supports RSA/ECDSA public keys only; other key types fail.
  - `FindLogByURL` normalizes trailing slashes only; no broader URL normalization.
  - `FuzzyFindLog` may return multiple results for description matches or hash-prefix ambiguity.
  - `GoogleOperated()` is heuristic and tied to a specific mailing-list substring.
  - `LogStates.Active()` tolerates invalid multi-state input by selecting first match in fixed priority.
- **Study notes**:
  - `TiledLog` support indicates both RFC6962 and Static CT API representations are modeled.
  - `stripInternalSpace()` allows tolerant hex parsing in fuzzy search.

## `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/loglist3/logstatus_string.go`

- **Purpose**: Generated `String()` implementation for `LogStatus` enum (`stringer` output).
- **Important symbols/configuration**:
  - Compile-time guard in `_()` ensures enum values still match generated table.
  - `_LogStatus_name` + `_LogStatus_index` implement zero-allocation-ish slicing lookup.
  - `func (i LogStatus) String() string` returns symbolic name or fallback `LogStatus(<n>)`.
- **Dependencies**:
  - Only `strconv` from stdlib.
  - Depends on `LogStatus` constants from `loglist3.go`.
- **Integration role**:
  - Supports readable status serialization/logging/debug output used by `LogStates.String()`.
- **Risks / edge cases**:
  - Must be regenerated if enum ordering/values change; otherwise guard triggers build failure.
- **Study notes**:
  - Typical Go generated-enum pattern; no runtime business logic beyond name mapping.

