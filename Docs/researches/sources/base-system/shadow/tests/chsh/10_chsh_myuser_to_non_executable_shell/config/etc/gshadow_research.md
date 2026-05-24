# Research: sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config/etc/gshadow

Source group: `group-004808-c56bcb9c3fa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config/etc/group`
- **Purpose**: Group database fixture for a `chsh` test case (`myuser` changing to a non-executable shell).
- **Important symbols/config**:  
  `myuser:x:424242:` defines primary group for test user; broad set of standard system groups provides realistic baseline.
- **Dependencies**: Must stay consistent with `passwd` GIDs and `gshadow` entries.
- **Integration role**: Lets `chsh` run in a near-real `/etc` layout instead of a minimal synthetic file.
- **Risks**:  
  `myuser2` in `passwd` uses GID `424242` but has no same-name group entry; intentional or incidental, but worth noting for assumptions in tests.
- **Study notes**: This file mostly stabilizes identity context; shell-change behavior is driven elsewhere (`passwd`, `shells`, executable bit conditions).

### `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config/etc/gshadow`
- **Purpose**: Shadow group counterpart to `group`, completing required auth/group metadata.
- **Important symbols/config**:  
  Most entries are `*` (no usable group password). `crontab`, `Debian-exim`, `myuser` use `x` marker.
- **Dependencies**: Name alignment with `/etc/group` is required; tools may validate both files.
- **Integration role**: Prevents failures caused by missing `gshadow` while testing unrelated `chsh` logic.
- **Risks**: Divergence from `group` can create false negatives unrelated to shell validation.
- **Study notes**: No explicit group admins/members listed; fixture keeps group access complexity low.

### `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config/etc/passwd`
- **Purpose**: User account fixture controlling target identity and current login shells.
- **Important symbols/config**:  
  `myuser:x:424242:424242::/home:/bin/sh` is primary subject.  
  `myuser2:x:424243:424242::/home:/bin/sh` appears as secondary account sharing group.  
  System accounts reflect Debian-like defaults.
- **Dependencies**: Must match `/etc/shadow` usernames and `/etc/group` GIDs; `chsh` reads/writes this file.
- **Integration role**: Baseline before attempting shell change; test likely asserts `myuser` shell update is rejected for non-executable target.
- **Risks**: If fixture editing is not atomic, `passwd`/`shadow` mismatch can mask actual `chsh` behavior.
- **Study notes**: The shell policy gate depends on `/etc/shells` plus filesystem executability of the chosen shell path.

### `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture enabling realistic account validity.
- **Important symbols/config**:  
  `myuser` and `myuser2` have hashed passwords; many system users are locked with `*`; `Debian-exim` uses `!`.
- **Dependencies**: Username parity with `passwd`; auth tooling/PAM behavior may depend on lock markers.
- **Integration role**: Ensures `chsh` test runs with valid account records, not blocked by missing shadow data.
- **Risks**: Embedded hashes are fine for tests but sensitive-pattern-like data in repo; avoid reuse outside fixture scope.
- **Study notes**: Aging fields are uniform (`0:99999:7` style), minimizing variability from password-expiry logic.

### `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config/etc/shells`
- **Purpose**: Valid-shell allowlist used by `chsh` policy checks.
- **Important symbols/config**:  
  Includes many shell paths; `/bin/zsh` is commented out; `/bin/rbash` included; list contains uncommon paths (`/usr/bin/esh`, `/usr/bin/es`).
- **Dependencies**: `chsh` typically requires target shell to be listed here, and often executable on filesystem.
- **Integration role**: Central policy input for this case: “non-executable shell” implies target may be listed but fail executable-bit check.
- **Risks**: Entries that do not exist or are non-executable can produce distro/environment-specific outcomes if fixture isolation is incomplete.
- **Study notes**: For this test name, key distinction is likely **listed vs executable** rather than **listed vs unlisted**.

