# Research: sources/virtualization-containers/moby/integration/container/testdata/socketcall.c

Source group: `group-032713-9e3ec10c05f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/container/testdata/af_alg.c`

- **Purpose**: Minimal runtime probe for Linux `AF_ALG` crypto sockets; attempts a SHA-1 hash operation through kernel crypto API and reports success.
- **Important symbols/configuration**:
  - `AF_ALG`, `SOCK_SEQPACKET`, `struct sockaddr_alg`.
  - `salg_type = "hash"`, `salg_name = "sha1"` hardcode the algorithm class and digest.
  - Uses `accept()` on the bound algorithm socket to obtain an operation socket (`opfd`), then `write()` data and `read()` hash bytes.
- **Dependencies**:
  - Linux-specific header/API: `<linux/if_alg.h>`.
  - Kernel support for `AF_ALG` and available `sha1` implementation.
- **Integration role**:
  - Testdata helper binary for container integration tests, likely validating syscall/socket-family policy and kernel feature availability inside containerized execution.
  - Acts as a behavioral check (socket create/bind/accept/read/write path), not a correctness validator of digest content.
- **Risks / limitations**:
  - Does not verify returned hash bytes; only prints success if syscalls complete.
  - Ignores partial `write`/`read` handling and return lengths.
  - SHA-1 is legacy; chosen likely for broad kernel availability, not cryptographic recommendation.
- **Study notes**:
  - Demonstrates canonical `AF_ALG` flow: `socket -> bind(alg) -> accept(op socket) -> write payload -> read digest`.
  - Useful for understanding which seccomp/AppArmor profiles must permit algorithm sockets in container tests.

## FILE: `sources/virtualization-containers/moby/integration/container/testdata/af_vsock.c`

- **Purpose**: Minimal probe that checks whether an `AF_VSOCK` socket can be created.
- **Important symbols/configuration**:
  - `socket(AF_VSOCK, SOCK_STREAM, 0)` is the sole feature check.
  - Prints `"AF_VSOCK socket created"` on success.
- **Dependencies**:
  - Linux VSOCK API via `<linux/vm_sockets.h>`.
  - Host kernel and environment must expose VSOCK support.
- **Integration role**:
  - Lightweight capability test helper for container integration suites, likely used to verify whether `AF_VSOCK` is blocked/allowed by runtime policy.
- **Risks / limitations**:
  - Only tests socket creation; no bind/connect/data path coverage.
  - Success may not imply full VSOCK usability in the test environment.
- **Study notes**:
  - Good smoke test for syscall/policy gating of uncommon socket families with minimal side effects.

## FILE: `sources/virtualization-containers/moby/integration/container/testdata/socketcall.c`

- **Purpose**: Exercises the legacy i386 `socketcall` multiplexed syscall path via `int $0x80`, rather than modern direct `socket` syscall entry points.
- **Important symbols/configuration**:
  - `SYS_SOCKETCALL_I386 = 102`, `SYS_SOCKET = 1`.
  - Compile-time required macros: `-DSOCK_FAMILY=...` and `-DSOCK_TYPE=...`.
  - `MAP_32BIT` allocation for `args` because ia32 compat path truncates register values to 32-bit.
  - Inline asm: passes syscall number in `eax`, subcall in `ebx`, args pointer in `ecx`.
- **Dependencies**:
  - Linux/x86 compatibility behavior (`int 0x80`, ia32 compat handling).
  - `<sys/mman.h>` with `MAP_32BIT` support.
  - Toolchain/architecture compatibility for the inline assembly sequence.
- **Integration role**:
  - Specialized regression/security-policy test helper: validates that container/runtime syscall mediation handles old compat syscall paths, not just native syscall ABI.
  - Parameterization by socket family/type allows reuse across policy scenarios.
- **Risks / limitations**:
  - Architecture-specific; behavior may be irrelevant or fail on non-x86/without compat support.
  - `MAP_32BIT` is Linux/x86-64 specific and may be unavailable in some environments.
  - No `munmap`; acceptable for short-lived test process but still a deliberate omission.
- **Study notes**:
  - Highlights an important seccomp-testing pattern: verify alternate syscall entry mechanisms (`socketcall`) to avoid policy bypass gaps.
  - Negative syscall return handling is manual (`errno = -ret`), matching raw syscall conventions.

