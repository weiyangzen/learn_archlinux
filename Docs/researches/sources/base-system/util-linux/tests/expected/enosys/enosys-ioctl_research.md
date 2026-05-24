# Research: sources/base-system/util-linux/tests/expected/enosys/enosys-ioctl

Source group: `group-009319-19a1eb61f447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/enosys/enosys-basic`

- **Purpose**: Golden output for the `test_enosys` path that exercises `fallocate` failure/success modes under syscall interception/fault scenarios.
- **Important symbols/config**:
  - Log prefix: `test_enosys:`
  - Operation token: `fallocate`
  - Result fields: `r=<ret>` and `errno=<strerror text>`
  - Expected errno strings here: `Bad file descriptor`, `Function not implemented`, `Cannot allocate memory`
- **Dependencies**:
  - Test harness that does exact line comparison against this expected file.
  - Stable English `strerror()` text (locale-sensitive).
  - Kernel/libc errno behavior for injected scenarios.
- **Integration role**: Acts as a regression oracle for ENOSYS/ENOMEM/EBADF handling around `fallocate` in util-linux test runs.
- **Risks**:
  - Fragile across non-English locales.
  - Fragile if errno wording differs by libc/platform.
  - Order-sensitive; any harness behavior change can fail compare even with equivalent semantics.
- **Study notes**:
  - Multiple repeated `Function not implemented` and `Cannot allocate memory` lines indicate distinct test cases mapping to the same errno class.
  - First line establishes a control error (`EBADF`) before syscall-not-implemented cases.

### `sources/base-system/util-linux/tests/expected/enosys/enosys-exec`

- **Purpose**: Golden output for `exec` behavior when syscall/function path is unavailable.
- **Important symbols/config**:
  - Message format: `test_enosys: exec failed: Function not implemented`
  - Key semantic marker: `Function not implemented` (`ENOSYS`).
- **Dependencies**:
  - Exec test binary/harness emitting this exact line.
  - English locale for error text.
- **Integration role**: Minimal, focused oracle verifying ENOSYS propagation on `exec` failure path.
- **Risks**:
  - Very strict text match; tiny wording/punctuation changes break test.
  - Platform/libc-specific strerror text differences can cause false failures.
- **Study notes**:
  - Single-line expected file suggests this case validates one canonical failure mode only.

### `sources/base-system/util-linux/tests/expected/enosys/enosys-ioctl`

- **Purpose**: Golden output for `ioctl` under mixed normal and injected failure conditions.
- **Important symbols/config**:
  - Operation token: `ioctl`
  - Result/errno fields: `r=... errno=...`
  - Expected states include:
    - `r=0 errno=Success` (control success)
    - `r=-1 errno=Function not implemented` (`ENOSYS`)
    - `r=-1 errno=Inappropriate ioctl for device` (`ENOTTY`)
    - `r=-1 errno=Cannot allocate memory` (`ENOMEM`)
- **Dependencies**:
  - Device/file descriptor context that can produce `ENOTTY`.
  - Fault-injection/test setup for ENOSYS and ENOMEM paths.
  - Exact-output comparator and stable locale.
- **Integration role**: Broader oracle than `enosys-exec`; confirms distinction between unsupported syscall (`ENOSYS`) and unsupported ioctl command/device (`ENOTTY`) plus memory-failure handling.
- **Risks**:
  - High portability sensitivity (`ENOTTY` behavior can vary with fd/device used).
  - Locale/strerror text sensitivity.
  - Sequence sensitivity across cases.
- **Study notes**:
  - Presence of both `ENOSYS` and `ENOTTY` is important: they validate different failure layers (syscall availability vs ioctl applicability).

