# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/iolimits/iolimits.go

Source group: `group-037490-488d6e5d0aa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/iolimits/iolimits.go`

**Purpose**
- Centralizes body-size limits for in-memory reads and provides a guarded read helper (`ReadAtMost`) to prevent unbounded memory growth.
- Security motivation is explicit: mitigate OOM-style denial-of-service when consuming remote or untrusted content (noted with CVE-2020-1702 context in comments).

**Important symbols / configuration**
- `megaByte = 1 << 20`: base unit for all limits.
- Exported max-size constants (bytes):
- `MaxManifestBodySize = 4 * megaByte`
- `MaxAuthTokenBodySize = megaByte`
- `MaxSignatureListBodySize = 4 * megaByte`
- `MaxSignatureBodySize = 4 * megaByte`
- `MaxErrorBodySize = megaByte`
- `MaxConfigBodySize = 4 * megaByte`
- `MaxOpenShiftStatusBody = 4 * megaByte`
- `MaxTarFileManifestSize = megaByte`
- `ReadAtMost(reader io.Reader, limit int) ([]byte, error)`:
- Uses `io.LimitReader` with `limit+1`, then `io.ReadAll`.
- If resulting length exceeds `limit`, returns `fmt.Errorf("exceeded maximum allowed size of %d bytes", limit)`.

**Dependencies**
- Standard library only: `io` and `fmt`.
- No external package coupling inside this file.

**Integration role**
- Shared defensive utility for code paths that deserialize manifests, auth tokens, signatures, config blobs, error payloads, OpenShift status objects, and tar manifest metadata.
- Provides a single policy point for read caps so callers can consistently enforce per-content-type limits.

**Risks / edge cases**
- `limit` is `int`; negative or extreme values are not validated here.
- `limit+1` can theoretically overflow on huge `int` values.
- `ReadAtMost` still buffers up to `limit+1` bytes in memory, so very large configured limits remain memory-relevant.
- Error is generic and does not identify content type; observability depends on caller context/logging.

**Study notes**
- Pattern `LimitReader(limit+1) + len check` is a standard way to detect oversize input without reading unbounded streams.
- Constants encode expected upper bounds by artifact type; future format changes may require revisiting these caps.
- This file is policy + primitive only; enforcement coverage depends on whether all ingress paths actually use `ReadAtMost`.

