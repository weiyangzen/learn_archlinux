# Research: sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/config/etc/gshadow

Source group: `group-006836-64f19d310908`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/config/etc/group`
- **Purpose**: Group database fixture for this `passwd -S` test scenario.
- **Important symbols/config**: Standard `name:x:GID:members` entries; includes system groups plus custom `foo:x:1000:`. `root` is GID `0`.
- **Dependencies**: Parsed with `/etc/gshadow` and `/etc/passwd` by NSS/libc + shadow tools during test execution.
- **Integration role**: Provides deterministic GID/group-name resolution for accounts referenced in the test fixture.
- **Risks**: Distro-specific static IDs can make assumptions brittle if tests compare full textual output; membership lists are mostly empty, so tests relying on supplementary groups would fail.
- **Study notes**: Confirm whether expected output asserts only account status or also group-derived metadata.

### `sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/config/etc/gshadow`
- **Purpose**: Secure group-shadow fixture paired with `etc/group`.
- **Important symbols/config**: Format `group:passwd:admins:members`; mostly `*` (no usable group password). `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Must stay aligned with group names in `/etc/group`; read by group-management/shadow stack.
- **Integration role**: Completes group auth metadata so test environment resembles a real base system.
- **Risks**: Mismatch with `/etc/group` names/ordering can create confusing failures; semantics of `*` vs `x` may vary by code path if group passwords are touched.
- **Study notes**: If test is strictly `passwd -S`, this file is likely incidental but still required for realistic fixture integrity.

### `sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/config/etc/passwd`
- **Purpose**: Account identity fixture (`uid/gid/home/shell`) for test sandbox.
- **Important symbols/config**: `root:x:0:0:...:/bin/bash`; service accounts with `/bin/sh`; locked-login style shells for some users (`/bin/false` for `Debian-exim`, `foo`).
- **Dependencies**: Cross-references `/etc/group` (primary GIDs) and `/etc/shadow` (password/status data).
- **Integration role**: Supplies account map used when `passwd -S root` resolves target user.
- **Risks**: `nobody` uses GID `65534` while group file uses `nogroup` naming; usually fine but can affect strict string expectations.
- **Study notes**: Validate whether test checks only root status line or also parses user metadata fields.

### `sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/config/etc/shadow`
- **Purpose**: Password/status fixture, likely central to `passwd -S` behavior under test.
- **Important symbols/config**: Shadow format `user:hash:lastchg:min:max:warn:inactive:expire:flag`.  
  `root` has an MD5-style hash (`$1$...`) rather than obvious lock marker; `Debian-exim` and `foo` use `!`; many system users use `*`.
- **Dependencies**: Consumed with `/etc/passwd` by shadow `passwd` implementation.
- **Integration role**: Determines status output (`P/L/NP`-style states) for root and other users in this fixture.
- **Risks**: Test name says “root locked account” but fixture shows root with a real hash, suggesting lock may occur in test steps outside this file; if not, fixture/test intent may be inconsistent.
- **Study notes**: Next file to inspect should be test driver/expected output to confirm when/how root is locked before `passwd -S` assertion.

