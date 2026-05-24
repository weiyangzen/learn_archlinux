# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/iolimits/iolimits.go

Source group: `group-027959-6cd9282ab93b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/iolimits/iolimits.go`

**Purpose**
- Centralizes byte-size guardrails for in-memory reads and provides `ReadAtMost` to enforce them.
- Explicitly targets OOM/DoS protection during body parsing (comment references CVE-2020-1702).

**Important symbols / configuration**
- Size base: `megaByte = 1 << 20`.
- Exported limits (used by callers as policy constants):
  - `MaxManifestBodySize` = 4 MiB
  - `MaxAuthTokenBodySize` = 1 MiB
  - `MaxSignatureListBodySize` = 4 MiB
  - `MaxSignatureBodySize` = 4 MiB
  - `MaxErrorBodySize` = 1 MiB
  - `MaxConfigBodySize` = 4 MiB
  - `MaxOpenShiftStatusBody` = 4 MiB
  - `MaxTarFileManifestSize` = 1 MiB
- `ReadAtMost(reader io.Reader, limit int) ([]byte, error)`:
  - Reads via `io.LimitReader(..., limit+1)`.
  - Fails if bytes read exceed `limit`, with a clear size-exceeded error.

**Dependencies**
- Standard library only: `io`, `fmt`.
- No external package coupling inside this file.

**Integration role**
- Shared internal safety primitive for components that fetch/parse manifests, tokens, signatures, config/error/status payloads.
- Keeps memory-limit policy consistent across code paths by pairing exported constants with one enforcement function.

**Risks / edge cases**
- Caller-controlled `limit` is `int`; extreme/invalid values (e.g., negative or near-overflow) are not validated here.
- `ReadAtMost` still buffers the entire allowed payload in memory; it prevents unbounded growth, not high bounded memory pressure.

**Study notes**
- The `limit+1` + `len(res) > limit` pattern is deliberate: it detects over-limit input without truncation ambiguity.
- Constants reflect “sufficient” practical ceilings rather than protocol-hard limits, except manifest size alignment note with Docker registry behavior.

