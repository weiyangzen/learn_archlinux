# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/platform.go

Source group: `group-033062-4bcbace716c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/auxv.go`
- **Purpose**: Provides a small abstraction to read Linux auxiliary vector (`auxv`) tag/value pairs from Go runtime data.
- **Important symbols/config**
  - `auxvPairReader`: interface used by higher-level code (notably vDSO parsing) to iterate auxv entries.
  - `_AT_NULL` and `_AT_SYSINFO_EHDR`: key auxv tags for termination and vDSO base address discovery.
  - `auxvRuntimeReader.ReadAuxvPair()`: appends synthetic `(_AT_NULL,_AT_NULL)` terminator because runtime data lacks explicit sentinel.
  - `newAuxvRuntimeReader()`: Linux-gated construction via `internal.OnLinux` and `unix.Auxv()`.
- **Dependencies**: `github.com/cilium/ebpf/internal`, `github.com/cilium/ebpf/internal/unix`, `io`, `fmt`.
- **Integration role**: Feeds auxv scanning logic in `vdso.go` (`vdsoMemoryAddress`) without directly coupling that logic to `unix.Auxv()`.
- **Risks**
  - EOF condition uses `len(data)+2`; this permits two synthetic null reads before EOF (likely harmless, but non-obvious).
  - Assumes `unix.Auxv()` shape remains `[][2]uintptr`.
- **Study notes**: This file is an adapter layer; behavior around synthetic terminator is critical for robust auxv traversal.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/doc.go`
- **Purpose**: Package-level documentation marker.
- **Important symbols/config**: Declares package intent: Linux-specific wrappers around internal `unix`.
- **Dependencies**: None beyond package declaration.
- **Integration role**: Documentation only; no runtime behavior.
- **Risks**: None.
- **Study notes**: Confirms package boundary/intent for the rest of files in this directory.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/kconfig.go`
- **Purpose**: Locates an accessible kernel config file for the running host.
- **Important symbols/config**
  - `FindKConfig()`: lookup order:
    1. `/boot/config-<KernelRelease()>`
    2. `/proc/config.gz`
- **Dependencies**: `KernelRelease()` from `version.go`, `os.Open`, `fmt`.
- **Integration role**: Supplies kernel config source for feature/capability checks elsewhere in eBPF tooling.
- **Risks**
  - No gzip handling here; caller must interpret `/proc/config.gz`.
  - Path assumptions may fail in containers/minimal images/chroot.
  - Error omits underlying open errors (only summary message).
- **Study notes**: Lookup order is practical and distro-oriented; fallback behavior is explicit.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/platform.go`
- **Purpose**: Maps Go architecture to Linux syscall wrapper symbol prefix.
- **Important symbols/config**
  - `PlatformPrefix()`: switch on `runtime.GOARCH`, e.g. `amd64 -> "__x64_"`, `arm64 -> "__arm64_"`.
  - Returns `""` for unknown architectures.
- **Dependencies**: `runtime`.
- **Integration role**: Likely used when resolving kernel-exposed symbol names (kprobe/syscall naming conventions).
- **Risks**
  - Unknown/new arch silently yields empty prefix; downstream code must handle this safely.
  - Mapping correctness must track kernel/libbpf conventions.
- **Study notes**: Pure mapping utility; correctness is policy-sensitive to arch naming conventions.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/statfs.go`
- **Purpose**: Returns filesystem magic/type (`statfs.Type`) for a path with correct cross-arch sign handling.
- **Important symbols/config**
  - `FSType(path string) (int64, error)`.
  - 32-bit fix: casts through `uint32` to avoid sign extension for negative int32-encoded magic values.
- **Dependencies**: `internal/unix.Statfs`, `unsafe.Sizeof`.
- **Integration role**: Supports filesystem-type checks relevant to BPF filesystem behaviors (e.g., BPFFS detection).
- **Risks**
  - Uses `unsafe.Sizeof` on platform struct field; relies on stable generated type layout.
  - Caller must provide valid path and handle permission errors.
- **Study notes**: The 32-bit conversion comment is key; without it, fs magic comparisons can break.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/vdso.go`
- **Purpose**: Reads `LINUX_VERSION_CODE` from the in-memory vDSO ELF notes of the current process.
- **Important symbols/config**
  - `vdsoVersion()`: orchestration (`auxv` -> vDSO address -> `/proc/self/mem` -> ELF note parse).
  - `vdsoMemoryAddress(r auxvPairReader)`: scans for `_AT_SYSINFO_EHDR`, stops on `_AT_NULL`, returns `errAuxvNoVDSO` if absent.
  - `vdsoLinuxVersionCode(r io.ReaderAt)`: parses `SHT_NOTE` sections and selects note `{name:"Linux", DescSize:4, Type:0}` as version code.
  - `elfNoteHeader`: local structure for note parsing.
- **Dependencies**: `debug/elf`, `encoding/binary`, `os`, `io`, `math`, `errors`, internal ELF helpers (`internal.NewSafeELFFile`, `internal.Align`), `unix.ByteSliceToString`.
- **Integration role**: Core kernel version detection mechanism used by `version.go` without shelling out or parsing uname version semantics.
- **Risks**
  - Depends on `/proc/self/mem` accessibility and procfs presence.
  - Strict note matching (`name == "Linux"`, `Type == 0`, desc size 4) may fail on unusual vDSO note layouts.
  - Any auxv or ELF parse failure propagates to kernel version detection.
- **Study notes**: This is the most security/robustness-sensitive part; it intentionally avoids unsafe pointer tricks and uses bounded/parsing APIs.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/linux/version.go`
- **Purpose**: Exposes kernel release string and parsed kernel version for current runtime.
- **Important symbols/config**
  - `KernelVersion = sync.OnceValues(detectKernelVersion)`: memoized lazy detection.
  - `detectKernelVersion()`: converts vDSO code via `internal.NewVersionFromCode`.
  - `KernelRelease()`: `unix.Uname` + `uname.Release` string conversion.
- **Dependencies**: `sync`, `fmt`, `internal`, `internal/unix`, and `vdsoVersion()` from `vdso.go`.
- **Integration role**: Shared source of truth for kernel identity used by config/path lookup (`kconfig.go`) and feature gating likely elsewhere.
- **Risks**
  - If first `KernelVersion()` call fails, `sync.OnceValues` semantics keep that result cached (persistent failure unless process restarts).
  - `KernelRelease()` returns distro-specific string; consumers must not assume strict semantic-version format.
- **Study notes**: Split between numeric version code path (vDSO-based) and textual release path (`uname`) is intentional and complementary.

