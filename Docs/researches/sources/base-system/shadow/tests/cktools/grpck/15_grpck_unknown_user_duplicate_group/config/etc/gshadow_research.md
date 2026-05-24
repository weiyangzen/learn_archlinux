# Research: sources/base-system/shadow/tests/cktools/grpck/15_grpck_unknown_user_duplicate_group/config/etc/gshadow

Source group: `group-004880-45161d187609`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary fixture for `grpck` validation in test case `15_grpck_unknown_user_duplicate_group`; encodes the group database with intentionally bad membership data.
- **Important symbols/config:** `foo:x:1000:daemon,foo2,foo2,bin` is the key line. It combines:
  - unknown member `foo2` (not expected in `passwd`)
  - duplicate member `foo2` listed twice
- **Dependencies:** Must be interpreted against `config/etc/passwd` (user existence) and `config/etc/gshadow` (member/admin consistency).
- **Integration role:** Drives the actual failure conditions this test name describes (`unknown_user` + `duplicate_group` in member list semantics).
- **Risks:** If parsers normalize duplicates before checks, duplicate-detection coverage can be lost. If unknown-user checks only validate primary group IDs and not supplementary members, `foo2` may be missed.
- **Study notes:** Most other lines are baseline system groups, likely included to mimic realistic `/etc/group` and avoid false positives from minimal synthetic data.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for the same test; provides secure group metadata and member/admin lists.
- **Important symbols/config:** `foo:*::daemon,bin` omits `foo2` entirely and has no duplicate entries, unlike `/etc/group`.
- **Dependencies:** Cross-checked with `config/etc/group` for membership parity and with `config/etc/passwd` for account existence.
- **Integration role:** Lets the test exercise whether `grpck` reports/fixes divergence between `group` and `gshadow` in addition to unknown/duplicate member handling.
- **Risks:** Tool behavior may vary on which file is treated as authoritative (`group` vs `gshadow`) during repair mode; mismatch can cause nondeterministic expected output if not pinned.
- **Study notes:** Password field usage varies (`*` vs `x`) across entries; this may be benign fixture realism unless a specific sub-check targets group password markers.

### `config/etc/passwd`
- **Purpose:** User-account reference set used by `grpck` to validate group member names.
- **Important symbols/config:** Contains `foo` user (`uid/gid 1000`) but no `foo2`, making `foo2` in `/etc/group` definitively unknown. Includes `daemon` and `bin`, which are valid members.
- **Dependencies:** Consumed alongside `/etc/group` and `/etc/gshadow`; user names here are the authority for membership existence checks.
- **Integration role:** Enables precise expected diagnostics: one valid custom user (`foo`), one invalid member token (`foo2`), and duplicate token behavior.
- **Risks:** If test harness injects NSS sources beyond file backend, “unknown user” could be masked; fixture assumes file-local identity resolution.
- **Study notes:** Standard system account set is intentionally broad, reducing accidental unknown-user noise from baseline groups.

### `config/etc/shadow`
- **Purpose:** Password-shadow companion for `passwd`; mostly environmental completeness for account-tool tests.
- **Important symbols/config:** Includes entries for all users in `passwd`, including `foo` and `Debian-exim` with locked passwords (`!`), and service accounts with `*`.
- **Dependencies:** Primarily tied to `passwd` consistency; not central to group membership logic but often required by account-check tooling setups.
- **Integration role:** Helps keep fixture set coherent for tools that open multiple auth DB files even when testing `grpck`.
- **Risks:** Low direct risk to this specific scenario; mismatches here could create unrelated failures that obscure `grpck` member-validation intent.
- **Study notes:** Presence of a real hash for `root` and locked/non-login service accounts suggests fixture realism rather than minimality.

