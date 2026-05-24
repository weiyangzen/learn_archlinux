# Research: sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/seccomp_linux.go

Source group: `group-033764-a2a093c5afd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/LICENSE](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/LICENSE)
- **Purpose:** Standard Apache License 2.0 text governing this vendored seccomp profile package.
- **Important terms/configuration:** Grants copyright + patent rights; requires preserving license/notice/attribution; includes patent-termination clause on litigation.
- **Dependencies:** Legal dependency for redistribution/compliance, not runtime code.
- **Integration role:** Enables Moby to vendor and redistribute `github.com/moby/profiles/seccomp` in-tree.
- **Risks:** Compliance risk if NOTICE/license propagation is missed during repackaging.
- **Study notes:** If this repo redistributes binaries/images, verify license aggregation pipeline includes Apache-2.0 notices for vendored components.

### [sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/default.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/default.json)
- **Purpose:** Data-only default seccomp profile (deny-by-default, allowlist with conditional rules).
- **Important symbols/configuration:**  
  - `defaultAction: SCMP_ACT_ERRNO`, `defaultErrnoRet: 1` (EPERM-like deny behavior).  
  - `archMap` expands primary arch to sub-arches.  
  - `syscalls` entries support `action`, arg filters (`SCMP_CMP_*`), and conditional `includes/excludes` by `arches`, `caps`, `minKernel`.
- **Dependencies:** Consumed by `LoadProfile`/`setupSeccomp`; schema aligns with OCI seccomp concepts plus Moby extensions (`archMap`, conditional filters).
- **Integration role:** Serves as JSON representation for engine/runtime policy input; mirrors Go-built default profile behavior.
- **Risks:**  
  - Drift risk vs `default_linux.go` if manually edited.  
  - Security posture shifts with syscall additions (many modern syscalls already allowlisted).  
  - Socket-family filter logic depends on numeric AF assumptions.
- **Study notes:** Compare generated JSON vs `DefaultProfile()` output regularly; test across kernel/libseccomp versions and capability sets.

### [sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/default_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/default_linux.go)
- **Purpose:** Programmatic definition of Moby’s default seccomp profile.
- **Important symbols/configuration:**  
  - `DefaultProfile() *Seccomp` builds allowlist + conditional rules.  
  - Compile-time AF invariants ensure `AF_ALG`/`AF_VSOCK` spacing used by socket arg filters.  
  - `nosys := unix.ENOSYS` for `clone3` denial in non-`CAP_SYS_ADMIN` contexts.  
  - `arches()` maps OCI arch + sub-arches.
- **Dependencies:** `specs-go` (OCI seccomp structs/actions), `x/sys/unix` (constants and errno values), local `Seccomp/Syscall/Filter` types.
- **Integration role:** Primary source of truth for default policy used by `GetDefaultProfile`; likely generator input for `default.json`.
- **Risks:**  
  - Large syscall list maintenance burden; new kernel syscalls can cause breakage if absent.  
  - Capability-gated sensitive calls (`mount`, `bpf`, `perf_event_open`, `ptrace`) must stay tightly reviewed.  
  - 32-bit `socketcall` caveat explicitly noted: direct `socket` arg filters don’t fully constrain x86 socketcall path.
- **Study notes:** Review comments tagging kernel/libseccomp minimums; they indicate compatibility boundaries and upgrade pressure points.

### [sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/kernel_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/kernel_linux.go)
- **Purpose:** Host kernel version detection/parsing for conditional seccomp rule inclusion.
- **Important symbols/configuration:**  
  - `getKernelVersion()` caches via `sync.Once`.  
  - `parseRelease()` extracts `<kernel>.<major>` only (ignores patch/suffix).  
  - `kernelGreaterEqualThan()` compares host against `MinKernel`.
- **Dependencies:** `unix.Uname` for kernel release; `fmt.Sscanf` parsing.
- **Integration role:** Used by `setupSeccomp` to apply `includes.minKernel` / `excludes.minKernel`.
- **Risks:**  
  - If `unix.Uname` fails, error propagates and profile setup can fail.  
  - Coarse version matching (major.minor only) may over-approximate feature availability on distro-backported kernels.
- **Study notes:** Behavior is intentionally permissive across distro suffix formats; validate this assumption against target distro kernels.

### [sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/seccomp.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/seccomp.go)
- **Purpose:** Core data model for extended seccomp profile schema and JSON (un)marshalling.
- **Important symbols/configuration:**  
  - `Seccomp` embeds `specs.LinuxSeccomp` and adds `ArchMap` + extended `Syscalls`.  
  - `Syscall` adds compatibility `Name` (deprecated), `Comment`, and conditional `Includes/Excludes`.  
  - `Filter` supports `Caps`, `Arches`, `MinKernel`.  
  - `KernelVersion` custom JSON string format `<kernel>.<major>` with validation.
- **Dependencies:** `encoding/json`, `strconv`, `strings`, `specs-go`.
- **Integration role:** Shared schema layer between JSON profiles and runtime profile synthesis in `seccomp_linux.go`.
- **Risks:**  
  - Strict kernel-version parser rejects malformed inputs; profile load fails fast.  
  - `ParseUint(..., 8)` bounds each component to 0..255 (intentional but restrictive).
- **Study notes:** Deprecated `name` support is still live; migration tooling should prefer `names` to avoid ambiguity.

### [sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/seccomp_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/profiles/seccomp/seccomp_linux.go)
- **Purpose:** Converts extended seccomp config into OCI runtime `LinuxSeccomp` after host/container-context filtering.
- **Important symbols/configuration:**  
  - `GetDefaultProfile` and `LoadProfile` entrypoints.  
  - `setupSeccomp` enforces schema constraints (`architectures` vs `archMap`, `name` vs `names`).  
  - Filters syscalls by arch/caps/min-kernel include/exclude logic, then appends `LinuxSyscall` rules.
  - Arch mapping tables: `goToNative` (GOARCH→libseccomp arch string), `nativeToSeccomp` (libseccomp arch string→OCI arch).
- **Dependencies:** `runtime.GOARCH`, `slices.Contains`, OCI spec types, kernel version helpers.
- **Integration role:** Central runtime adapter used before handing profile to OCI runtime (runc/containerd path downstream).
- **Risks:**  
  - Assumes `rs.Process.Capabilities.Bounding` exists; nil `Process`/`Capabilities` would panic.  
  - Potential arch-map mismatch: `goToNative["loong64"] = "loongarch64"` while `nativeToSeccomp` key is `"loong64"`; this can prevent `ArchMap` expansion on loong64.  
  - Filtering depends on host GOARCH/native labels, so naming inconsistencies can silently alter applied policy.
- **Study notes:** Add tests for nil/partial `specs.Spec` and each arch mapping pair; especially loong64 and less-common MIPS variants.

