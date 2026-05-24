# Research: sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/endian_be.go

Source group: `group-028707-a6f18671ed92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/auxv.go`
- **Purpose:** Provides an `auxv` reader abstraction and a runtime-backed implementation to read ELF auxiliary vector key/value pairs safely.
- **Important symbols/config:** `auxvPairReader`, `_AT_NULL`, `_AT_SYSINFO_EHDR`, `runtime_getAuxv` (via `//go:linkname`), `auxvRuntimeReader.ReadAuxvPair`, `newAuxvRuntimeReader`.
- **Dependencies:** `io`, `errors`, Go runtime internal symbol `runtime.getAuxv`.
- **Integration role:** Feeds vDSO discovery (`vdso.go`) by exposing auxv entries, including synthetic trailing `(_AT_NULL, _AT_NULL)`.
- **Risks:** `go:linkname` depends on runtime internals; malformed odd-length runtime auxv fails hard; subtle EOF behavior relies on manual terminator logic.
- **Study notes:** Understand why runtime auxv omits terminal pair and how this file normalizes behavior for generic auxv consumers.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/buffer.go`
- **Purpose:** Reuses `bytes.Buffer` instances to reduce allocations.
- **Important symbols/config:** `bytesBufferPool`, `NewBuffer(buf []byte)`, `PutBuffer`.
- **Dependencies:** `bytes`, `sync.Pool`.
- **Integration role:** Internal hot-path utility for temporary buffering with explicit lifecycle (`NewBuffer`/`PutBuffer`).
- **Risks:** Misuse (forgetting `PutBuffer`) reduces pooling benefit; consumers must not retain pooled buffer across reuse boundaries.
- **Study notes:** Pattern intentionally reinitializes buffer value (`*wr = *bytes.NewBuffer(...)`) to reset state and backing reference semantics.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/deque.go`
- **Purpose:** Generic ring-buffer deque with push/pop/shift and dynamic growth.
- **Important symbols/config:** `Deque[T]` fields (`read`, `write`, `mask`), `Grow`, `Reset`, `Push`, `Pop`, `Shift`.
- **Dependencies:** `math/bits` for power-of-two capacity sizing.
- **Integration role:** Reusable internal queue primitive where O(1) amortized ends operations are needed.
- **Risks:** Not concurrency-safe; overflow panic path in `Grow`; correctness depends on power-of-two mask invariants.
- **Study notes:** Growth copies wrapped segments around `pivot`; capacity minimum is 8 to avoid tiny ring churn.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/elf.go`
- **Purpose:** Wraps `debug/elf` parsing with panic recovery to convert parser panics into errors.
- **Important symbols/config:** `SafeELFFile`, `NewSafeELFFile`, `OpenSafeELFFile`, safe `Symbols`, `DynamicSymbols`, `SectionsByType`.
- **Dependencies:** `debug/elf`, `io`, `fmt`.
- **Integration role:** Defensive ELF parsing layer used by vDSO/kernel version extraction and likely other loader paths.
- **Risks:** Only wrapped methods are panic-safe; direct access through embedded `*elf.File` can bypass guardrails.
- **Study notes:** Panic-to-error conversion is deliberate mitigation for known unresolved `debug/elf` bugs.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/endian_be.go`
- **Purpose:** Build-tag-selected definition of host native endianness for big-endian architectures.
- **Important symbols/config:** Build tags for BE arches; `NativeEndian = binary.BigEndian`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Compile-time architecture switch consumed by binary parsing/writing code in internal package.
- **Risks:** Tag drift with Go arch list could misclassify future ports.
- **Study notes:** Paired with `endian_le.go`; exactly one should compile per target.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/endian_le.go`
- **Purpose:** Build-tag-selected definition of host native endianness for little-endian architectures.
- **Important symbols/config:** Build tags for LE arches; `NativeEndian = binary.LittleEndian`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Counterpart to BE file; provides unified `NativeEndian` symbol.
- **Risks:** Same arch-tag maintenance risk as BE variant.
- **Study notes:** Verify target architecture appears in exactly one endian file.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/errors.go`
- **Purpose:** Normalizes eBPF verifier logs into structured errors with concise summaries and rich formatting modes.
- **Important symbols/config:** `ErrorWithLog`, `VerifierError` (`Cause`, `Log`), `includePreviousLine`, custom `Format` for `%v` with `+/-` and width behavior.
- **Dependencies:** `bytes`, `strings`, `fmt`, `io`.
- **Integration role:** Core user-facing diagnostics path when program load/verification fails.
- **Risks:** Summary heuristics may omit useful context; formatter has strict BADFLAG/BADWIDTH behavior that callers must use correctly.
- **Study notes:** Last-line-focused summarization plus context-line heuristic balances brevity and debuggability.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/feature.go`
- **Purpose:** Concurrency-safe feature probing framework with caching and standardized unsupported errors.
- **Important symbols/config:** `ErrNotSupported`, `UnsupportedFeatureError`, `FeatureTest`/`FeatureTestFn`, `NewFeatureTest`, `FeatureMatrix`, `FeatureCache`.
- **Dependencies:** `sync`, `errors`, `fmt`, internal `Version` parsing.
- **Integration role:** Central mechanism to gate eBPF capabilities by kernel support while avoiding repeated probe cost.
- **Risks:** Non-conclusive probe errors are intentionally uncached and may repeat; wrong version strings break unsupported-path wrapping.
- **Study notes:** Distinguishes three states: supported, unsupported (cached), probe-execution failure (not cached).

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/io.go`
- **Purpose:** IO helpers for buffered section reads, zero-validation sink, gzip read-all, numeric file parsing, and memoized numeric reads.
- **Important symbols/config:** `NewBufferedSectionReader`, `DiscardZeroes`, `ReadAllCompressed`, `ReadUint64FromFile`, `ReadUint64FromFileOnce`, global cache map with RWMutex.
- **Dependencies:** `bufio`, `io`, `os`, `filepath`, `compress/gzip`, `fmt`, `bytes`, `sync`.
- **Integration role:** Supports ELF/subsection parsing efficiency and runtime/kernel/sysfs-style file value ingestion.
- **Risks:** Global memoization can return stale values if files change; cache is unbounded by key cardinality.
- **Study notes:** Buffer size capped to page size to balance syscall reduction and memory footprint.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/math.go`
- **Purpose:** Small generic integer helpers for alignment and power-of-two checks.
- **Important symbols/config:** `Align[I constraints.Integer]`, `IsPow[I constraints.Integer]`.
- **Dependencies:** `golang.org/x/exp/constraints`.
- **Integration role:** Shared arithmetic utility, notably used in ELF note parsing alignment logic.
- **Risks:** `Align` assumes non-zero positive alignment; callers must validate inputs.
- **Study notes:** Generic helpers reduce duplicate int/uint-specific implementations across internal package.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/output.go`
- **Purpose:** Output/codegen utilities for identifier normalization, Go source formatting, and type-name extraction.
- **Important symbols/config:** `Identifier`, `WriteFormatted`, `GoTypeName`.
- **Dependencies:** `go/format`, `go/scanner`, `unicode`, `reflect`, `bytes`, `strings`, `io`, `errors`.
- **Integration role:** Likely supports generated bindings/output where C names and Go formatting need normalization.
- **Risks:** `Identifier` can collapse/strip characters unexpectedly for edge-case names; generic type name limitations noted in comment.
- **Study notes:** `WriteFormatted` enriches syntax errors with offending source line snippets for debugging codegen output.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/pinning.go`
- **Purpose:** Handles BPF object pin/unpin lifecycle on bpffs, including path move semantics.
- **Important symbols/config:** `Pin`, `Unpin`, `FSType` check vs `unix.BPF_FS_MAGIC`, `sys.ObjPin`, `unix.Renameat2(..., RENAME_NOREPLACE)`, `runtime.KeepAlive(fd)`.
- **Dependencies:** `os`, `filepath`, `runtime`, internal `sys`, internal `unix`, `FSType` helper.
- **Integration role:** Critical persistence operation for pinned maps/programs in eBPF workflows.
- **Risks:** Racy filesystem state can trigger fallback re-pin path; strict bpffs validation rejects non-bpffs paths.
- **Study notes:** Move path prefers rename-no-replace for atomicity and safety, with recovery for desynchronized internal state.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/platform.go`
- **Purpose:** Maps `GOARCH` to Linux syscall wrapper symbol prefixes.
- **Important symbols/config:** `PlatformPrefix()` switch table (`__x64_`, `__arm64_`, etc.).
- **Dependencies:** `runtime`.
- **Integration role:** Used when resolving architecture-specific kernel symbol naming conventions.
- **Risks:** Unknown/new architectures fall back to empty string, potentially reducing symbol match success.
- **Study notes:** Mapping references both Go arch list and libbpf behavior; keep updated with upstream arch additions.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/prog.go`
- **Purpose:** Defines minimum valid packet-like context buffer for program test/run helpers.
- **Important symbols/config:** `EmptyBPFContext = make([]byte, 15)` with kernel behavior rationale in comments.
- **Dependencies:** None beyond language runtime.
- **Integration role:** Safe default input context for `Program.{Run,Benchmark,Test}` call paths.
- **Risks:** Kernel assumptions could change; fixed length is tied to documented/tested net/bpf behavior.
- **Study notes:** Encodes nuanced kernel constraints (ETH_HLEN and non-empty post-L2 strip) into a reusable constant.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/statfs.go`
- **Purpose:** Reads filesystem type for a path with 32-bit sign-extension correction.
- **Important symbols/config:** `FSType(path string)`, cast-through-`uint32` when `statfs.Type` is 4 bytes.
- **Dependencies:** `unsafe`, internal `unix.Statfs`.
- **Integration role:** Supports bpffs validation in pinning and similar filesystem-sensitive operations.
- **Risks:** Low-level type-size branching must remain correct across supported platforms.
- **Study notes:** Fix avoids negative int32 interpretation issues for magic constants on 32-bit arches.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/vdso.go`
- **Purpose:** Extracts kernel `LINUX_VERSION_CODE` from the process vDSO ELF notes.
- **Important symbols/config:** `vdsoVersion`, `vdsoMemoryAddress`, `vdsoLinuxVersionCode`, `elfNoteHeader`, `errAuxvNoVDSO`, auxv tags `_AT_SYSINFO_EHDR`/`_AT_NULL`.
- **Dependencies:** `os` (`/proc/self/mem`), `io`, `math`, `debug/elf`, `encoding/binary`, internal auxv reader, `NewSafeELFFile`, `Align`, `unix.ByteSliceToString`.
- **Integration role:** Primary kernel version detection backend for feature gating/version logic.
- **Risks:** Depends on Linux procfs and vDSO layout assumptions; malformed ELF notes can break detection; permission/environment constraints around `/proc/self/mem`.
- **Study notes:** Robust scanning across all SHT_NOTE sections; only accepts note `name=="Linux"`, `DescSize==4`, `Type==0`.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/version.go`
- **Purpose:** Version model/parsing/comparison plus kernel-version detection and release-string retrieval.
- **Important symbols/config:** `Version [3]uint16`, `NewVersion`, `NewVersionFromCode`, `Less`, `Kernel()`, `MagicKernelVersion`, cached `KernelVersion = sync.OnceValues(...)`, `KernelRelease`.
- **Dependencies:** `fmt`, `sync`, internal `unix`, `vdsoVersion`.
- **Integration role:** Shared foundation for feature checks (`feature.go`), compatibility checks, and kernel-conditional behavior.
- **Risks:** `NewVersion` accepts only `major.minor[.patch]`; kernel code packing truncates to 8-bit components by design.
- **Study notes:** `Kernel()` intentionally clamps sublevel >255 for historical kernel behavior compatibility (4.4/4.9 quirk).

