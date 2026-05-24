# Research: sources/base-system/shadow/tests/system/framework/hosts/__init__.py

Source group: `group-007265-da0dd40a212d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/system/framework/hosts/__init__.py`
- **Purpose**: Package marker for `hosts`; currently only module docstring + `__future__.annotations`.
- **Important symbols/config**: None exported here.
- **Dependencies**: None beyond Python runtime.
- **Integration role**: Enables imports from `framework.hosts` namespace.
- **Risks**: None notable.
- **Study notes**: Pure structural file.

### `sources/base-system/shadow/tests/system/framework/hosts/base.py`
- **Purpose**: Defines foundational host abstractions for shadow system tests.
- **Important symbols/config**:
  - `BaseHost(MultihostBackupHost[ShadowMultihostDomain])`: common backup-capable host base; `features` defaults to `{}`.
  - `BaseLinuxHost(MultihostHost[ShadowMultihostDomain])`: Linux utilities + distro metadata cache.
  - Utilities attached in ctor: `self.fs` (`LinuxFileSystem`), `self.btrfs` (`Btrfs`).
  - Distro properties: `distro_name`, `distro_major`, `distro_minor` lazily populate via `_distro_information()`.
- **Dependencies**:
  - `pytest_mh` host abstractions.
  - `pytest_mh.utils.fs.LinuxFileSystem`.
  - Local `ShadowMultihostDomain`, `Btrfs`.
- **Integration role**: Common parent for concrete hosts (e.g., `ShadowHost`), centralizing OS/file helpers and distro detection.
- **Risks**:
  - `/etc/os-release` parsing is brittle: no unquoting/sanitization before `int(...)`, so quoted `VERSION_ID` can raise.
  - `csv.reader(..., delimiter="=")` + `dict(...)` assumes simple `KEY=VALUE` pairs.
  - Typo in docstring path (`/ets/os-release`) is harmless but misleading.
- **Study notes**: Check how `pytest_mh` lifecycle invokes these classes; distro parsing likely needs hardening for varied `os-release` formats.

### `sources/base-system/shadow/tests/system/framework/hosts/btrfs.py`
- **Purpose**: Utility for creating/cleaning loopback-backed Btrfs test filesystems and subvolume introspection.
- **Important symbols/config**:
  - `Btrfs(MultihostUtility[MultihostHost])`.
  - `subvolumes(path)`, `subvolume_exists(path, name)`.
  - `loopback_mount(mountpoint, size="128M")` context manager creates image, loop device, mounts btrfs, yields image path.
  - `_resources` tracking + `_cleanup_resource()` + `teardown()` safety-net cleanup.
- **Dependencies**:
  - `pytest_mh` utility/host connection execution.
  - Host tools: `btrfs`, `mkfs.btrfs`, `losetup`, `mountpoint`, `mknod`, `mount`, `umount`, `truncate`.
- **Integration role**: Reentrant test helper attached on `BaseLinuxHost` (`self.btrfs`) for filesystem-isolated scenarios.
- **Risks**:
  - Requires elevated privileges/capabilities (`mknod`, loop setup, mount).
  - Hardcoded `/dev/loop0..7` creation can conflict with environment policy/device management.
  - Shell interpolation is unquoted in places (`mountpoint`, `size`), so caller-controlled values must stay trusted.
- **Study notes**: Cleanup model is strong (context + teardown), but environment prerequisites are significant for CI/containerized runs.

### `sources/base-system/shadow/tests/system/framework/hosts/shadow.py`
- **Purpose**: Concrete shadow test host with feature detection, full backup/restore, file integrity checks, and `/etc/login.defs` utility.
- **Important symbols/config**:
  - `ShadowHost(BaseHost, BaseLinuxHost)`.
  - Feature cache via `features` property; currently detects `gshadow` via `getent gshadow`.
  - Backup/restore:
    - `backup()` snapshots key account files + `/home` + `/var/log/secure` into `mktemp -d`.
    - `restore()` restores files and calls `_restore_home_directory()`.
    - `_verify_files` drives `detect_file_mismatches()` post-test integrity checks.
    - `discard_file(origin)` excludes expected-changed files from mismatch checks.
  - `LoginDefsConfig(MultihostUtility[ShadowHost])`:
    - `setup()/teardown()` temp backup/restore of `/etc/login.defs`.
    - Dict-like `__getitem__/__setitem__/__delitem__` for option manipulation.
- **Dependencies**:
  - `pytest_mh` (`MultihostUtility`, process log levels, remote command execution).
  - Inherited FS utility from `BaseLinuxHost`.
  - System tools: `cp`, `rm`, `find`, `cmp`, `grep`, `awk`, `sed`, `mountpoint`, etc.
- **Integration role**: Primary host object for shadow system tests; provides state isolation and deterministic cleanup around account-management side effects.
- **Risks**:
  - Restore path is destructive (`rm -rf` before copy) and assumes test-only hosts.
  - `_backup_path` must exist for mismatch checks; calling `detect_file_mismatches()` without prior `backup()` can fail.
  - `_restore_home_directory()` mountpoint branch handles directories, but not all non-directory artifacts symmetry.
  - `LoginDefsConfig.__setitem__` escaping is partial (only `/`), so special chars/quotes in values may break shell/awk logic.
- **Study notes**: This file is the behavioral core of test isolation. If extending tests, ensure lifecycle order guarantees `backup -> test -> restore -> mismatch check`, and validate login.defs editing against edge-case values.

