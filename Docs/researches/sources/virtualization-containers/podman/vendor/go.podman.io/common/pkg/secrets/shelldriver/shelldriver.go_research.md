# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/shelldriver/shelldriver.go

Source group: `group-035645-b0d90f99762b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/secrets/shelldriver/shelldriver.go`

**Purpose**
- Implements a pluggable Podman secrets backend that delegates secret operations to user-provided shell commands (`/bin/sh -c ...`).
- Supports CRUD-style actions: `List`, `Lookup`, `Store`, `Delete`, with command strings configured via options.

**Important symbols / configuration**
- `driverConfig`: holds required command templates:
  - `DeleteCommand`, `ListCommand`, `LookupCommand`, `StoreCommand`.
- `ParseOpts(opts map[string]string)`: maps option keys (`delete`, `list`, `lookup`, `store`) into config and rejects unknown keys.
- `errMissingConfig`: returned when any required command is unset.
- `Driver`: embeds `driverConfig`; created by `NewDriver`.
- Per-operation behavior:
  - `List()`: runs list command, parses stdout as one secret ID per line, trims whitespace, sorts IDs.
  - `Lookup(id)`: rejects IDs containing `".."`; injects `SECRET_ID=<id>` env; returns stdout bytes.
  - `Store(id, data)`: rejects `".."`; injects `SECRET_ID`; passes secret bytes on stdin.
  - `Delete(id)`: rejects `".."`; injects `SECRET_ID`.

**Dependencies**
- Stdlib: `os/exec`, `context`, `os`, `bytes`, `strings`, `sort`, `errors`, `fmt`.
- Podman common package: `go.podman.io/common/pkg/secrets/define` for canonical errors (`ErrInvalidKey`, `ErrNoSuchSecret`).
- Runtime dependency: `/bin/sh` and external command tooling referenced by configured shell snippets.

**Integration role**
- Acts as an adapter between Podman’s secrets abstraction and arbitrary external secret stores/scripts.
- Enables integrating existing secret-management workflows without writing a native Go driver.
- Error mapping aligns shell execution outcomes with Podman’s secret error semantics in some paths (`Lookup`/`Delete` map command failure to `ErrNoSuchSecret`).

**Risks / caveats**
- Command-injection surface: command strings are executed by shell (`sh -c`); safety depends on trusted configuration.
- ID validation is minimal (`".."` only); IDs with other special chars are passed via env var and may still impact called scripts.
- `Lookup` and `Delete` convert any command failure to `ErrNoSuchSecret`, potentially masking other failures (permission, transport, script bugs).
- Uses `context.TODO()` with no timeout/cancellation; hung scripts can block.
- Inherits full process environment (`os.Environ()`), which may leak sensitive env vars into child processes.
- `Store`/`Delete` stream child stdout/stderr directly to parent outputs; can expose sensitive output if scripts print secret data.

**Study notes**
- `bytes.SplitSeq` indicates newer Go API usage; worth checking repository/toolchain minimum Go version compatibility.
- Behavior contract for external scripts is implicit:
  - `list`: newline-separated IDs on stdout.
  - `lookup`: secret bytes on stdout; non-zero exit treated as missing secret.
  - `store`: consumes stdin for secret value.
  - `delete`: non-zero exit treated as missing secret.
- For reliability analysis, compare this driver’s error semantics with other secret drivers in the same vendor tree.

