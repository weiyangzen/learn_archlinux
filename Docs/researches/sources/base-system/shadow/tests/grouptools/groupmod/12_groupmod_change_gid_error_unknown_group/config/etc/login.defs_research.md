# Research: sources/base-system/shadow/tests/grouptools/groupmod/12_groupmod_change_gid_error_unknown_group/config/etc/login.defs

Source group: `group-006206-9db80e1309a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for a `groupmod` negative test (`change_gid_error_unknown_group`).
- **Important symbols/config:**
  - Standard system groups plus test-relevant entries: `users:x:100:`, `nogroup:x:65534:`, `crontab:x:101:`, `Debian-exim:x:102:`, `foo:x:1000:`.
  - `foo` is the only obviously custom/non-base group in this fixture.
- **Dependencies:** Must stay aligned with `gshadow` group names; GIDs referenced from `passwd` primary-group field should exist here.
- **Integration role:** Baseline input for `groupmod`; test likely invokes `groupmod` on a non-existent group and verifies correct error handling without unintended database edits.
- **Risks:** Any mismatch with `gshadow` or accidental presence/absence of target group names can invalidate the test intent.
- **Study notes:** Presence of `foo` suggests tests distinguish “known existing group” from an intentionally unknown group argument.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config:**
  - One entry per group name in `group`.
  - Mostly locked passwords (`*`), with `crontab` and `Debian-exim` using `x`; `foo:*::`.
- **Dependencies:** Name-level synchronization with `/etc/group` is critical; `groupmod` updates typically need both files.
- **Integration role:** Ensures group tool behavior is exercised with both public and shadow group databases present.
- **Risks:** Missing/extra entries versus `group` can cause failures unrelated to “unknown group” logic.
- **Study notes:** Password marker differences are not central to GID-change behavior; structural consistency is the key test signal.

### `config/etc/login.defs`
- **Purpose:** Global shadow-utils configuration fixture used by account/group tools in test environment.
- **Important symbols/config:**
  - `GID_MIN 100`, `GID_MAX 60000` (relevant bounds for group operations).
  - Also defines `UID_MIN/UID_MAX`, logging/auth defaults, path defaults, aging defaults.
- **Dependencies:** Consumed by shadow utilities; behavior may vary if defaults/ranges differ.
- **Integration role:** Stabilizes tool runtime assumptions so test outcomes focus on the targeted error path.
- **Risks:** If parser behavior or defaults change, unrelated options could alter diagnostics or exit behavior.
- **Study notes:** For this specific unknown-group error test, `GID_*` is background context; group existence check should fail before range logic matters.

### `config/etc/passwd`
- **Purpose:** User account fixture providing UID/GID mappings for consistency checks during group operations.
- **Important symbols/config:**
  - Standard system/service users; primary GIDs map to groups in `group`.
  - No user appears to use `foo` (GID 1000) as primary group.
- **Dependencies:** Primary GID values should resolve in `/etc/group`; paired account names should exist in `/etc/shadow`.
- **Integration role:** Prevents side effects from missing account data while testing group-level error handling.
- **Risks:** Inconsistencies with `group`/`shadow` could trigger unrelated validation errors.
- **Study notes:** Lack of primary membership on `foo` reduces confounding interactions if other tests mutate `foo`.

### `config/etc/shadow`
- **Purpose:** Secure password-aging companion to `/etc/passwd` for full account DB realism in tests.
- **Important symbols/config:**
  - One entry per passwd user; mostly locked (`*`), `Debian-exim:!`, root has hashed password.
  - Uniform aging values (`:12977/12991:0:99999:7:::` style).
- **Dependencies:** Username synchronization with `/etc/passwd` required.
- **Integration role:** Ensures utilities that open/lock account DB files see a coherent environment.
- **Risks:** Missing user rows or malformed fields can fail tooling before reaching the intended `groupmod` error branch.
- **Study notes:** Content is largely scaffolding; structural validity matters more than credential semantics for this test.

