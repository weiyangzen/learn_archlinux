# Research: sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/data/passwd

Source group: `group-004592-11ae55b9a439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/data/passwd`
- Purpose: Test fixture for `chage` behavior in a controlled account database; simulates `/etc/passwd` content for the `15_chage-I_no_shadow_entry` case.
- Important symbols/configuration: Standard system accounts plus `foo:abc:1000:1000::/nonexistent:/bin/sh`. `foo` has a direct passwd-field secret (`abc`) instead of `x`, which is useful for testing shadow/non-shadow edge handling.
- Dependencies: Parsed with libc/NSS-style passwd semantics (`name:passwd:uid:gid:gecos:home:shell`); expected to be paired with the fixture `shadow` file.
- Integration role: Provides the account universe and UID/GID mapping the test harness uses before invoking `chage -I ...` logic.
- Risks: Cross-file mismatch risk if passwd usernames diverge from shadow entries; direct passwd secrets can trigger code paths different from normal `x`+shadow deployments.
- Study notes: Compare target user(s) referenced by the test script against this list, especially `foo` and `bin`, to understand whether the case is “missing shadow entry” vs “shadow-aging field edge case.”

## `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/data/shadow`
- Purpose: Companion shadow fixture for the same test case; defines password-aging and lock state used by `chage`.
- Important symbols/configuration: Most service accounts use `*` (non-login), `Debian-exim`/`foo` use `!` (locked), and `bin` has sparse fields `bin:*:::::12::` (notably sets inactive-days while leaving earlier aging fields empty).
- Dependencies: Parsed as shadow format (`name:passwd:lastchg:min:max:warn:inactive:expire:flag`) and correlated with `passwd` by username.
- Integration role: Drives the exact aging metadata `chage -I` reads/writes; likely central to this negative/edge-path test name.
- Risks: Sparse/partially empty fields may behave differently across parser strictness levels; ordering anomalies or unexpected defaults can hide whether failure is from “missing entry” or “incomplete entry.”
- Study notes: Confirm in the test driver which username is passed to `chage`; this file suggests the scenario may hinge on unusual/incomplete aging data as much as true absence.

