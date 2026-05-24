# Research: sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/handle_linux.go

Source group: `group-037069-80cd5df8ac73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/.golangci.yml`
- **Purpose:** Central lint/format policy for `go-pathrs` vendored code quality.
- **Important symbols/configuration:** `version: "2"`; enabled linters emphasize correctness/security/style (`errorlint`, `gosec`, `nilerr`, `unparam`, `exhaustive`, etc.); formatters are `gofumpt` + `goimports`; `goimports.local-prefixes` set to `cyphar.com/go-pathrs`.
- **Dependencies:** Consumed by `golangci-lint`; implies Go toolchain + formatter availability.
- **Integration role:** Keeps wrapper/FFI-heavy filesystem security code consistently checked; local import prefix helps stable import grouping in this module.
- **Risks:** Divergence from upstream lint config can hide issues in vendored updates; strict linters may surface noisy findings if run from parent repo without matching tool versions.
- **Study notes:** If changing vendored code, mirror upstream lint conventions to reduce patch drift and review friction.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/COPYING`
- **Purpose:** Full Mozilla Public License 2.0 text governing `go-pathrs`.
- **Important symbols/configuration:** File-level copyleft model (MPL-2.0), source-availability obligations for covered files, patent grant/termination clauses, “Larger Work” compatibility terms, warranty/liability disclaimers.
- **Dependencies:** Legal dependency, not runtime/build dependency.
- **Integration role:** Defines redistribution/compliance requirements for vendored module inside `runc`.
- **Risks:** Modifying MPL-covered files may trigger obligations to keep notices and provide corresponding source for modified covered files; patent-termination and notice requirements matter for downstream distribution.
- **Study notes:** For compliance reviews, focus on sections 3.x (distribution conditions), 5.x (termination), and Exhibit A notice preservation.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/doc.go`
- **Purpose:** Package-level documentation stub for `pathrs`.
- **Important symbols/configuration:** Declares package intent: Go bindings for `libpathrs` safe Linux path resolution.
- **Dependencies:** None beyond package declaration/comments.
- **Integration role:** Entry-point documentation for API consumers and generated Go docs.
- **Risks:** Minimal technical risk; stale wording could mislead consumers if API/security guarantees evolve.
- **Study notes:** Use as anchor when mapping higher-level `Root`/`Handle` APIs to underlying C/libpathrs calls.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/handle_linux.go`
- **Purpose:** Linux-only `Handle` abstraction around resolved in-root objects, enabling controlled reopen/usage.
- **Important symbols/configuration:** `type Handle struct { inner *os.File }`; constructors `HandleFromFile`; lifecycle `Clone`, `Close`, `IntoFile`; operations `Open`, `OpenFile`; uses `libpathrs.Reopen`.
- **Dependencies:** `cyphar.com/go-pathrs/internal/fdutils` (fd dup/wrapping helpers), `cyphar.com/go-pathrs/internal/libpathrs` (core secure reopen syscall path), `os`.
- **Integration role:** Second-stage capability object returned by `Root.Resolve*`; keeps path resolution security model by reusing trusted handle instead of raw path re-resolution.
- **Risks:** `IntoFile` leaks direct fd access and can bypass intended safe-operation patterns; shared `inner` semantics mean close/lifetime pitfalls; TODOs indicate non-atomic ownership-transfer concerns.
- **Study notes:** Audit callsites for `IntoFile` usage; prefer `OpenFile`/`Clone` patterns to preserve isolation and avoid accidental descriptor sharing bugs.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/root_linux.go`
- **Purpose:** Linux-only `Root` API exposing safe, root-confined filesystem operations via libpathrs.
- **Important symbols/configuration:** `type Root`; constructors `OpenRoot`, `RootFromFile`; path resolution `Resolve`, `ResolveNoFollow`; open/create/mutate APIs (`OpenFile`, `Create`, `Rename`, `Remove*`, `Mkdir*`, `Mknod`, `Symlink`, `Hardlink`, `Readlink`); lifecycle `Clone`, `IntoFile`, `Close`; `Remove` intentionally mirrors `os.Remove` ENOTDIR handling.
- **Dependencies:** `fdutils` for fd extraction/wrapping, `libpathrs` for in-root operations, `syscall`/`errors` for compatibility behavior, `os`.
- **Integration role:** Main boundary object for container/runtime-safe path traversal and mutation; wraps low-level resolver/openat2-style logic behind Go-idiomatic methods.
- **Risks:** Security properties depend on staying within API (same `IntoFile` escape hatch risk); semantics differ subtly from stdlib (`OpenFile` + `O_NOFOLLOW`, `Create` not truncating existing file, no `O_CREAT` in `OpenFile`); privileged ops (`Mknod`) may fail or become dangerous under elevated contexts.
- **Study notes:** Compare method semantics against `os` equivalents during integration; verify callers rely on documented differences, especially around symlink/no-follow and remove behavior.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/utils_linux.go`
- **Purpose:** Utility conversion from Go `os.FileMode` to Linux syscall mode bits.
- **Important symbols/configuration:** `toUnixMode(mode os.FileMode, needsType bool) (uint32, error)`; maps `ModeType` to `unix.S_IF*`; sets `S_ISUID/S_ISGID/S_ISVTX`; `needsType` forces regular-file type when absent.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `fmt`.
- **Integration role:** Shared sanitizer/translator used by creation methods (`Create`, `Mkdir*`, `Mknod`) before crossing into libpathrs syscall layer.
- **Risks:** Incorrect mode-type combinations return error; edge-case handling depends on caller passing correct `needsType`; unsupported/invalid `ModeType` values could block operations unexpectedly.
- **Study notes:** Good focal point for tests around permission/type fidelity and parity with Linux expectations across file, dir, symlink, block/char devices, FIFO, socket.

