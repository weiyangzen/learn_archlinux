# Research: sources/security/libcap/goapps/setid/setid.go

Source group: `group-026765-5ecfa9acf972`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/libcap/goapps/setid/go.mod`
- **Purpose:** Defines a standalone Go module (`module setid`) for the `setid` demo app.
- **Important configuration:** Targets `go 1.11`; pins `libcap` Go packages at `v1.2.78`.
- **Dependencies:**
  - `kernel.org/pub/linux/libs/security/libcap/cap`
  - `kernel.org/pub/linux/libs/security/libcap/psx`
- **Integration role:** Locks this demo to specific libcap package versions so behavior matches the accompanying `setid.go` examples.
- **Risks:** Very old Go version baseline (`1.11`) and fixed dependency versions may limit compatibility with newer toolchains or APIs.
- **Study notes:** Treat this as a reproducibility anchor for the example program rather than a modern app module template.

### FILE: `sources/security/libcap/goapps/setid/setid.go`
- **Purpose:** Demonstration CLI showing two approaches to changing UID/GID/group state in Go:
  - high-level libcap helpers (`cap.SetUID`, `cap.SetGroups`)
  - low-level `psx.Syscall3` calls (`setgid`, `setgroups`, `setuid`)
- **Important symbols/configuration:**
  - Flags: `-uid`, `-gid`, `-drop`, `-suppl`, `-caps`
  - `setIDsWithCaps(...)`: capability-aware ID changes through `cap` package
  - `splitToInts()`: parses supplementary groups CSV
  - `showIDs(...)` + `dumpStatus(...)`: validates/prints per-thread UID/GID from `/proc`
  - `cap.NewSet().SetProc()`: drops capability state when `-drop=true`
- **Dependencies:**
  - Stdlib: `flag`, `fmt`, `ioutil`, `log`, `strconv`, `strings`, `syscall`, `unsafe`
  - External: libcap `cap` and `psx`
  - Runtime environment: Linux `/proc`, privilege to perform ID/group syscalls
- **Integration role:** Serves as an executable example/test aid within libcap’s Go apps, illustrating privilege transitions and thread-consistency checks.
- **Risks and gotchas:**
  - Security-sensitive operations: misuse can leave process with unexpected privilege state.
  - `ioutil` is deprecated in newer Go; code reflects older-era APIs.
  - Raw syscall path is brittle and architecture/kernel-ABI sensitive.
  - `SYS_SETGROUPS` argument ordering appears suspicious (syscall convention is typically count then pointer), so this path merits verification before relying on it.
  - Validation focuses on `Uid:`/`Gid:` lines; supplementary groups are explicitly not validated.
- **Study notes:**
  - Compare behavior with `-caps=true` vs `-caps=false` to understand libcap abstractions vs raw syscall mechanics.
  - The `/proc` scan is useful for checking thread-wide credential consistency after transitions.
  - Read this as a teaching/demo utility, not hardened production privilege-management code.

