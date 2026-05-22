# Research: sources/base-system/btrfs-progs/Documentation/dev/Development-notes.rst

## Purpose
Operational engineering playbook for kernel-side btrfs development: logging style, error/abort policy, coding preferences, debug configs, and fstests environment requirements.

## Important symbols/config
- Logging/trace conventions (`btrfs_err/warn/info`, `key=value` tracepoint formatting).
- Failure handling policy hierarchy: `btrfs_abort_transaction`, `ASSERT`, `WARN_ON`, avoid `BUG_ON`.
- Error-injection hooks: `ALLOW_ERROR_INJECTION` and eBPF/BCC usage patterns.
- Style rules for declarations/comments/locking (`lockdep_assert_held`, avoid fragile patterns).
- Test env dependencies: kernel config matrix and userspace utility list for full fstests coverage.

## Dependencies
- Depends on kernel config capabilities, lockdep/debug infrastructure, fstests suite, and assorted test utilities (`dmsetup`, `fio`, `xfsprogs`, etc.).
- Cross-references tree-checker and broader kernel coding/process documentation.

## Integration role
Defines “how to change code safely” and “how to validate changes credibly” for btrfs maintainers/contributors.

## Risks
- Environment checklist can drift as fstests evolves.
- Overly rigid style application without context may produce low-value churn.

## Study notes
- Key practical takeaway: preserve abort-at-source patterns for debuggability.
- Treat static-checker reports as input, not automatic patch triggers.
