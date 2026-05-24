# Research: sources/security/libcap/goapps/gowns/gowns.go

Source group: `group-026764-db88504c596c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/goapps/gowns/go.mod`
- **Purpose**: Defines a standalone Go module `gowns` for a libcap example app.
- **Important configuration**:
  - `module gowns`
  - `go 1.15` (older toolchain baseline; behavior/build flags may differ on newer Go versions)
  - `require kernel.org/pub/linux/libs/security/libcap/cap v1.2.78`
- **Dependencies**:
  - Single external dependency is libcap’s Go package (`cap`), which supplies launcher/capability APIs used by the app.
- **Integration role**:
  - Pins the capability API version for this demo program, ensuring expected `cap.Launcher`, capability set, and mode/IAB methods are available.
- **Risks**:
  - Old Go target (`1.15`) may reduce compatibility with modern module/workspace conventions.
  - Tight coupling to one libcap version can break if API/semantics drift elsewhere in repo.
- **Study notes**:
  - Check whether other repo Go apps use the same libcap version; mismatches could complicate shared examples/tests.

## `sources/security/libcap/goapps/gowns/gowns.go`
- **Purpose**:
  - Demo CLI showing how to launch a child process (default `/bin/bash`) with optional Linux user-namespace setup and capability shaping via libcap.
- **Important symbols/configuration**:
  - `nsDetail`: carries UID/GID and namespace mapping data (`uidMap`, `gidMap`).
  - Flags:
    - Identity/caps: `--base`, `--uid`, `--gid`, `--iab`, `--mode`
    - Namespace mapping: `--ns`, `--uids`, `--gids`
    - Runtime: `--shell`, `--verbose`
  - `ranges(string)`: parses `N` or `A-B` comma-separated ranges.
  - `parseRanges(...)`: builds `[]syscall.SysProcIDMap`, always mapping one base container ID to selected host ID, then appending extra ranges.
  - `nsSetup(...)`: `cap.Launcher` callback enabling `CLONE_NEWUSER` and applying UID/GID mappings.
  - Main launch flow:
    - Parse flags, build `nsDetail`
    - Create `cap.Launcher`
    - Conditionally set namespace callback, target UID/GID/groups, IAB, libcap mode
    - Temporarily raise effective `CAP_SETUID`/`CAP_SETGID` if permitted
    - Launch child, then drop own privileges (`cap.NewSet().SetProc()`), wait for child exit.
- **Dependencies**:
  - Standard library: `flag`, `fmt`, `log`, `os`, `strings`, `syscall`, `errors`
  - External: `kernel.org/.../libcap/cap`
  - Linux-specific syscall behavior (`CLONE_NEWUSER`, `SysProcIDMap`, capability semantics).
- **Integration role**:
  - Acts as an executable example/diagnostic tool for libcap launcher + namespace features, likely used for experimentation/documentation rather than stable production interface.
- **Risks / notable issues**:
  - `restart()` is effectively a stub (`log.Fatalf`) and unused; restart behavior is not implemented.
  - Error format bug in `--iab` parse failure: format string uses `%q` but does not include `*iab`; currently logs wrong value set.
  - `parseRanges` uses `detail.uid` when `--base` is unset, even for GID mapping path; this may be unintended coupling of GID container base to UID.
  - Requires sufficient capabilities and kernel namespace support; failures are fatal with limited recovery.
  - Uses `syscall` package (legacy/low-level), so portability is intentionally narrow (Linux-focused).
- **Study notes**:
  - Trace `cap.Launcher` behavior in libcap docs/source to understand callback timing and privilege transitions.
  - Validate namespace mapping semantics with concrete runs (`--verbose`, `--uids`, `--gids`) and inspect resulting `/proc/<pid>/(uid_map|gid_map)`.
  - Confirm expected mode strings from `cap.Mode.String()` to avoid runtime `UNKNOWN` failures.

