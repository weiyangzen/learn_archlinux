# Research: sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/handle_linux.go

Source group: `group-032844-6f61bdeb2578`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/.golangci.yml`
- **Purpose:** Lint/format policy for vendored `go-pathrs`; enforces code quality and style consistency.
- **Important symbols/configuration:** `version: "2"`; broad enabled linters (`gosec`, `errorlint`, `exhaustive`, `nilnil`, etc.); formatters `gofumpt` + `goimports`; `goimports.local-prefixes: cyphar.com/go-pathrs`.
- **Dependencies:** `golangci-lint` ecosystem and configured linter plugins.
- **Integration role:** Governs development-time checks upstream; in vendored context, mainly documents expected coding standards and may affect patch acceptance when syncing/updating vendor code.
- **Risks:** Aggressive lint set can cause friction for local patches if CI/tooling versions diverge; potential false positives from security/style linters.
- **Study notes:** Use this file to infer upstream quality bar and naming/error-handling conventions before modifying vendored sources.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/COPYING`
- **Purpose:** Full Mozilla Public License 2.0 text for this component.
- **Important symbols/configuration:** MPL-2.0 copyleft is file-level; includes patent grant/termination terms, redistribution obligations, warranty/liability disclaimers.
- **Dependencies:** Legal dependency on MPL terms for use/redistribution/modification.
- **Integration role:** Defines licensing boundary for vendored `go-pathrs` within Moby; required for compliant redistribution.
- **Risks:** Mis-handling modified vendored files without preserving notices/source availability obligations can create compliance issues.
- **Study notes:** For any local modifications to vendored files, preserve notices and track source changes for downstream compliance.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/doc.go`
- **Purpose:** Package-level doc stub: Go bindings for Linux `libpathrs` safe path resolution.
- **Important symbols/configuration:** Declares package `pathrs`; documents Linux-specific safety intent.
- **Dependencies:** Conceptual dependency on native `libpathrs`.
- **Integration role:** Entry-point documentation for API consumers and `go doc`.
- **Risks:** Minimal; short doc may under-specify threat model details for users.
- **Study notes:** Treat as high-level statement only; real behavior is in `root_linux.go` and `handle_linux.go`.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/handle_linux.go`
- **Purpose:** Defines `Handle`, a resolved-path capability object inside a `Root`, and methods to reopen/clone/close it safely.
- **Important symbols/configuration:** `Handle{inner *os.File}`; `HandleFromFile`; `Open`/`OpenFile` using `libpathrs.Reopen`; `IntoFile` escape hatch; `Clone`; `Close`. Linux build tag.
- **Dependencies:** `internal/fdutils` (`DupFile`, `WithFileFd`), `internal/libpathrs` (`Reopen`), `os`.
- **Integration role:** Second-stage access model: resolve path securely once, then reopen for concrete operations while preserving boundary semantics.
- **Risks:** `IntoFile` exposes raw fd and can bypass safety guidance; lifetime aliasing (`IntoFile` shares underlying file, close coupling); TODOs indicate non-atomic ownership transfer concerns.
- **Study notes:** Prefer `OpenFile`/`Clone` APIs over raw fd extraction; check callers for misuse of `IntoFile` or manual fd ops.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/root_linux.go`
- **Purpose:** Core high-level API for constrained filesystem operations within a trusted `Root`.
- **Important symbols/configuration:** `Root{inner *os.File}`; constructors `OpenRoot`, `RootFromFile`; path resolution (`Resolve`, `ResolveNoFollow`); file ops (`OpenFile`, `Create`, `Remove*`, `Mkdir*`, `Mknod`, `Symlink`, `Hardlink`, `Readlink`, `Rename`); lifecycle (`IntoFile`, `Clone`, `Close`). `Remove` intentionally mirrors `os.Remove` ENOTDIR behavior.
- **Dependencies:** `internal/libpathrs` in-root syscall wrappers; `internal/fdutils` fd-safe wrappers; `syscall` for error normalization; `toUnixMode` from utils.
- **Integration role:** Main integration surface used by higher layers (e.g., container/runtime code) to avoid path traversal/symlink escape risks while performing filesystem mutations.
- **Risks:** Security assumptions depend on callers not bypassing through `IntoFile`; unsupported semantics (`OpenFile` docs: `O_CREAT` not supported) can surprise callers; behavior differences around symlink + `O_NOFOLLOW` require careful handling; attacker-controlled root warning indicates residual risk zone.
- **Study notes:** Map each method to libpathrs primitive for auditing; verify caller flags and error handling, especially for create/remove/symlink flows.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/utils_linux.go`
- **Purpose:** Converts Go `os.FileMode` to Linux unix mode bits for syscalls/libpathrs operations.
- **Important symbols/configuration:** `toUnixMode(mode, needsType)`; mode-type mapping to `S_IF*`; permission and special-bit propagation (`S_ISUID`, `S_ISGID`, `S_ISVTX`); explicit error on unsupported file types.
- **Dependencies:** `golang.org/x/sys/unix` constants; `os.FileMode`.
- **Integration role:** Shared utility used by `Create`, `Mkdir`, `MkdirAll`, `Mknod` to produce kernel-compatible mode values.
- **Risks:** Incorrect/unsupported `ModeType` yields errors; `needsType` toggling is subtle (regular-file type auto-added only when required); future Go mode bits may need explicit handling.
- **Study notes:** Validate all call sites pass correct `needsType` for operation class; this function is a key correctness point for inode type/mode creation.

