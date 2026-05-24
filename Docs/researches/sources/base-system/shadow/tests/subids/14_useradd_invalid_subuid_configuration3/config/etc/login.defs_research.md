# Research: sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/config/etc/login.defs

Source group: `group-007031-ab1998c24b54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Baseline group database fixture for the test environment.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `users`, `nogroup`, `crontab`, `Debian-exim`) with fixed GIDs.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Lets `useradd`/NSS resolve existing groups while subuid validation is exercised.
- **Risks:** Name/GID mismatch with `passwd` or `gshadow` can cause failures unrelated to subuid logic.
- **Study notes:** This file appears intentionally “normal” so the test isolates subordinate-ID config behavior.

## `config/etc/gshadow`
- **Purpose:** Shadow-group companion for `group`.
- **Important symbols/config:** One line per group; mostly locked (`*`), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must mirror `group` entries exactly by name.
- **Integration role:** Completes a realistic `/etc` auth dataset used by shadow tools.
- **Risks:** Drift from `group` could create noisy test failures.
- **Study notes:** No subid data here; mainly fixture completeness.

## `config/etc/login.defs`
- **Purpose:** Core test driver for this case; config consumed by `useradd`.
- **Important symbols/config:**  
  - `SUB_UID_MIN 100000`  
  - `SUB_UID_MAX 100000`  
  - `SUB_UID_COUNT 2`  
  This defines a 1-ID range but requests 2 IDs, which is internally inconsistent.
- **Dependencies:** Parsed by shadow utilities (`useradd` path for subordinate UID allocation); interacts with `/etc/subuid`.
- **Integration role:** Creates the invalid subordinate-UID configuration that this test case targets.
- **Risks:** If parser/validator behavior changes, expected failure mode/message may change.
- **Study notes:** Other values are largely default-like; subuid triplet is the key signal in this fixture.

## `config/etc/passwd`
- **Purpose:** Baseline account database for the test rootfs.
- **Important symbols/config:** Only system/service users; no normal UID>=1000 users.
- **Dependencies:** Must align with `group` (primary GIDs) and `shadow` (same usernames).
- **Integration role:** Provides stable existing-user state while testing creation logic.
- **Risks:** Inconsistency with `shadow` can break account lookups before subuid checks run.
- **Study notes:** Minimal, controlled user set reduces side effects in `useradd` tests.

## `config/etc/shadow`
- **Purpose:** Password-aging/auth shadow entries matching `passwd`.
- **Important symbols/config:** Mostly locked passwords (`*`), `root` empty password field, `Debian-exim` disabled (`!`).
- **Dependencies:** Username parity with `passwd`.
- **Integration role:** Maintains valid account metadata so test focus remains subid config validation.
- **Risks:** Unexpected auth-policy interpretation could affect unrelated flows, but likely irrelevant for this test’s target path.
- **Study notes:** Typical fixture content; no subordinate-ID parameters here.

## `config/etc/subgid`
- **Purpose:** Subordinate GID mapping file fixture.
- **Important symbols/config:** Empty file.
- **Dependencies:** Would be used by group/subgid allocation logic if enabled in config.
- **Integration role:** Indicates no preexisting subordinate GID assignments.
- **Risks:** If test unexpectedly touches subgid allocation, emptiness may alter behavior.
- **Study notes:** `login.defs` has `SUB_GID_*` commented out, so this is likely intentionally inert.

## `config/etc/subuid`
- **Purpose:** Subordinate UID mapping file fixture.
- **Important symbols/config:** Empty file.
- **Dependencies:** Read/written by subordinate UID allocation logic in shadow tools.
- **Integration role:** Combined with invalid `SUB_UID_*` settings, this supports a deterministic “cannot allocate valid subuid range” scenario.
- **Risks:** If code path assumes existing entries, empty state may produce a different error branch.
- **Study notes:** Critical context: failure is driven by config constraints, not by collisions in existing mappings.

