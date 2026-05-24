# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/filedriver/filedriver.go

Source group: `group-035643-9adfe7a1af94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/filedriver/filedriver.go`

### Purpose
Implements a file-backed secrets storage driver for Podman’s common secrets package. It persists a map of `secretID -> []byte payload` in JSON on disk and provides CRUD-style operations with process-safe locking.

### Important symbols and configuration
- `secretsDataFile` (`"secretsdata.json"`): fixed filename for persisted secrets.
- `type Driver`:
  - `secretsDataFilePath`: resolved path to the JSON data file under `rootPath`.
  - `lockfile *lockfile.LockFile`: cross-process lock guarding all read/write operations.
- `NewDriver(rootPath string)`:
  - Ensures directory exists (`0700`).
  - Creates/opens lock file `secretsdata.lock`.
- Public methods:
  - `List() ([]string, error)`: returns sorted secret IDs.
  - `Lookup(id string) ([]byte, error)`: returns payload or `define.ErrNoSuchSecret`.
  - `Store(id string, data []byte) error`: insert-only; errors with `define.ErrSecretIDExists`.
  - `Delete(id string) error`: removes existing secret or errors if missing.
- Internal method:
  - `getAllData() (map[string][]byte, error)`: loads JSON file; returns empty map if file absent.

### Dependencies
- Stdlib: `encoding/json`, `os`, `io`, `path/filepath`, `maps`, `slices`, `errors`, `fmt`.
- Podman/storage libs:
  - `go.podman.io/common/pkg/secrets/define` for domain errors.
  - `go.podman.io/storage/pkg/fileutils` for existence checks.
  - `go.podman.io/storage/pkg/lockfile` for synchronization.

### Integration role
Acts as the persistence backend for higher-level secrets management APIs. It translates domain operations into serialized map updates on disk, with stable error semantics and sorted listing for deterministic consumers.

### Risks and edge cases
- Full-file rewrite on every `Store`/`Delete` may scale poorly with many/large secrets.
- Non-atomic write pattern (`os.WriteFile` directly) risks partial/corrupt file on crash/power loss.
- Secrets are base64-encoded in JSON (via `[]byte` marshal), increasing storage overhead.
- No per-secret metadata/versioning; all values loaded into memory for each operation.
- Locking is coarse (global), which is safe but limits concurrency.
- File permissions are restrictive (`0700` dir, `0600` file), but security still depends on host filesystem and root path choice.

### Study notes
- The code prioritizes simplicity and correctness over performance.
- `getAllData` treating missing file as empty DB is intentional bootstrap behavior.
- Error wrapping (`"%s: %w"`) preserves typed domain errors while adding secret ID context.
- Use of `maps.Keys` + `slices.Sorted` requires newer Go versions and provides deterministic output.

