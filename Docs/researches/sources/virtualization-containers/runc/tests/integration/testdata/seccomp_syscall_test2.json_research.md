# Research: sources/virtualization-containers/runc/tests/integration/testdata/seccomp_syscall_test2.json

Source group: `group-037065-dc72a6ea24da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/tests/integration/testdata/.gitignore`
- **Purpose:** Ignore downloaded test rootfs/archive artifacts in this testdata directory.
- **Important symbols/config:** `busybox-*.tar.xz`, `debian-*.tar.xz`.
- **Dependencies:** Git ignore semantics; naming convention of integration test fixtures.
- **Integration role:** Keeps large/generated integration inputs out of version control while allowing tests to fetch/build them locally.
- **Risks:** Broad globbing could hide unexpectedly named files if they match these patterns.
- **Study notes:** Signals that integration tests likely use BusyBox/Debian tarballs as runtime fixtures.

## `sources/virtualization-containers/runc/tests/integration/testdata/dev_access_test.c`
- **Purpose:** Minimal probe binary to verify whether a device path is visible/access-checkable inside a container.
- **Important symbols/config:** Default target `"/dev/kmsg"`; optional `argv[1]` override; `access(..., F_OK)` existence check; returns `1` on failure.
- **Dependencies:** libc/POSIX (`access`, `perror`), Linux `/dev` behavior.
- **Integration role:** Used by integration tests to assert device allow/deny behavior (likely with cgroup/device/seccomp-related runtime config).
- **Risks:** `F_OK` only checks existence/accessibility metadata, not read/write capability; behavior can vary with mount namespace/device setup.
- **Study notes:** Good “canary” executable for policy tests because output is deterministic and exit code is simple.

## `sources/virtualization-containers/runc/tests/integration/testdata/seccomp_syscall_test1.c`
- **Purpose:** Validate fine-grained seccomp behavior: allowlist baseline, argument filtering (EQ/GT/MASKED), custom errno actions, and fallback-deny.
- **Important symbols/config:**
  - `raw(name, ...)` uses `syscall(SYS_...)` to bypass glibc wrapper normalization.
  - `syscall_assert(sval, rval)` compares effective negative errno and sets `exit_code = 32` on mismatch.
  - Checks key syscalls: `socket`, `process_vm_readv`, `process_vm_writev`, `ftruncate`, `dup3`, `unshare`, `setns`, and a fake syscall number (`1000`).
- **Dependencies:** Linux syscall ABI, kernel seccomp enforcement, errno constants, architecture syscall tables.
- **Integration role:** Executed under `seccomp_syscall_test1.json` to prove runc seccomp profile translation/enforcement correctness.
- **Risks:** Architecture/kernel differences can alter expected errno or syscall availability; assumes returned FDs `3/4` for successful `socket` calls.
- **Study notes:** The explicit raw-syscall approach is critical for testing `-ENOSYS`/filter errno paths reliably.

## `sources/virtualization-containers/runc/tests/integration/testdata/seccomp_syscall_test1.json`
- **Purpose:** Seccomp profile used to drive nuanced allow/deny outcomes for test1 binary.
- **Important symbols/config:**
  - `defaultAction: SCMP_ACT_ERRNO` (implicit default errno, typically `EPERM`).
  - Multi-arch coverage: `X86`, `X32`, `X86_64`, `AARCH64`, `ARM`.
  - Large baseline allowlist for common runtime syscalls.
  - Argument-conditional rules:
    - `dup3` allowed when arg0 `==1` or `>2`.
    - `ftruncate/ftruncate64` allowed only for arg0 `123456789` and arg1 `1337`.
    - `process_vm_readv` allowed for PID arg0 `100` or `9001`.
    - `process_vm_writev` returns custom `errnoRet: 55` for PID arg0 `1337` or `2020`.
    - `socket` and `clone` use `SCMP_CMP_MASKED_EQ`.
- **Dependencies:** libseccomp JSON schema/translation, kernel seccomp BPF semantics, syscall name support per arch.
- **Integration role:** Encodes expected branchy behavior that `seccomp_syscall_test1.c` asserts.
- **Risks:** Very large allowlist may mask unintended syscall exposure; cross-arch syscall naming/availability can drift.
- **Study notes:** This file is primarily a regression matrix for argument filtering semantics, not just a security-minimal profile.

## `sources/virtualization-containers/runc/tests/integration/testdata/seccomp_syscall_test2.c`
- **Purpose:** Verify default seccomp errno override behavior with a single syscall probe.
- **Important symbols/config:** Calls `chdir("/")`; expects failure with `errno == ENXIO`; success path is `EXIT_SUCCESS`; logs `got errno=%m` on mismatch.
- **Dependencies:** libc `chdir`, `errno`; `%m` formatter extension (GNU libc behavior).
- **Integration role:** Paired with test2 seccomp profile where `chdir` is intentionally not allowlisted and default errno is set to `6` (`ENXIO`).
- **Risks:** `%m` is non-portable outside glibc-like environments; test assumes seccomp intercepts before normal `chdir` success.
- **Study notes:** Very focused contract test for `defaultErrnoRet` propagation.

## `sources/virtualization-containers/runc/tests/integration/testdata/seccomp_syscall_test2.json`
- **Purpose:** Seccomp profile that denies non-allowlisted syscalls with a custom default errno (`ENXIO`).
- **Important symbols/config:**
  - `defaultAction: SCMP_ACT_ERRNO`
  - `defaultErrnoRet: 6` (ENXIO)
  - Same broad multi-arch syscall allowlist style as test1, but `chdir` is omitted.
- **Dependencies:** libseccomp profile loading and architecture-specific syscall resolution.
- **Integration role:** Creates the exact policy condition needed for `seccomp_syscall_test2.c` to observe `ENXIO` on `chdir`.
- **Risks:** Large allowlist maintenance burden; accidental addition/removal (especially `chdir`) changes test meaning.
- **Study notes:** Contrast with test1: this case validates default action errno behavior rather than per-syscall argument branching.

