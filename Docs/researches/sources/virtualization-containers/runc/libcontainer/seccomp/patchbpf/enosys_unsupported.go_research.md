# Research: sources/virtualization-containers/runc/libcontainer/seccomp/patchbpf/enosys_unsupported.go

Source group: `group-037046-e8311b0df1de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/libcontainer/seccomp/patchbpf/doc.go`

### Purpose
Defines package intent: `patchbpf` patches libseccomp-generated classic BPF filters so unknown/new syscalls are handled with `-ENOSYS` semantics instead of harsher default behavior.

### Important symbols/configuration
- Package declaration only.
- Documents scope: unknown syscall and `ENOSYS` handling improvements.

### Dependencies
- None in this file.

### Integration role
- Top-level package documentation for seccomp patching logic implemented in `enosys_linux.go`.

### Risks
- None directly; accuracy of this comment matters for maintainability/discoverability.

### Study notes
- Use this as the conceptual entrypoint before reading generator/assembler logic in `enosys_linux.go`.


## FILE: `sources/virtualization-containers/runc/libcontainer/seccomp/patchbpf/enosys_linux.go`

### Purpose
Implements Linux+cgo+seccomp runtime patching pipeline:
1. Export libseccomp cBPF.
2. Disassemble program.
3. Prepend an architecture-aware `-ENOSYS` stub for out-of-range/unknown syscalls.
4. Reassemble and load into kernel with correct seccomp flags.

### Important symbols/configuration
- Build tag: `//go:build cgo && seccomp` (Linux-only behavior file paired with unsupported stub file).
- C constants bridge:
  - `C_ACT_ERRNO_ENOSYS`, `SECCOMP_SET_MODE_FILTER`, `SECCOMP_FILTER_FLAG_*`.
  - `AUDIT_ARCH_*` set, including fallback definitions for `RISCV64` and `LOONGARCH64`.
- Core functions:
  - `isAllowAction`: treats `Allow`, `Log`, `Trace` as permissive defaults (skip ENOSYS stub).
  - `parseProgram` + `disassembleFilter`: export/read/disassemble seccomp-generated BPF safely.
  - `scmpArchToAuditArch`: maps libseccomp arch enums to kernel audit arch values.
  - `findLastSyscalls`: per-arch max syscall discovery from config rules.
  - `generateEnosysStub`: builds prependable BPF jump program handling:
    - generic “syscall > max -> ENOSYS”
    - x86_64 vs x32 split (bit 30)
    - s390/s390x multiplex syscall `0` special case.
  - `generatePatch`: decides whether patching is needed.
  - `enosysPatchFilter`: prepends patch to original filter and assembles.
  - `filterFlags`: recovers libseccomp feature bits by API level.
  - `sysSeccompSetFilter`: loads via `prctl` (flags=0) or `seccomp` syscall (flags!=0), returns listener fd when notify is used.
  - `PatchAndLoad`: public orchestration API.
- Key constants:
  - `retErrnoEnosys`, `bpfSizeofInt=4`, `s390xMultiplexSyscall=0`.

### Dependencies
- External:
  - `github.com/seccomp/libseccomp-golang`
  - `golang.org/x/net/bpf`
  - `golang.org/x/sys/unix`
  - `github.com/sirupsen/logrus`
- Internal:
  - `github.com/opencontainers/runc/libcontainer/configs`
- cgo dependency on `libseccomp` and kernel seccomp headers.

### Integration role
- Sits between OCI seccomp config and kernel filter load path.
- Preserves libseccomp-generated rules but adds forward-compat behavior for newer syscalls to reduce false `EPERM` style denials.
- Handles seccomp notify listener fd propagation when `Notify` action is present.

### Risks
- Heuristic max-syscall approach is acknowledged as imperfect (`FIXME`): out-of-order syscall-number additions can misclassify.
- Jump-distance complexity (8-bit short jumps vs long-jump fallback) is delicate; bugs here can alter filter semantics.
- Architecture mapping drift risk as new arch/ABI behavior appears.
- Relies on host-endian export parsing and exact seccomp data layout assumptions (`sizeof(int)==4`).
- If config omits arches, implicit native-arch injection changes behavior intentionally but may surprise consumers.

### Study notes
- Read `generateEnosysStub` with a control-flow sketch; it is the algorithmic core.
- Track two dimensions carefully: `linuxAuditArch` branch selection and per-ABI syscall thresholds (`amd64` vs `x32`).
- Compare with tests to understand intended behavior boundaries and special cases.


## FILE: `sources/virtualization-containers/runc/libcontainer/seccomp/patchbpf/enosys_linux_test.go`

### Purpose
Validates ENOSYS patch behavior across architectures/actions and guards against disassembly deadlock with very large filters.

### Important symbols/configuration
- Build tag: `//go:build cgo && seccomp`.
- Test scaffolding:
  - `seccompData` mock payload struct (mirrors seccomp_data fields used by BPF).
  - `mockSyscallPayload`: emits big-endian payload for Go BPF VM expectations.
  - `retFallthrough`: sentinel return value to detect stub pass-through.
  - `mockFilter`: builds VM from generated patch + sentinel return.
  - `fakeConfig`: synthetic seccomp config generator.
- Coverage:
  - `TestEnosysStub_SingleArch`
  - `TestEnosysStub_MultiArch`
  - `TestDisassembleHugeFilterDoesNotHang`
- Test data:
  - `testArches` includes many arch strings plus `"native"` sentinel case.
  - `testActions`: allow/log/errno/kill behavior matrix.

### Dependencies
- `testing`, `bytes`, `encoding/binary`, `fmt`
- `github.com/seccomp/libseccomp-golang`
- `golang.org/x/net/bpf`
- `github.com/opencontainers/runc/libcontainer/configs`
- package internals (`generatePatch`, `scmpArchToAuditArch`, constants).

### Integration role
- Serves as executable spec for expected patch semantics:
  - permissive default action skips stub effect,
  - configured/non-configured arch handling,
  - future syscall ENOSYS behavior,
  - s390 multiplex workaround correctness.
- Regression protection for pipe/disassembly concurrency path.

### Risks
- Endianness mismatch is intentionally handled in tests; easy to break if assumptions change.
- Broad combinatorial test loops may be slow/flaky on constrained CI if libseccomp arch support differs.
- Uses live libseccomp syscall name lookups; portability depends on host/libseccomp capabilities.

### Study notes
- Good file to derive behavioral truth table before modifying generator logic.
- The huge-filter test indicates prior/possible hang risk around `ExportBPF` pipe consumption.


## FILE: `sources/virtualization-containers/runc/libcontainer/seccomp/patchbpf/enosys_unsupported.go`

### Purpose
Provides package presence on unsupported build targets (`!linux || !cgo || !seccomp`) without Linux implementation.

### Important symbols/configuration
- Build tag excludes Linux+cgo+seccomp environment.
- Empty package file (no functions/constants).

### Dependencies
- None.

### Integration role
- Keeps build graph consistent across platforms and feature-disabled builds; real functionality resides in Linux-tagged files.

### Risks
- If callers expect `PatchAndLoad` on unsupported builds, missing implementation must be handled elsewhere (not shown in provided chunk).

### Study notes
- Check sibling files in package for build-tag-complete API coverage (stubs/wrappers) when auditing cross-platform behavior.

