# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/platform.go

Source group: `group-037082-cf32cc16bcff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/auxv.go`
- **Purpose:** Provides a small reader abstraction for AUXV (process auxiliary vector) and a runtime-backed implementation.
- **Important symbols/config:**
  - `auxvPairReader` interface (`ReadAuxvPair`, `Close`) decouples AUXV source from consumers.
  - `_AT_NULL` and `_AT_SYSINFO_EHDR` constants mirror Linux auxvec tags.
  - `newAuxvRuntimeReader()` gates on `internal.OnLinux` and pulls AUXV via `unix.Auxv()`.
- **Dependencies:** `github.com/cilium/ebpf/internal`, `github.com/cilium/ebpf/internal/unix`, `io`, `fmt`.
- **Integration role:** Feeds AUXV iteration to vDSO address discovery (`vdsoMemoryAddress` in `vdso.go`).
- **Risks:** `ReadAuxvPair` returns synthesized `_AT_NULL` at end; current bound (`len+2`) yields an extra terminal null pair. Usually harmless, but subtle iterator behavior to keep in mind.
- **Study notes:** This file intentionally avoids direct `/proc` parsing and wraps runtime-provided AUXV for portability within Linux builds.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/doc.go`
- **Purpose:** Package-level doc marker for `internal/linux`.
- **Important symbols/config:** Only package comment; no runtime logic.
- **Dependencies:** None beyond package declaration.
- **Integration role:** Declares the package intent: Linux-specific wrappers around `internal/unix`.
- **Risks:** None.
- **Study notes:** Useful orientation point when tracing vendored `cilium/ebpf` internals.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/kconfig.go`
- **Purpose:** Locates a kernel config file on host.
- **Important symbols/config:**
  - `FindKConfig()` tries `/boot/config-<KernelRelease()>`, then `/proc/config.gz`.
- **Dependencies:** `KernelRelease()` from `version.go`, `os.Open`, `fmt`.
- **Integration role:** Supports feature/config probing workflows that need kernel build options.
- **Risks:** Returns `/proc/config.gz` as raw file handle (compressed content); callers must handle gzip decoding. Also assumes conventional file locations.
- **Study notes:** Fallback order prefers per-release static config, then procfs-exported config.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/platform.go`
- **Purpose:** Maps Go architecture names to Linux syscall wrapper symbol prefixes.
- **Important symbols/config:**
  - `PlatformPrefix()` switch on `runtime.GOARCH`.
  - Examples: `amd64 -> "__x64_"`, `arm64 -> "__arm64_"`, unknown -> `""`.
- **Dependencies:** `runtime`.
- **Integration role:** Likely used when resolving kernel-side wrapper symbol names (e.g., tracing/probe attach logic).
- **Risks:** Missing/unknown arch returns empty prefix, which can degrade symbol matching silently if not validated upstream.
- **Study notes:** Mapping references Go syslist and libbpf conventions; this is compatibility glue.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/statfs.go`
- **Purpose:** Returns filesystem type (`statfs.Type`) in a consistent `int64` form.
- **Important symbols/config:**
  - `FSType(path string)` calls `unix.Statfs`.
  - 32-bit arch fix: cast through `uint32` before `int64` to avoid sign extension.
- **Dependencies:** `github.com/cilium/ebpf/internal/unix`, `unsafe`.
- **Integration role:** Normalizes fs type checks across architectures (important for BPF filesystem detection logic).
- **Risks:** Architecture-sensitive correctness; this code explicitly mitigates common 32-bit sign bug.
- **Study notes:** Good example of low-level cross-arch hygiene in vendored runtime checks.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/vdso.go`
- **Purpose:** Extracts `LINUX_VERSION_CODE` from the process vDSO ELF notes.
- **Important symbols/config:**
  - `vdsoVersion()` orchestrates: AUXV read -> vDSO address lookup -> `/proc/self/mem` section reader -> ELF note parse.
  - `vdsoMemoryAddress()` scans auxv for `_AT_SYSINFO_EHDR`.
  - `vdsoLinuxVersionCode()` parses `SHT_NOTE` sections and returns descriptor for note `name=="Linux"`, `DescSize==4`, `Type==0`.
  - `errAuxvNoVDSO` sentinel.
- **Dependencies:** `debug/elf`, `encoding/binary`, `io`, `os`, `math`, `errors`, plus `internal` and `internal/unix`.
- **Integration role:** Core kernel-version detection mechanism used by `version.go` (`KernelVersion`).
- **Risks:** Depends on `/proc/self/mem` availability and valid vDSO layout; restricted proc/mem access or unusual environments can break detection. Note parsing reads potentially large aligned name/desc lengths, so malformed ELF robustness depends partly on `internal.NewSafeELFFile`.
- **Study notes:** Chooses vDSO note parsing instead of uname-based version parsing for a numeric, machine-friendly kernel code path.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/linux/version.go`
- **Purpose:** Exposes kernel release/version helpers.
- **Important symbols/config:**
  - `KernelVersion = sync.OnceValues(detectKernelVersion)` caches detection result.
  - `detectKernelVersion()` uses `vdsoVersion()` then `internal.NewVersionFromCode`.
  - `KernelRelease()` wraps `uname(2)` and returns `utsname.release`.
- **Dependencies:** `sync`, `fmt`, `internal`, `internal/unix`.
- **Integration role:** Shared source of kernel identity for downstream capability checks and path construction (`kconfig.go`).
- **Risks:** `KernelVersion` can fail in constrained environments where vDSO/proc access is atypical; cached failure/success semantics persist for process lifetime.
- **Study notes:** Distinguishes two concepts: semantic release string (`KernelRelease`) vs numeric version code (`KernelVersion`).

