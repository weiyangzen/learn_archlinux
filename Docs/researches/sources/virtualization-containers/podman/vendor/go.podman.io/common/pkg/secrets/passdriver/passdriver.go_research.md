# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/passdriver/passdriver.go

Source group: `group-035644-e5fa68dcf228`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/passdriver/passdriver.go`

### Purpose
Implements a Podman secrets backend (`passdriver`) that stores secrets as GPG-encrypted files on disk (pass/gopass-style store), and exposes CRUD-style methods (`List`, `Lookup`, `Store`, `Delete`) through a `Driver`.

### Important symbols and configuration
- `type driverConfig`
  - `Root`: filesystem root of secret store.
  - `KeyID`: GPG recipient key ID/email used for encryption.
  - `GPGHomedir`: optional GPG keyring directory.
- `defaultDriverConfig()`
  - Auto-detects root from:
    - `~/.password-store`
    - `~/.local/share/gopass/stores/root`
  - Reads `.gpg-id` from detected root to fill `KeyID`.
- `(*driverConfig).ParseOpts(opts)`
  - Supported options: `root`, `key`, `gpghomedir`.
  - If `root` set, calls `findGpgID()` to search parent dirs for `.gpg-id`.
- `type Driver struct { driverConfig }`
- `NewDriver(opts)` builds driver from defaults + overrides.
- Core methods:
  - `List()`: lists entries in `Root`, strips `.gpg` suffix, sorts names.
  - `Lookup(id)`: resolves path, runs `gpg --decrypt`, maps failures to `define.ErrNoSuchSecret`.
  - `Store(id, data)`: rejects existing ID via `Lookup`, then `gpg --encrypt -r KeyID -o <file>`.
  - `Delete(id)`: removes `<id>.gpg`, maps missing file to `define.ErrNoSuchSecret`.
- Helpers:
  - `gpg(...)`: shells out to `gpg`, supports `--homedir`, discards stderr.
  - `getPath(id)`: `Abs(Join(Root,id))` + prefix check + appends `.gpg`.

### Dependencies
- Standard libs: `os`, `os/exec`, `path/filepath`, `context`, `io`, `bytes`, `strings`, `sort`, `errors`, `fmt`.
- Podman/common:
  - `go.podman.io/common/pkg/secrets/define` for domain errors (`ErrNoSuchSecret`, `ErrSecretIDExists`, `ErrInvalidKey`).
- Podman/storage:
  - `go.podman.io/storage/pkg/fileutils` for existence checks.

### Integration role
Acts as one concrete secrets driver in Podman’s pluggable secrets subsystem, bridging Podman secret operations to external GPG/pass-compatible storage conventions.

### Risks and edge cases
- `List()` assumes every entry ends with `.gpg`; non-matching filenames can panic via negative slice bounds.
- `getPath()` prefix check uses `strings.HasPrefix(path, d.Root)` without separator normalization; path-boundary bypass/false-match risk if root is not canonicalized (e.g., `/tmp/root` vs `/tmp/root2`).
- `Lookup()` and `Store()` depend on external `gpg` binary availability and key setup; errors are flattened and stderr discarded, reducing diagnosability.
- `Store()` checks existence by decrypt attempt, which may misclassify inaccessible/corrupt files as “does not exist”.
- `findGpgID()` can loop oddly if read failures persist (continues without moving to parent in that branch), potentially causing repeated reads on same path.
- No explicit validation for empty `Root`/`KeyID` before operations.

### Study notes
- Compare with other secret drivers in the same package tree to understand expected interface guarantees and error semantics.
- Verify callers sanitize/validate secret IDs before `Store`/`Lookup`.
- If auditing, prioritize:
  - filename filtering in `List()`,
  - robust path containment checks,
  - error observability from `gpg` execution.

