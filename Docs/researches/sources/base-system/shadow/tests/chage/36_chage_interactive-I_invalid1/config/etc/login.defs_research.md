# Research: sources/base-system/shadow/tests/chage/36_chage_interactive-I_invalid1/config/etc/login.defs

Source group: `group-004648-077210833fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for the `chage` interactive test fixture; mostly stock Debian-like system groups plus `foo:x:1000:`.
- **Important symbols/config:** Standard `name:x:GID:members` entries; no supplemental members listed for any group.
- **Dependencies:** Should stay consistent with `passwd` primary/supplementary GIDs during identity resolution, though `chage` itself mainly targets `shadow` aging fields.
- **Integration role:** Provides a realistic `/etc/group` so the test environment looks like a normal system when `chage` reads account context.
- **Risks/study notes:** `passwd` users `myuser1..7` use primary GID `424242`, which is **not present** here; likely intentional for isolation, but it is a data-consistency edge case.

### `config/etc/gshadow`
- **Purpose:** Shadowed group database companion to `/etc/group` for the same fixture.
- **Important symbols/config:** Most entries are `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** Must align by group name with `/etc/group`; consumed by shadow/group-management utilities.
- **Integration role:** Completes expected auth/group files so test runs don’t fail due to missing `gshadow`.
- **Risks/study notes:** Minor realism mismatch (`*` vs `x` patterns) is usually harmless for `chage`, but useful to remember if a test unexpectedly touches group-password semantics.

### `config/etc/login.defs`
- **Purpose:** Global shadow/login defaults shipped into fixture environment.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, plus many Debian-default login knobs.
- **Dependencies:** Parsed by shadow tools for default policy behavior; exact effect depends on the utility and code path.
- **Integration role:** Supplies policy baseline so `chage` behavior is tested in a fully configured system context.
- **Risks/study notes:** For this case (`-I` interactive invalid input), the decisive data is in `/etc/shadow`; `login.defs` aging defaults are mostly background context unless code falls back to defaults.

### `config/etc/passwd`
- **Purpose:** Account identity table for fixture users under test.
- **Important symbols/config:** Test principals `myuser1..7` have high UIDs `424242..424248`, shell `/bin/bash`, home `/home`, shared primary GID `424242`.
- **Dependencies:** Names must match `/etc/shadow` entries for `chage` target lookup.
- **Integration role:** Lets `chage` resolve target usernames while aging fields are stored in `shadow`.
- **Risks/study notes:** Primary GID `424242` missing from `/etc/group` is a deliberate inconsistency candidate; can expose unrelated lookup issues if tests expand beyond `chage` aging logic.

### `config/etc/shadow`
- **Purpose:** Core test data for password-aging semantics; this is the main file `chage` reads/writes.
- **Important symbols/config:** Fields follow `login:hash:lastchg:min:max:warn:inactive:expire:flag`.  
  - `myuser1` baseline (`inactive`/`expire` empty).  
  - `myuser2` non-default min/max/warn (`1/99996/5`).  
  - `myuser3` `expire=0`; `myuser4` `expire=1`.  
  - `myuser5` `inactive=0`; `myuser6` and `myuser7` `inactive=1`.
- **Dependencies:** Tied to usernames in `/etc/passwd`; interpreted by `chage` and shadow library parsing/validation.
- **Integration role:** Encodes boundary/variant states likely used to validate interactive handling of `-I` (inactive days), especially invalid input paths.
- **Risks/study notes:** Includes edge values (`inactive 0/1`, `expire 0/1`, empty vs set) that are easy to mis-handle in parsing/UI prompts; ideal focus points when tracing this test’s expected failures and acceptance criteria.

