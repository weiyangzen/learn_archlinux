# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/iolimits/iolimits.go

Source group: `group-035680-eb5b2c77a852`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/iolimits/iolimits.go`

### Purpose
Defines hard byte-size limits for selected HTTP/body payload types and provides `ReadAtMost` to enforce those limits when reading into memory. Primary security goal is preventing memory-exhaustion/OOM denial-of-service from unbounded reads (explicitly tied to CVE-2020-1702 context).

### Important symbols / configuration
- `megaByte = 1 << 20`: base unit (MiB-style, 1,048,576 bytes).
- Exported limits:
  - `MaxManifestBodySize = 4 * megaByte`
  - `MaxAuthTokenBodySize = megaByte`
  - `MaxSignatureListBodySize = 4 * megaByte`
  - `MaxSignatureBodySize = 4 * megaByte`
  - `MaxErrorBodySize = megaByte`
  - `MaxConfigBodySize = 4 * megaByte`
  - `MaxOpenShiftStatusBody = 4 * megaByte`
  - `MaxTarFileManifestSize = megaByte`
- `ReadAtMost(reader io.Reader, limit int) ([]byte, error)`:
  - Uses `io.LimitReader(reader, int64(limit+1))`
  - Reads all bytes
  - Fails if `len(res) > limit` with explicit size error

### Dependencies
- Standard library only: `io`, `fmt`.
- No external package coupling in this file; intended as shared internal utility for callers that fetch manifests/tokens/signatures/config/error bodies.

### Integration role
Centralized defensive boundary for in-memory reads across image/registry-related paths in `go.podman.io/image` internals. Ensures consistent maximum body sizes and avoids scattered ad-hoc limits.

### Risks / edge cases
- `limit` is `int`; pathological values (negative, very large near `int` max) could behave unexpectedly in `limit+1` or conversion to `int64`.
- Entire payload is still buffered in memory up to `limit+1`; safe vs unbounded reads, but still allocates near limit.
- Limits may become too strict for future protocol/format growth, causing false rejects.
- Error is generic and does not include actual size read, which may reduce observability.

### Study notes
- Pattern `LimitReader(..., limit+1)` + post-check is a common way to detect overflow beyond threshold without full unbounded read.
- The 4 MB manifest limit intentionally tracks Docker registry behavior; alignment helps interoperability.
- This file is a policy point: changing constants has cross-cutting behavior impact in upstream fetch/parse flows.

