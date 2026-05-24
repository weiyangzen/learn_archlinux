# Research: sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/config/etc/gshadow

Source group: `group-005071-6100a90bee8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in a conversion test case focused on removing entries that exist only in shadow-side files.
- **Important symbols/configuration:**
  - Standard system groups (`root`, `daemon`, `www-data`, etc.) with fixed low GIDs.
  - `users:x:100:foo` links user `foo` as a supplementary member.
  - Explicit local group `foo:x:1000:` exists here and should have a matching `gshadow` entry.
- **Dependencies:** Paired with `gshadow` for group-password metadata; indirectly tied to `passwd` user set for membership consistency.
- **Integration role:** Canonical non-shadow group database used as source-of-truth for deciding whether a `gshadow` entry is valid or shadow-only.
- **Risks:** Any parser/test logic that assumes exact distro group lists may be brittle; membership (`users` containing `foo`) can mask missing primary/supplementary mapping issues.
- **Study notes:** Key reconciliation check is whether groups present in `gshadow` but absent here (notably `bar`) are pruned.

### FILE: `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/config/etc/gshadow`
- **Purpose:** Shadow group database fixture containing one deliberate shadow-only entry to validate cleanup behavior.
- **Important symbols/configuration:**
  - Mostly mirrors `/etc/group` with `*`-locked group passwords.
  - `crontab:x::` and `Debian-exim:x::` use `x` instead of `*`, useful for testing non-uniform password markers are preserved.
  - `bar:*::` exists only here (no corresponding `/etc/group` entry).
- **Dependencies:** Must be reconciled against `/etc/group`; consumed by conversion tooling in `convtools` tests.
- **Integration role:** Negative-test input ensuring converter removes orphaned `gshadow` principals while retaining valid mirrored entries.
- **Risks:** If tool normalizes all password markers, it may unintentionally alter `x`/`*` semantics while removing orphans.
- **Study notes:** Expected invariant after conversion: `set(gshadow groups) == set(group groups)`.

### FILE: `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/config/etc/passwd`
- **Purpose:** Primary account database fixture for user-side conversion validation.
- **Important symbols/configuration:**
  - System users with typical low UIDs and shell/home defaults.
  - `foo:x:1000:1000::/home/foo:/bin/false` is the only local-style non-system account.
  - Includes `nobody` and service account `Debian-exim`, matching shadow entries.
- **Dependencies:** Baseline for `shadow` reconciliation by `pwconv`-style tooling.
- **Integration role:** Defines authoritative user list; any `shadow` login entry absent here should be considered shadow-only.
- **Risks:** UID/GID assumptions are Debian-like; tests may fail if harness injects distro-specific normalization.
- **Study notes:** `bar` is intentionally absent here, setting up the orphaned `shadow` case.

### FILE: `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/config/etc/shadow`
- **Purpose:** Shadow password database fixture with one deliberate orphan user to test removal logic.
- **Important symbols/configuration:**
  - Typical locked service entries (`*`) and disabled login markers (`!`) for `Debian-exim`/`foo`.
  - Includes hashed root password and aging fields (`lastchg:min:max:warn` pattern).
  - `bar:!:...` exists only in `shadow` (no `/etc/passwd` counterpart).
- **Dependencies:** Must reconcile against `/etc/passwd`; used by conversion tool under test.
- **Integration role:** Validates that conversion removes `shadow`-only user entries while preserving legitimate account aging/password records.
- **Risks:** Over-aggressive cleanup could remove valid but unusual accounts; under-aggressive cleanup leaves stale credentials.
- **Study notes:** Core post-condition to verify is that `bar` is removed and all passwd-backed accounts remain unchanged in status/aging fields.

