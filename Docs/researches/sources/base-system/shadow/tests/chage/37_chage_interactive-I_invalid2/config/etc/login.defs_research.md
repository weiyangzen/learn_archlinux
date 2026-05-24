# Research: sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config/etc/login.defs

Source group: `group-004650-4710d16711bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config/etc/group`
- **Purpose**: Fixture group database for the `chage` interactive-invalid test environment.
- **Important symbols/config**: Standard Debian-like system groups plus `foo:x:1000:`; no group entry for GID `424242`.
- **Dependencies**: Must stay consistent with `gshadow`; indirectly referenced by accounts in `passwd`.
- **Integration role**: Provides baseline NSS-style group context while `chage` exercises password-aging logic.
- **Risks / study notes**: `passwd` users `myuser1..7` use primary GID `424242`, but that group is absent here; likely intentional fixture inconsistency, worth confirming if test expects tolerant behavior.

### `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config/etc/gshadow`
- **Purpose**: Shadowed group-password companion for `group` in the same test fixture.
- **Important symbols/config**: Most entries are locked (`*`), with `crontab` and `Debian-exim` using `x`; `foo` present.
- **Dependencies**: Line-for-line group-name alignment expected with `etc/group`.
- **Integration role**: Ensures group shadow file exists so tools run in realistic `/etc` layout.
- **Risks / study notes**: Any name drift vs `group` can cause parser or lookup errors unrelated to `chage` logic.

### `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config/etc/login.defs`
- **Purpose**: Global shadow/login defaults injected into the test root.
- **Important symbols/config**: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, retry/timeouts, `ENV_PATH`/`ENV_SUPATH`.
- **Dependencies**: Consumed by shadow-suite utilities and related account-management behavior.
- **Integration role**: Stabilizes default policy context so `chage` interactive behavior is tested under known defaults.
- **Risks / study notes**: Many options are PAM-obsoleted; test outcomes should focus on fields `chage` actually reads/writes, not legacy knobs.

### `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config/etc/passwd`
- **Purpose**: Account list fixture, including target users for aging-field scenarios.
- **Important symbols/config**: `myuser1..myuser7` with UIDs `424242..424248`, shared GID `424242`, shell `/bin/bash`; system users mostly `/bin/sh`/locked service shells.
- **Dependencies**: Account names must map to `shadow`; GID references depend on `group`.
- **Integration role**: Supplies identities that `chage` will query/update in `shadow`.
- **Risks / study notes**: Shared primary GID without matching group entry can be an intentional edge case; avoid assuming full account validity outside this test.

### `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config/etc/shadow`
- **Purpose**: Core `chage` test data containing password-aging fields and edge-case values.
- **Important symbols/config**:  
  - Field layout: `login:hash:lastchg:min:max:warn:inactive:expire:flag`.  
  - `myuser1` baseline (`12991:0:99999:7:::`).  
  - `myuser2` non-default aging (`12992:1:99996:5:::`).  
  - `myuser3/4` set absolute expiry (`expire=0` / `1`).  
  - `myuser5/6/7` set inactivity (`inactive=0` / `1`).
- **Dependencies**: Name matching with `passwd`; defaults contextualized by `login.defs`.
- **Integration role**: Encodes the exact state transitions/validation targets for interactive invalid-input handling in `chage`.
- **Risks / study notes**: Uses MD5-style `$1$` hashes (weak, but normal for fixtures). Boundary-like values (`0`, `1`, empty) are key: likely probing parsing/validation paths for invalid or corner interactive entries.

