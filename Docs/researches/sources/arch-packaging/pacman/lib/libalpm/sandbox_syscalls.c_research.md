# sandbox_syscalls.c Research

## Purpose
Installs seccomp syscall filter for sandboxed operations, denying high-risk privileged/kernel-control interfaces.

## Important Symbols / Config
- `_alpm_sandbox_syscalls_filter(handle)`
- Under `HAVE_LIBSECCOMP`, starts from allow-all then adds `EPERM` rules for denied syscall name list.
- Deny list categories include modules, mount/chroot/pivot, keyring, ptrace/debug, clock setting, raw IO, kexec, reboot, legacy/obsolete, swap.

## Dependencies
- `libseccomp` (`seccomp_init`, `seccomp_rule_add`, `seccomp_load`, name resolution APIs).
- ALPM logging.

## Integration Role
Applied in sandbox child setup before uid/gid drop.

## Risks
- Name-based resolution means coverage depends on architecture/kernel syscall naming availability.
- Policy is denylist, so newly introduced dangerous syscalls may bypass until list updates.

## Study Notes
The implementation degrades gracefully if syscall name is unknown (`__NR_SCMP_ERROR`) and reports count of successfully restricted syscalls.
