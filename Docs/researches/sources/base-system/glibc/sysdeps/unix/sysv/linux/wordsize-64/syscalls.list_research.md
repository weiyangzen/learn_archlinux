# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/wordsize-64/syscalls.list

Source group: `group-003201-413ea3e8a3e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/wordsize-64/Versions`

- **Purpose**: Version-script fragment for 64-bit Linux sysdeps in glibc; places `fallocate64` under symbol version `GLIBC_2.10` in `libc`.
- **Important symbols/configuration**:  
  - Version node: `GLIBC_2.10`  
  - Exported symbol: `fallocate64`
- **Dependencies**: Consumed by glibc’s symbol versioning/link stage (version map merge machinery in build system).
- **Integration role**: Ensures ABI-stable, versioned export of `fallocate64` for 64-bit targets, affecting runtime/link compatibility with binaries expecting that version tag.
- **Risks**:  
  - Incorrect version node or symbol placement can break ABI expectations.  
  - Divergence from other arch/sysdeps version maps can cause inconsistent exports.
- **Study notes**: Compare with neighboring `Versions` files and top-level merged map behavior to confirm where `fallocate` vs `fallocate64` are exposed on other word sizes.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/wordsize-64/statx_cp.c`

- **Purpose**: Deliberate override stub indicating generic `statx_cp.c` is not needed on 64-bit Linux path.
- **Important symbols/configuration**: No code symbols; the file-level override itself is the configuration signal.
- **Dependencies**: Relies on glibc sysdeps file selection precedence (this path winning over generic implementation).
- **Integration role**: Prevents inclusion of generic compatibility-copy logic intended for newer 32-bit architectures lacking `stat64` family support.
- **Risks**:  
  - If sysdeps resolution changes, wrong `statx_cp.c` may be selected.  
  - Minimal file content makes intent clear but behavior implicit in build rules.
- **Study notes**: Review generic `statx_cp.c` and sysdeps ordering docs to verify exactly what functionality is being suppressed on 64-bit.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/wordsize-64/syscalls.list`

- **Purpose**: Declares syscall wrapper metadata for this sysdeps slice.
- **Important symbols/configuration**:  
  - Entry: `personality` syscall  
  - Signature encoding: `i:i` (returns int, takes int)  
  - Strong symbol: `__personality`  
  - Weak alias: `personality`  
  - Caller class: `EXTRA`
- **Dependencies**: Used by glibc syscall-wrapper generation machinery that reads `syscalls.list`.
- **Integration role**: Defines exported/internal naming and wrapper generation for `personality(2)` on 64-bit Linux.
- **Risks**:  
  - Mismatch in arg/return encoding can generate incorrect wrapper ABI.  
  - Alias/export mistakes can affect symbol visibility or backward compatibility.
- **Study notes**: Cross-check format rules for `syscalls.list` and compare with other syscall entries to confirm `EXTRA` classification and alias conventions.

