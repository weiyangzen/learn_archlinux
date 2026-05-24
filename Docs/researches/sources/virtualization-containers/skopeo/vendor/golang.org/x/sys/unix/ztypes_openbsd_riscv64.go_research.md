# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_riscv64.go

Source group: `group-037654-b41bcfbf72a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_amd64.go`
- **Purpose:** Auto-generated OpenBSD/`amd64` ABI binding file for `golang.org/x/sys/unix`; defines Go struct layouts/constants matching kernel/userspace C types.
- **Important symbols/config:** `//go:build amd64 && openbsd`; size constants (`SizeofPtr=8`, `SizeofLong=8`), syscall-facing structs (`Stat_t`, `Statfs_t`, `Msghdr`, `Kevent_t`, `IfMsghdr`, `BpfHdr`, `Termios`, `PollFd`), and flag constants (`AT_*`, `POLL*`, `PTRACE_*`).
- **Dependencies:** Consumed by higher-level unix wrappers in the same package; generated via `cgo -godefs ... | mkpost.go`, so correctness depends on OpenBSD headers/toolchain at generation time.
- **Integration role:** Canonical layout source for marshal/unmarshal and unsafe pointer casting when invoking OpenBSD syscalls from vendored code used by Skopeo.
- **Risks:** Any drift from real OpenBSD ABI breaks syscall argument/result interpretation silently; especially sensitive fields include pointer-sized/length fields in `Iovec`, `Msghdr`, `Kevent_t`.
- **Study notes:** This file is the 64-bit baseline among OpenBSD variants; useful reference when diffing arch-specific padding/field-width changes.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_arm.go`
- **Purpose:** Same as above, but OpenBSD/`arm` ABI-specific layout.
- **Important symbols/config:** `//go:build arm && openbsd`; `SizeofPtr=4`, `SizeofLong=4`; `Timespec`/`Timeval` include explicit padding; `Iovec.Len` is `uint32`; `SizeofMsghdr=0x1c`; `Kevent_t.Ident` is `uint32` with extra padding.
- **Dependencies:** Same generator path; relies on signed-char mode (`-- -fsigned-char`) and OpenBSD ARM headers.
- **Integration role:** Prevents 32-bit ARM syscall ABI mismatch by supplying correct packing/field sizes for unsafe/syscall glue.
- **Risks:** Highest risk areas are mixed 64/32-bit time and pointer fields plus explicit `_` padding; incorrect assumptions from 64-bit code can corrupt syscall buffers.
- **Study notes:** Key contrast file for understanding 32-bit OpenBSD quirks versus amd64/arm64/mips64/riscv64/ppc64.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_arm64.go`
- **Purpose:** Auto-generated OpenBSD/`arm64` ABI type mirror.
- **Important symbols/config:** `//go:build arm64 && openbsd`; 64-bit widths (`SizeofPtr=8`, `Iovec.Len=uint64`, `SizeofMsghdr=0x30`), networking/filesystem/runtime structs align closely with amd64.
- **Dependencies:** Generated from OpenBSD headers via `godefs`; consumed by `unix` package syscall shims.
- **Integration role:** Enables safe syscall struct interop on OpenBSD ARM64 platforms.
- **Risks:** Low divergence from amd64 but still ABI-coupled; kernel/header updates require regeneration or vendored code may stale.
- **Study notes:** Practical near-clone of amd64 OpenBSD file; useful for validating architecture-generic assumptions in 64-bit paths.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_mips64.go`
- **Purpose:** Auto-generated OpenBSD/`mips64` ABI bindings.
- **Important symbols/config:** `//go:build mips64 && openbsd`; same broad symbol families (stat/socket/netroute/bpf/termios/poll/uvmexp) with 64-bit scalar sizing.
- **Dependencies:** Same `godefs` generation chain and OpenBSD MIPS64 headers.
- **Integration role:** Arch-specific layout source for unix syscall wrappers.
- **Risks:** Even with 64-bit parity, endianness/ABI subtleties can surface in packed binary interfaces; any manual edits are unsafe due to regeneration model.
- **Study notes:** Compare with amd64/arm64 for semantic sameness; differences are mostly in build target, not API surface.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_ppc64.go`
- **Purpose:** Auto-generated OpenBSD/`ppc64` ABI type definitions.
- **Important symbols/config:** `//go:build ppc64 && openbsd`; largely 64-bit-aligned with other OpenBSD 64-bit files; includes `Mclpool struct{}` placeholder present here (and riscv64) but not in all siblings.
- **Dependencies:** Generated from OpenBSD PPC64 system headers with `mkpost` cleanup.
- **Integration role:** Supplies exact syscall struct layout for ppc64 builds of vendored `unix`.
- **Risks:** Subtle one-off type presence (`Mclpool`) can affect shared code assumptions; stale generated code risks syscall breakage.
- **Study notes:** Good file to audit for rare arch-only symbols despite otherwise repetitive content.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_openbsd_riscv64.go`
- **Purpose:** Auto-generated OpenBSD/`riscv64` ABI mapping file.
- **Important symbols/config:** `//go:build riscv64 && openbsd`; 64-bit sizing pattern, full syscall struct/constant set, also includes `Mclpool struct{}`.
- **Dependencies:** OpenBSD riscv64 headers + `godefs` pipeline.
- **Integration role:** Ensures riscv64-specific binary compatibility in unix syscalls for vendored consumers.
- **Risks:** Same generated-ABI drift risk; riscv64 platform maturity changes could require frequent regen in upstream `x/sys`.
- **Study notes:** Functionally parallel to other 64-bit OpenBSD files; main value is target gating via build tags.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_solaris_amd64.go`
- **Purpose:** Auto-generated Solaris/`amd64` ABI definitions; broader Solaris-specific surface than OpenBSD variants.
- **Important symbols/config:** `//go:build amd64 && solaris`; Solaris layouts for `Stat_t`, `Statvfs_t`, `Ustat_t`, STREAMS/ioctl-related types (`strbuf`, `Strioctl`, `Lifreq`), event ports (`portEvent`, `PORT_SOURCE_*`), and tun/if constants.
- **Dependencies:** Generated from Solaris headers; tied to Solaris networking/filesystem/event APIs and unix package wrappers.
- **Integration role:** Critical translation layer for Solaris syscall contracts, including routing/BPF/poll/socket plus Solaris-unique facilities.
- **Risks:** Legacy/OS-specific interfaces (STREAMS, ports, `AT_FDCWD` value form) are easy to misuse if code assumes Linux/OpenBSD semantics; struct mismatch can break runtime IO controls.
- **Study notes:** Most platform-divergent file in this set; prioritize reviewing Solaris-only symbols before cross-platform refactors.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_zos_s390x.go`
- **Purpose:** z/OS `s390x` syscall type definitions for `unix`, explicitly **hand-edited** (not fully auto-generated).
- **Important symbols/config:** `//go:build zos && s390x`; comments note manual maintenance; includes z/OS-specific layouts (`Stat_LE_t`, `timeval_zos`, packed `Flock_t` caveat), Linux-compat-like extras (`EpollEvent`, `InotifyEvent`, `OpenHow`, `Siginfo`, SysV shm structs), and many fixed `Sizeof*` constants.
- **Dependencies:** Depends on manual synchronization with z/OS ABI/docs and surrounding unix wrappers; more maintenance-heavy than generated peers.
- **Integration role:** Enables z/OS syscall support path where generator automation is incomplete (`TODO: auto-generate`).
- **Risks:** Highest maintenance risk in group: hand-edited ABI file can drift silently; packed-struct warning indicates unsafe direct use pitfalls; mixed native/compat types increase confusion.
- **Study notes:** Treat as authoritative but fragile; when debugging z/OS behavior, verify each touched struct against current platform headers/docs before trusting assumptions.

