# Research: sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/gshadow

Source group: `group-007786-995e5fc98e81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/group`

- **Purpose**: Baseline group database fixture for a `useradd` negative-usage test (`-s` invalid case). Provides deterministic GID/name landscape before command execution.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed GIDs.
  - No member lists populated (all trailing fields empty), reducing unrelated variability.
  - Includes distro-specific groups like `crontab` and `Debian-exim`.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Indirectly tied to `passwd` primary GIDs for existing users.
- **Integration role**: Input state for test harness/chroot so `useradd` behavior is validated against realistic preexisting groups.
- **Risks**:
  - If GIDs or names drift from paired files, failures may be misattributed to `useradd`.
  - Distro-specific assumptions can reduce portability if test runner expects different defaults.
- **Study notes**: Treat as compatibility fixture, not policy source; verify cross-file name/GID coherence first when debugging.

---

### `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/gshadow`

- **Purpose**: Secure group database companion to `group` for the same test fixture.
- **Important symbols/config**:
  - Entries mirror `group` names one-for-one.
  - Most passwords locked with `*`; `crontab` and `Debian-exim` use `x`, indicating shadowed/managed group password semantics.
  - Admin/member lists empty, minimizing side effects.
- **Dependencies**:
  - Strict name alignment with `/etc/group` required.
  - Parsed by shadow utilities that may validate both files together.
- **Integration role**: Ensures `useradd` test runs in an environment where both public and shadow group metadata exist and are syntactically valid.
- **Risks**:
  - Any missing/extra group relative to `group` can trigger parser/account-tool errors unrelated to invalid `-s` handling.
- **Study notes**: For failure triage, first check one-to-one group entry parity and field count correctness.

---

### `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/passwd`

- **Purpose**: Baseline user account map for the test scenario.
- **Important symbols/config**:
  - Canonical system/service users with fixed UID/GID/home/shell.
  - Mix of shells (`/bin/sh`, `/bin/false`, `/bin/sync`) gives realistic existing account constraints.
  - `nobody` and `Debian-exim` represent high-UID/system-service edge cases.
- **Dependencies**:
  - Primary GIDs should exist in `group`.
  - Usernames should align with `shadow` entries.
- **Integration role**: Provides existing-user namespace so `useradd` invalid-option test executes without empty-system artifacts.
- **Risks**:
  - If UID/GID mappings mismatch other fixtures, tool behavior may fail before reaching target `-s` validation path.
- **Study notes**: In this test family, `passwd` is mostly environmental scaffolding; changes should be minimized unless test intent explicitly targets identity conflicts.

---

### `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/shadow`

- **Purpose**: Password-aging/authentication shadow data paired with `passwd` fixture.
- **Important symbols/config**:
  - `root` has a hash; most system users are locked with `*`; `Debian-exim` locked with `!`.
  - Uniform aging fields (`12977/12991`, min `0`, max `99999`, warn `7`) create stable parsing behavior.
- **Dependencies**:
  - Username parity with `passwd` is required.
  - Shadow tools in test harness must accept legacy hash/aging formats.
- **Integration role**: Completes account backend expected by shadow suite so `useradd` option parsing is tested in a fully populated auth context.
- **Risks**:
  - Stale or malformed shadow entries can cause preflight/account-db errors, masking intended invalid-`-s` assertions.
  - Embedded hash data in fixtures may trigger security-review noise even though this is test-only.
- **Study notes**: For this case, semantic focus is not authentication; prioritize structural validity and name alignment over credential content.

