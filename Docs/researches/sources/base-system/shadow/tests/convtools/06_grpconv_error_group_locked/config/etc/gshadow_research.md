# Research: sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/config/etc/gshadow

Source group: `group-005045-3e341bfa30b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/config/etc/group`

- **Purpose**: Test fixture for `grpconv` error handling in a pre-shadowed/partially inconsistent group database state.
- **Important symbols/config**:
  - Most system groups use password field `x` (shadowed placeholder).
  - `users:x:100:foo` includes member `foo`.
  - `foo:$1$foogroupPassword:1000:` stores a hashed group password directly in `/etc/group` (legacy/non-shadow style).
- **Dependencies**:
  - Should align with `/etc/gshadow` by group name.
  - Member names should exist in `/etc/passwd` for full integrity checks.
- **Integration role**: Supplies the primary input that `grpconv` migrates/synchronizes into `/etc/gshadow`.
- **Risks**:
  - `foo` member does not exist in provided `passwd` (orphan member reference).
  - `foo` group exists here but not in `gshadow`, creating deliberate mismatch.
- **Study notes**: Key trigger appears to be “mixed state” (`x` groups plus one hashed group password); verify expected exit code/error text in harness.

### FILE: `sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/config/etc/gshadow`

- **Purpose**: Companion shadow-group fixture representing an existing, mostly locked `gshadow`.
- **Important symbols/config**:
  - Most entries: `*` in password field (locked/no direct group password use).
  - `crontab:x::` and `Debian-exim:x::` are atypical versus `*`, likely intentional edge data.
  - No `foo` entry, despite `foo` existing in `/etc/group`.
- **Dependencies**:
  - Expected 1:1 name correspondence with `/etc/group` for clean state.
- **Integration role**: Forces `grpconv` to reconcile existing `gshadow` with `group` and hit this scenario’s error path.
- **Risks**:
  - Missing `foo` and mixed lock markers may produce version-specific behavior (repair vs fail path).
- **Study notes**: Compare this fixture with neighboring test cases to isolate what specifically defines “group_locked” in suite semantics.

### FILE: `sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/config/etc/passwd`

- **Purpose**: Baseline account database for the test environment.
- **Important symbols/config**:
  - Standard system/service users only; no `foo` user.
  - `Debian-exim` has shell `/bin/false` (service account style).
- **Dependencies**:
  - Cross-checked by tools that validate group membership names.
- **Integration role**: Provides account context; indirectly impacts group integrity checks.
- **Risks**:
  - `users` group member `foo` (from `/etc/group`) is orphaned relative to this file.
- **Study notes**: If test pipeline runs `grpck`/integrity checks around `grpconv`, this orphan is likely relevant to observed diagnostics.

### FILE: `sources/base-system/shadow/tests/convtools/06_grpconv_error_group_locked/config/etc/shadow`

- **Purpose**: Shadow password baseline aligned with provided `passwd`.
- **Important symbols/config**:
  - `root` has an actual hash.
  - Most system users are `*` (disabled login password).
  - `Debian-exim:!` indicates locked password.
- **Dependencies**:
  - Should map 1:1 to `/etc/passwd` usernames.
- **Integration role**: Mostly environmental completeness for shadow-utils tests; not the primary focus of `grpconv` group conversion.
- **Risks**:
  - Low direct risk for this case unless harness performs full account/group consistency validation.
- **Study notes**: Confirms test fixture is intentionally realistic Debian-like data, not minimal synthetic-only entries.

