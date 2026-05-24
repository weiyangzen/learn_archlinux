# Research: sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/data/passwd

Source group: `group-004598-53c9482870aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/data/passwd`

- **Purpose:** Test fixture emulating `/etc/passwd` for a `chage` regression scenario (`...no_shadow_entry`), providing account identity data separate from password-aging data.
- **Important symbols/configuration:**  
  - `foo:abc:1000:1000::/nonexistent:/bin/sh` is a non-system user with a literal passwd-field token (`abc`) instead of `x`/`*`, making it useful for legacy/passwd-vs-shadow behavior checks.  
  - `bin:x:2:2:...` uses `x`, indicating shadow-backed password data.  
  - Many standard system accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) make the fixture realistic and reduce false positives from tiny synthetic datasets.
- **Dependencies:** Paired with the sibling `data/shadow` file; consumers are `shadow` test harness + `chage` account lookup/parsing paths that combine passwd/shadow views.
- **Integration role:** Supplies the canonical user list and UID/GID metadata that `chage` resolves before attempting shadow aging updates.
- **Risks:**  
  - Behavior can become fixture-order/account-set sensitive if tests assume exact usernames or counts.  
  - Mixed passwd styles (`*`, `x`, literal token) may trigger parser branches unrelated to the intended edge case if reused elsewhere.
- **Study notes:** Compare this file against `shadow` entry-by-entry to identify deliberate mismatches and which account the test targets (not shown here).

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/data/shadow`

- **Purpose:** Shadow-aging fixture for the same `chage` test case, encoding password state and aging fields that `chage -M` manipulates.
- **Important symbols/configuration:**  
  - Standard shadow tuple layout is used: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.  
  - Most accounts use `*:12977:0:99999:7:::` (locked/system-style defaults).  
  - `foo:!:12977:0:99999:7:::` is explicitly locked (`!`).  
  - `bin:*:::12::::` is notable: sparse fields with only `max=12` populated, useful for edge parsing/aging logic.
- **Dependencies:** Consumed with `data/passwd`; exercised by `chage` shadow read/update code and test harness assertions.
- **Integration role:** Primary source of password-aging truth for the test; `chage` should report/update from here, not from passwd field 2.
- **Risks:**  
  - Sparse/malformed-looking entries (like `bin`) can make failures ambiguous (parser robustness vs intended no-entry behavior).  
  - If upstream defaults for aging fields change, expected outputs may drift.
- **Study notes:** The directory name implies a “no shadow entry” path, but this snippet alone doesn’t reveal which user is expected to be missing/logically absent; confirm by reading `chage.test` assertions.

