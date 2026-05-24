# Research: sources/virtualization-containers/podman/cmd/podman/parse/parse_windows.go

Source group: `group-034578-cb435052cb5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman/parse/filters.go`
- **Purpose**: Converts CLI `--filter` arguments (`key=value`) into `url.Values` for downstream API/query usage.
- **Important symbols/config**:
  - `FilterArgumentsIntoFilters(filters []string) (url.Values, error)`
  - Uses `strings.Cut(..., "=")`; rejects entries without `=`.
  - Adds via `parsedFilters.Add`, so duplicate keys are preserved as multi-values.
- **Dependencies**: `net/url`, `strings`, `fmt` (stdlib only).
- **Integration role**: Normalization boundary between raw CLI filter strings and structured filter map consumed by Podman internals/HTTP-style interfaces.
- **Risks/edge cases**:
  - Empty key/value are not rejected if `=` exists (e.g. `=x`, `a=`).
  - No whitespace trimming; caller must sanitize if needed.
- **Study notes**: This function is intentionally minimal and composable; validation policy appears delegated to higher layers or backend filters.

### `sources/virtualization-containers/podman/cmd/podman/parse/net.go`
- **Purpose**: Shared parser/validator utilities for network-related and env/label CLI inputs.
- **Important symbols/config**:
  - Constants: `LabelType`, `ENVType`.
  - Regex vars: `alphaRegexp`, `domainRegexp` (from `go.podman.io/storage/pkg/regexp` delayed compile).
  - `ValidateExtraHost`: validates `name1;name2:ip` and supports special `etchosts.HostGateway`.
  - `validateIPAddress`: `net.ParseIP`-based validation.
  - `ValidateDomain`: requires alphabetic character + regex/domain length check.
  - `GetAllLabels`: merges label files and inline labels; inline labels override previous map entries.
  - `parseEnvOrLabel` / `parseEnvOrLabelFile`: parse `KEY=VAL`, passthrough env (`KEY`), wildcard prefix (`KEY*`), comment/blank handling.
  - `ValidWebURL`: allows only `http`/`https`, requires host.
- **Dependencies**:
  - Stdlib: `bufio`, `net`, `net/url`, `os`, `strings`, `fmt`.
  - Podman libs: `etchosts.HostGateway`, delayed regex package.
- **Integration role**: Core CLI input gatekeeping before container/runtime config assembly.
- **Risks/edge cases**:
  - `bufio.Scanner` line-size limit may reject very long env/label lines.
  - `parseEnvOrLabel` trims only leading key whitespace; trailing key whitespace rejected; values are not trimmed.
  - `ValidateExtraHost` returns original input (not normalized IP), so accepted whitespace can persist.
  - Domain validation is ASCII/regex-centric; likely excludes IDN/unicode domains.
- **Study notes**: Behavior is intentionally permissive in some areas (env passthrough/wildcards) and strict in others (URL scheme, whitespace in names); precedence rules matter for merge outcomes.

### `sources/virtualization-containers/podman/cmd/podman/parse/net_test.go`
- **Purpose**: Non-Windows unit coverage for parsing/validation helpers in `net.go` and `ValidateFileName`.
- **Important symbols/config**:
  - Build tag: `//go:build !windows`.
  - `TestValidateExtraHost`: IPv4/IPv6, multi-hostname, malformed forms, `host-gateway`.
  - `Test_validateIPAddress`: basic positive/negative IPv4 checks.
  - `TestValidateFileName`: asserts colon rejection on non-Windows.
  - `TestGetAllLabels*`: inline labels, bad key/value, missing file, file+inline merge.
  - `TestValidWebURL`: scheme/host checks, local paths rejection, port/path acceptance.
- **Dependencies**: `testing`, `os`, `fmt`, `github.com/stretchr/testify/assert`, `etchosts`.
- **Integration role**: Locks down CLI input contract and cross-function interactions (file parsing + inline overrides).
- **Risks/gaps**:
  - No explicit tests for `ValidateDomain`.
  - No tests for long-line scanner limits, wildcard env expansion, or whitespace-preservation behavior.
- **Study notes**: Tests reflect practical CLI expectations; where tests are absent likely indicates softer/legacy behavior not yet formalized.

### `sources/virtualization-containers/podman/cmd/podman/parse/parse.go`
- **Purpose**: Non-Windows filename validation helper.
- **Important symbols/config**:
  - Build tag: `//go:build !windows`.
  - `ValidateFileName(filename string) error`: rejects any `:` in path.
- **Dependencies**: `strings`, `fmt`.
- **Integration role**: OS-sensitive guard for CLI options that accept file paths (avoids ambiguous colon semantics on Unix-like systems).
- **Risks/edge cases**:
  - Very coarse rule; may reject uncommon but technically possible path patterns containing `:`.
- **Study notes**: Minimal policy function; platform split is intentional and paired with Windows stub.

### `sources/virtualization-containers/podman/cmd/podman/parse/parse_windows.go`
- **Purpose**: Windows-specific override for filename validation.
- **Important symbols/config**:
  - `ValidateFileName(_ string) error { return nil }`
- **Dependencies**: none.
- **Integration role**: Disables colon check on Windows where drive-letter paths (`C:\...` or `C:/...`) require `:`.
- **Risks/edge cases**:
  - Accepts all inputs; any further path sanitization must occur elsewhere.
- **Study notes**: This file is the platform compatibility counterpart to `parse.go`; behavior differences are expected and test-scoped via build tags.

