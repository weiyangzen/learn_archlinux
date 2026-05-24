# Research: sources/virtualization-containers/moby/contrib/syscall-test/Dockerfile

Source group: `group-032382-f793705b2faf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/Dockerfile`

- **Purpose**: Builds a minimal Debian-based image that compiles a suite of static syscall test binaries used to probe namespace, privilege, and socket-related kernel behavior.
- **Important symbols/configuration**:
  - `ARG BASE_DEBIAN_DISTRO=trixie` controls base distro tag.
  - `FROM debian:${BASE_DEBIAN_DISTRO}-slim`.
  - Installs only `gcc` and `libc6-dev` with `--no-install-recommends`.
  - Produces `/usr/bin/{userns,ns,acct,setuid,setgid,socket,raw}-test`.
  - Conditionally builds `exit32-test` only when `uname -m` is `x86_64`.
- **Dependencies**: Debian apt repos, GCC toolchain, libc headers; source files copied from build context.
- **Integration role**: Packaging/build entrypoint for `contrib/syscall-test`; outputs binaries likely consumed by runtime/CI security or syscall capability checks.
- **Risks**:
  - `-static` can fail on some arches/toolchain variants.
  - `exit32-test` build is silently optional (`|| true`), so missing 32-bit coverage may go unnoticed.
  - Full `COPY .` may include unintended files from context.
- **Study notes**: This file encodes test matrix scope; adding a new syscall test requires adding another `gcc` line here.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/acct.c`

- **Purpose**: Verifies whether process accounting syscall `acct()` succeeds against `/tmp/t`.
- **Important symbols/configuration**: Calls `acct("/tmp/t")`; reports `strerror(errno)` on failure.
- **Dependencies**: glibc/POSIX `acct(2)` availability and kernel support; write/permission behavior on `/tmp/t`.
- **Integration role**: Capability probe for accounting-related syscall permission policy.
- **Risks**:
  - Success depends on privilege and kernel config, not just syscall availability.
  - Hardcoded path may interact with filesystem state.
- **Study notes**: Minimal “single syscall” probe pattern used throughout this folder.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/exit32.s`

- **Purpose**: Tiny 32-bit assembly program issuing Linux `int 0x80` exit syscall path.
- **Important symbols/configuration**:
  - `_start` entrypoint.
  - Sets `eax=1` (32-bit `sys_exit`) and `bl=0` status, then `int $0x80`.
- **Dependencies**: 32-bit execution support on host/kernel; assembler+linker via GCC flags in Dockerfile.
- **Integration role**: Architecture/compatibility probe for 32-bit syscall handling.
- **Risks**:
  - Register usage is non-canonical for `sys_exit` arg passing (commonly `ebx`), but intent is clear.
  - Not built on non-`x86_64`; coverage is conditional.
- **Study notes**: Included as low-level syscall-path check outside libc wrappers.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/ns.c`

- **Purpose**: Tests creating new mount+PID namespaces and executing a provided command inside the cloned process.
- **Important symbols/configuration**:
  - `clone_flags = CLONE_NEWNS | CLONE_NEWPID | SIGCHLD`.
  - Manual stack allocation via `mmap(... MAP_ANON | MAP_STACK ...)`.
  - `child_exec()` runs `execvp(args->argv[0], args->argv)`.
- **Dependencies**: Linux `clone(2)`, namespace support in kernel, privileges/capabilities permitting namespace creation, executable args passed at runtime.
- **Integration role**: Validates namespace-related syscalls central to container isolation.
- **Risks**:
  - No argument validation (`argv[1]` may be missing).
  - Uses `MAP_SHARED` for stack; unusual choice for child stack mapping.
  - Lacks cleanup (`munmap`) and detailed child exit status reporting.
- **Study notes**: Nearly identical scaffold to `userns.c`; only clone flags differ.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/raw.c`

- **Purpose**: Checks ability to create raw UDP socket (`SOCK_RAW`).
- **Important symbols/configuration**: `socket(PF_INET, SOCK_RAW, IPPROTO_UDP)`.
- **Dependencies**: Kernel raw socket support and privileges (typically `CAP_NET_RAW`).
- **Integration role**: Network capability/syscall permission probe.
- **Risks**: Highly permission-sensitive; expected failures in restricted containers.
- **Study notes**: Pure creation test; does not send/receive packets.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/setgid.c`

- **Purpose**: Tests `setgid(1)` syscall success/failure.
- **Important symbols/configuration**: Hardcoded target GID `1`.
- **Dependencies**: Kernel credential syscall path; runtime privilege model.
- **Integration role**: Privilege-transition syscall probe for security policy validation.
- **Risks**:
  - Outcome depends on effective capabilities and current UID/GID constraints.
  - Hardcoded GID may be invalid/meaningless in some environments.
- **Study notes**: Simple canary for blocked vs allowed credential mutation.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/setuid.c`

- **Purpose**: Tests `setuid(1)` syscall success/failure.
- **Important symbols/configuration**: Hardcoded target UID `1`.
- **Dependencies**: Kernel credential management and container capability constraints.
- **Integration role**: Complements `setgid.c` for UID transition checks.
- **Risks**:
  - Permission-dependent behavior; often denied in non-privileged contexts.
  - Hardcoded UID can reduce portability/semantic clarity.
- **Study notes**: Mirrors `setgid.c`; useful for differential policy behavior between UID/GID changes.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/socket.c`

- **Purpose**: Tests TCP socket creation and bind on privileged port 80.
- **Important symbols/configuration**:
  - `socket(AF_INET, SOCK_STREAM, 0)`.
  - Binds `INADDR_ANY:80`.
- **Dependencies**: IPv4 stack, bind permissions (port <1024 usually needs `CAP_NET_BIND_SERVICE`), port availability.
- **Integration role**: Network syscall and privilege/capability probe.
- **Risks**:
  - False negatives if port 80 already in use.
  - Permission-sensitive in containers and rootless environments.
- **Study notes**: Goes beyond socket creation to include bind permission semantics.

## FILE: `sources/virtualization-containers/moby/contrib/syscall-test/userns.c`

- **Purpose**: Tests creating a new user namespace and running a command in the cloned child.
- **Important symbols/configuration**:
  - `clone_flags = CLONE_NEWUSER | SIGCHLD`.
  - Same `mmap`-allocated stack + `clone` + `execvp` flow as `ns.c`.
- **Dependencies**: Kernel user namespace support (`CONFIG_USER_NS`), runtime policy (some distros disable/restrict unprivileged user namespaces).
- **Integration role**: Critical probe for rootless/container user-namespace behavior.
- **Risks**:
  - No UID/GID map setup in child; many operations inside namespace may still fail.
  - No check for missing command arguments.
  - Similar stack mapping/cleanup caveats as `ns.c`.
- **Study notes**: This is a “can create userns + exec” test, not a full functional userns configuration test.

