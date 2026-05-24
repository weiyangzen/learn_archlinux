# Research: sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/gshadow

Source group: `group-004949-0ddea1370790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `pwck` negative-case test; provides a mostly normal group database plus `foo:x:1000:` to match the test user.
- **Important symbols/config:** Standard `name:x:GID:members` format; broad Debian-like system group set; `foo` primary group at GID `1000`.
- **Dependencies:** Must stay coherent with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/passwd) GID mapping and [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/gshadow) group-name coverage.
- **Integration role:** Lets `pwck` focus on passwd-record corruption rather than group corruption.
- **Risks:** If `foo` is deleted from passwd during fix/delete flow, stale `foo` group can remain unless companion cleanup is expected elsewhere.
- **Study notes:** Verify whether this test expects only passwd cleanup or also cross-file orphan handling.

### `sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/gshadow`
- **Purpose:** Companion secure group file for the same fixture, keeping group-layer data structurally valid.
- **Important symbols/config:** Entries use `group:passwd:admins:members`; most passwords `*` (locked), but `crontab` and `Debian-exim` use `x`; includes `foo:*::`.
- **Dependencies:** Name alignment with [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/group) is critical.
- **Integration role:** Prevents gshadow inconsistencies from contaminating a passwd-field-missing test.
- **Risks:** If account/group deletion side effects are asserted, `foo` residue here can become a mismatch.
- **Study notes:** Check expected post-run snapshots for whether `pwck` touches `gshadow` in this scenario.

### `sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/passwd`
- **Purpose:** Core fault injection file for this case.
- **Important symbols/config:** `foo:x:1000:1000::` is malformed for `/etc/passwd` (missing the 7th field, login shell). Other records are valid and provide control data.
- **Dependencies:** `foo` is also present in [`shadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/shadow) and group files, enabling cross-file consistency checks during repair/deletion.
- **Integration role:** Triggers `pwck` “missing field in passwd” path, likely the path under test for delete/fix behavior.
- **Risks:** Empty trailing fields can be parser-sensitive (`::` vs missing token), so behavior may differ by strictness mode; this is the key test fragility point.
- **Study notes:** Confirm harness assertions: diagnostic text, exit code, and whether `foo` line is removed or rewritten.

### `sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/shadow`
- **Purpose:** Valid shadow fixture paired with passwd corruption case.
- **Important symbols/config:** Standard `login:passwd:lastchg:min:max:warn:inactive:expire:flag`; `foo:!:` indicates locked account; consistent user coverage with passwd entries.
- **Dependencies:** User-name alignment with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/config/etc/passwd).
- **Integration role:** Ensures password-aging/auth metadata is available so `pwck` can evaluate cross-file effects when passwd entry is invalid/deleted.
- **Risks:** Deleting malformed passwd user without synchronized shadow cleanup would leave orphan `foo` shadow entry.
- **Study notes:** Check whether this test case validates orphan-shadow handling or only passwd syntax correction.

