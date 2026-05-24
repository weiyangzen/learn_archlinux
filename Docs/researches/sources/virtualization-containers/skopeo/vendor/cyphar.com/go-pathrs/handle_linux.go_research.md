# Research: sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/handle_linux.go

Source group: `group-037229-86fc5c15ba06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/.golangci.yml`

- **Purpose**: Lint/format policy for vendored `go-pathrs`, enforcing code quality and style consistency.
- **Important symbols/configuration**:
  - `version: "2"` for golangci-lint config schema.
  - Enabled linters emphasize correctness/security/style (`errorlint`, `gosec`, `nilerr`, `unparam`, `exhaustive`, `revive`, etc.).
  - Enabled formatters: `gofumpt`, `goimports`.
  - `goimports.local-prefixes: cyphar.com/go-pathrs` keeps internal imports grouped as local.
- **Dependencies**: `golangci-lint` toolchain and formatter support.
- **Integration role**: Development-time guardrails for the upstream library; in vendor context mostly documentation of standards unless CI runs against vendored code.
- **Risks**:
  - Strict linters may cause churn or backport friction when patching vendored code.
  - Config drift if local tooling uses different golangci-lint versions/features.
- **Study notes**: Useful for understanding upstream maintainership priorities (security + API hygiene + readability).

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/COPYING`

- **Purpose**: Full text of Mozilla Public License 2.0 for this vendored component.
- **Important symbols/configuration**:
  - MPL-2.0 file-level copyleft model.
  - Key obligations: preserve notices, provide source for covered files when distributing binaries, keep license text available.
  - Patent grant/termination clauses and “Incompatible With Secondary Licenses” mechanism are defined.
- **Dependencies**: Legal/compliance processes rather than code deps.
- **Integration role**: Establishes redistribution and modification terms for `go-pathrs` inside `skopeo` vendor tree.
- **Risks**:
  - Compliance risk if modified vendored files are redistributed without preserving MPL requirements.
  - Misinterpretation of file-level copyleft scope in mixed-license repos.
- **Study notes**: For engineering work, track any edits to MPL-covered files and ensure notice/source distribution obligations are met.

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/doc.go`

- **Purpose**: Package-level documentation anchor for `pathrs`.
- **Important symbols/configuration**:
  - Declares package `pathrs`.
  - States library intent: Go bindings for `libpathrs` safe path resolution on Linux.
- **Dependencies**: None directly; descriptive metadata only.
- **Integration role**: Entry point for GoDoc and quick orientation for consumers.
- **Risks**: Minimal; if stale, can mislead users about scope/platform.
- **Study notes**: Confirms this package is a wrapper layer, not a pure-Go path resolver.

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/handle_linux.go`

- **Purpose**: Defines `Handle`, an object wrapping resolved path handles and controlled reopening semantics.
- **Important symbols/configuration**:
  - `type Handle struct { inner *os.File }`
  - `HandleFromFile`: duplicates fd via `fdutils.DupFile`.
  - `Open`/`OpenFile`: reopen through `libpathrs.Reopen` from `O_PATH`-style handle.
  - `IntoFile`: exposes underlying `*os.File` directly (non-consuming).
  - `Clone`, `Close`: lifetime management.
  - Linux-only via `//go:build linux`.
- **Dependencies**:
  - Internal: `cyphar.com/go-pathrs/internal/fdutils`, `.../internal/libpathrs`.
  - Stdlib: `os`, `fmt`.
- **Integration role**: Safe capability object returned by `Root.Resolve*`, used to re-open targets without re-resolving potentially attacker-influenced paths.
- **Risks**:
  - `IntoFile` can bypass intended safe API patterns if callers do direct fd operations.
  - Shared underlying file in `IntoFile` + `Close` can create accidental double-lifetime/confusing ownership.
  - TODOs note non-atomic inner clearing concerns.
- **Study notes**: Security model depends on consumers preferring `OpenFile`/`Root` methods over arbitrary operations on raw fds.

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/root_linux.go`

- **Purpose**: Core API for sandboxed path operations under a fixed root directory handle.
- **Important symbols/configuration**:
  - `type Root struct { inner *os.File }`
  - Constructors: `OpenRoot`, `RootFromFile`.
  - Resolution/open: `Resolve`, `ResolveNoFollow`, `Open`, `OpenFile`.
  - Mutations: `Create`, `Rename`, `Remove*`, `RemoveAll`, `Mkdir*`, `Mknod`, `Symlink`, `Hardlink`.
  - Query: `Readlink`.
  - Handle/lifetime: `IntoFile`, `Clone`, `Close`.
  - Uses `toUnixMode` conversion helper and mirrors `os` behavior in docs and `Remove` error handling.
- **Dependencies**:
  - Internal: `fdutils` wrappers around fd access, `libpathrs` CGo/backend calls.
  - Stdlib: `os`, `errors`, `fmt`, `syscall`.
- **Integration role**: Main boundary-enforcing layer mapping common filesystem operations to in-root, race-resistant libpathrs primitives.
- **Risks**:
  - `IntoFile` escape hatch weakens abstraction if misused.
  - `Create`/`OpenFile` flag semantics differ from naive `os` expectations (`O_CREAT` unsupported in `OpenFile`; special `O_NOFOLLOW` behavior).
  - Root placement warning indicates threat-model sensitivity when root itself sits in attacker-controlled trees.
- **Study notes**: This file is the primary API contract; compare each method’s documented equivalence/differences with `os` for compatibility assumptions.

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/utils_linux.go`

- **Purpose**: Converts Go `os.FileMode` into Linux syscall mode bits.
- **Important symbols/configuration**:
  - `toUnixMode(mode os.FileMode, needsType bool) (uint32, error)`.
  - Maps `os.ModeType` variants to `unix.S_IF*`.
  - Applies permission bits and special bits (`S_ISUID`, `S_ISGID`, `S_ISVTX`).
  - `needsType` forces regular-file type when absent.
- **Dependencies**:
  - `golang.org/x/sys/unix` constants.
  - Stdlib `os`, `fmt`.
- **Integration role**: Shared utility used by creation methods (`Create`, `Mkdir`, `Mknod`) before delegating to libpathrs syscalls.
- **Risks**:
  - Invalid/unsupported mode combinations return error; callers must surface/handle.
  - Correctness is security-relevant for inode-type creation (`Mknod`) and permission semantics.
- **Study notes**: Small but high-impact translation point; good candidate for focused tests on mode edge cases.

