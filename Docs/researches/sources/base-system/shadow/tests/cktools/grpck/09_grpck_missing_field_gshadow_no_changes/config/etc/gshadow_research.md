# Research: sources/base-system/shadow/tests/cktools/grpck/09_grpck_missing_field_gshadow_no_changes/config/etc/gshadow

Source group: `group-004863-27dfd7475ce5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for `grpck` test case `09_grpck_missing_field_gshadow_no_changes`.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, etc.), service groups (`www-data`, `Debian-exim`), and custom group `foo:x:1000:`. All member lists are empty.
- **Dependencies**: Group names must align with `gshadow`; GIDs should match primary GIDs referenced in `passwd`.
- **Integration role**: Serves as the “good” group-side reference while the paired `gshadow` file carries the targeted anomaly.
- **Risks**: If any group name/GID drifted from paired files, failures could reflect cross-file mismatch instead of the intended missing-field condition.
- **Study notes**: `foo` group exists with GID `1000`, matching `foo` user’s primary group in `passwd`.

### `config/etc/gshadow`
- **Purpose**: Shadow-group fixture for the same `grpck` scenario; appears to inject a format defect.
- **Important symbols/config**: Most entries use `*` (locked group password); `crontab` and `Debian-exim` use `x`; final line is `foo:*:` (appears to have one field missing vs normal `name:passwd:admins:members` layout).
- **Dependencies**: Should map 1:1 by group name to `group`.
- **Integration role**: Likely the intentional fault source for “missing field gshadow”; test name indicates expected “no changes” behavior to files.
- **Risks**: Parser behavior around trailing delimiters can vary; this case specifically probes malformed-field handling.
- **Study notes**: Compare with preceding lines like `root:*::` to see the missing trailing field pattern on `foo`.

### `config/etc/passwd`
- **Purpose**: User account fixture providing UID/GID relationships used during consistency checks.
- **Important symbols/config**: System/service users plus `foo:x:1000:1000:::/bin/false`; many non-login shells (`/bin/sh`, `/bin/false`) and standard home/service paths.
- **Dependencies**: Primary GIDs must exist in `group` (notably `foo`→`1000`, `Debian-exim`→`102`, etc.).
- **Integration role**: Supplies account context so `grpck`/related checks run in realistic NSS-style data conditions.
- **Risks**: If a referenced GID were missing, test outcomes could be confounded by unrelated group consistency errors.
- **Study notes**: `foo` user is present and linked to `foo` group, reinforcing that only `gshadow` formatting is suspect.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication shadow fixture accompanying `passwd`.
- **Important symbols/config**: `root` has a hash; most service accounts use `*`; `Debian-exim` and `foo` use `!`; uniform aging fields (`12977/12991`, `0:99999:7`).
- **Dependencies**: Username set must align with `passwd`.
- **Integration role**: Completes a realistic `/etc` account dataset for test isolation and reproducibility.
- **Risks**: Not the direct target of this case, but username mismatches here could introduce side failures in broader account-tool checks.
- **Study notes**: Data is internally consistent with `passwd`; no obvious intentional anomaly in this file for this scenario.

