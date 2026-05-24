# Research: sources/base-system/shadow/tests/cktools/pwck/07_pwck_missing_field_shadow_add/config/etc/gshadow

Source group: `group-004957-176a9fbda014`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `pwck` scenario; provides a mostly realistic Debian-style group database plus `foo:x:1000:`.
- **Important symbols/config**:
  - Group schema is `name:passwd:GID:members`.
  - `foo` group exists with GID `1000`, aligning with user `foo` in `passwd`.
- **Dependencies**:
  - Paired with `config/etc/gshadow` (group name parity expected).
  - Referenced indirectly by `pwck` and validated unchanged by `pwck.test`.
- **Integration role**:
  - Acts as a control file: test asserts `/etc/group` is not modified.
- **Risks**:
  - If `foo` group is removed/renamed or GID mapping changes, test behavior may shift from “shadow field repair” to broader account consistency errors.
- **Study notes**:
  - Large static system-group set is intentional noise to mimic real systems while isolating the shadow-entry defect.

### `config/etc/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture accompanying `group`.
- **Important symbols/config**:
  - Gshadow schema is `name:passwd:admins:members`.
  - `foo:*::` exists (no admins/members).
  - Mix of `*` and `x` password markers (`crontab`, `Debian-exim`) mirrors varied real-world content.
- **Dependencies**:
  - Must stay aligned by group name with `config/etc/group`.
  - Compared unchanged at test end.
- **Integration role**:
  - Confirms this test is not about group/gshadow rewrite; only shadow should be mutated.
- **Risks**:
  - Any malformed gshadow line could introduce extra prompts and break the expected `pwck` interaction flow.
- **Study notes**:
  - `config.txt` mentions “group foo with typo in gshadow”; in this fixture, the key active fault is in `shadow`, not obviously in `foo`’s gshadow line.

### `config/etc/passwd`
- **Purpose**: Input `/etc/passwd` fixture containing user `foo` that should have a valid shadow entry.
- **Important symbols/config**:
  - Passwd schema is `name:passwd:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/home:/bin/sh` is the trigger account.
- **Dependencies**:
  - Cross-checked against `config/etc/shadow` for user-entry matching.
  - `foo` UID/GID aligns with `group`’s `foo` GID.
- **Integration role**:
  - Drives `pwck` to detect missing/invalid corresponding shadow entry.
  - Expected to remain unchanged after repair.
- **Risks**:
  - Changing/removing `foo` would eliminate the intended “add user to shadow” prompt path.
- **Study notes**:
  - Empty GECOS for `foo` is acceptable; not part of this failure mode.

### `config/etc/shadow`
- **Purpose**: Core fault-injection file; creates the “missing field in shadow” condition tested by `07_pwck_missing_field_shadow_add`.
- **Important symbols/config**:
  - Shadow schema expects 9 fields: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Faulty line: `foo:!:12977:0:99999:7::` (only 8 fields; missing final trailing field delimiter).
- **Dependencies**:
  - `pwck.exp` expects:
    1. “no matching password file entry in /etc/shadow” for `foo`,
    2. prompt to add `foo`,
    3. detection of invalid existing shadow line,
    4. prompt to delete invalid line.
  - Final file is validated against `data/shadow` (`foo:x:@TODAY@:0:99999:7:::`).
- **Integration role**:
  - Primary mutation target; this is the only db file expected to change.
- **Risks**:
  - Highly brittle to exact field count and prompt wording; small format edits can invalidate the scripted Expect sequence.
- **Study notes**:
  - This test exercises `pwck`’s two-step recovery logic: add missing logical entry, then remove malformed physical line, returning exit status `2` (“files updated”).

