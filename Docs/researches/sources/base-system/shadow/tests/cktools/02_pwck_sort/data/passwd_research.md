# Research: sources/base-system/shadow/tests/cktools/02_pwck_sort/data/passwd

Source group: `group-004832-3a09a2da121a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/data/passwd`

- **Purpose**
  - Test fixture for `pwck` sorting/consistency behavior in `shadow` test suite (`02_pwck_sort`).
  - Represents a realistic `/etc/passwd`-style dataset with system users, service users, one regular user (`foo`), and `nobody`.

- **Important symbols/configuration**
  - Standard 7-field `passwd` format: `name:passwd:uid:gid:gecos:home:shell`.
  - Password field is `x` for all entries, implying password hashes are expected in companion `shadow`.
  - UID progression is mostly ascending (0,1,2,...,13,33,...,102,1000,65534), useful for sort/order checks.
  - Shells include `/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync` to cover non-login/service accounts.

- **Dependencies**
  - Paired directly with the sibling `data/shadow` fixture (same account names/order).
  - Consumed by test harness around `pwck`/`cktools` in this directory.

- **Integration role**
  - Baseline account database input for validation logic: ordering, field parsing, and passwd↔shadow correspondence.
  - Likely used to assert “already sorted/valid” behavior before introducing malformed permutations in other cases.

- **Risks / edge coverage notes**
  - Strong on account variety, but narrow on malformed syntax cases (no missing fields, duplicates, invalid UID text).
  - Includes locked/non-login shells but does not stress unusual delimiters or whitespace issues.

- **Study notes**
  - Good reference for canonical legacy Unix account sets and service-user patterns.
  - The deliberate inclusion of `foo` (UID 1000) helps separate system vs normal-user semantics in checks.

---

## FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/data/shadow`

- **Purpose**
  - Companion fixture to `passwd` for `/etc/shadow` data in the same sort/consistency test scenario.
  - Validates that password-aging/account-lock metadata aligns with passwd entries.

- **Important symbols/configuration**
  - Standard 9-field shadow format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Password markers used:
    - `$1$...` for `root` (MD5 crypt-style hash in fixture).
    - `*` for many system users (non-login/disabled password auth).
    - `!` for explicitly locked accounts (`Debian-exim`, `foo`).
  - Aging values are uniform for most users (`12977:0:99999:7`), with `root` using a different `lastchg` (`12991`).

- **Dependencies**
  - Must stay synchronized with `data/passwd` usernames and ordering for one-to-one checks.
  - Parsed by same test tooling (`pwck`-adjacent checks).

- **Integration role**
  - Provides the “shadow side” of account integrity checks: matching principals, lock state parsing, and aging-field handling.
  - Supports sort tests by mirroring passwd entry ordering.

- **Risks / edge coverage notes**
  - Limited crypt algorithm diversity (only one hashed example, MD5-style).
  - Does not cover malformed aging fields, empty mandatory fields, or duplicate users.

- **Study notes**
  - Useful mini-corpus for understanding practical meanings of `*` vs `!` in shadow password field.
  - Reinforces that test intent is likely structural/order correctness, not password-hash algorithm validation.

