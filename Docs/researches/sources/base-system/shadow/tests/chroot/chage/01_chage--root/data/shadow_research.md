# Research: sources/base-system/shadow/tests/chroot/chage/01_chage--root/data/shadow

Source group: `group-004661-b5f1399d536f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/chage/01_chage--root/data/shadow`

- **Purpose**
  - Static test fixture for a `shadow` database used by `chage --root` chroot tests.
  - Provides known account aging state so test assertions can compare before/after changes deterministically.

- **Important symbols / configuration**
  - File format is classic `/etc/shadow` colon-separated fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` and `myuser` have real password hashes (`$1$...` = MD5-crypt style hash marker), while most system accounts are locked with `*` and `Debian-exim` with `!`.
  - Aging defaults for most entries: `min=0`, `max=99999`, `warn=7`, with empty inactive/expire fields.
  - Distinct `lastchg` values (`15686`, `12977`, `12991`) create testable variation between users.

- **Dependencies**
  - Consumed by shadow suite test harness under the chroot `chage` scenario (`01_chage--root`).
  - Semantics depend on shadow-utils parsing behavior for `/etc/shadow` fields and account lock markers (`*`, `!`).

- **Integration role**
  - Acts as input data inside a rooted test filesystem (`data/`), likely paired with fixture `passwd`/expected outputs in the same test tree.
  - Enables validating that `chage --root` edits only targeted user entries (for example `myuser`) without disturbing system accounts.

- **Risks / edge cases**
  - Uses weak/legacy hash identifier (`$1$`); fine for fixture realism, but should never be treated as secure credential material.
  - Hard-coded day counts can become confusing during maintenance if interpreted as current dates rather than fixture constants.
  - Any parser behavior differences around empty trailing fields (`:::`) could cause portability-sensitive test failures.

- **Study notes**
  - When reading related tests, map assertions directly to shadow fields (`lastchg`, `min/max/warn`) rather than password hash content.
  - Check whether the test verifies non-target accounts remain byte-identical after `chage --root` execution.

