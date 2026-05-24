# Research: sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config/etc/gshadow

Source group: `group-004896-d2187645967d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config/etc/group`
- **Purpose:** Primary malformed input for `grpck` test case `21_grpck_invalid_group_name`.
- **Important symbols/configuration:** Contains standard system groups plus `f o o:x:1000:`; the group name includes spaces, which is the intentional invalid condition.
- **Dependencies:** Must be interpreted together with `gshadow` (same group namespace) and, indirectly, `passwd` (GID/user consistency checks).
- **Integration role:** Drives name-validation logic in `grpck` and likely triggers diagnostics before/alongside cross-file consistency checks.
- **Risks/edge behavior:** Invalid name may cascade into extra warnings (e.g., missing expected valid group `foo` for GID 1000); test harness must assert the intended error, not unrelated noise.
- **Study notes:** Track where `grpck` validates group-name grammar (allowed chars, whitespace rejection) and whether validation order affects reported errors.

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture matching `group` entries, including the same invalid name.
- **Important symbols/configuration:** `f o o:*::` mirrors malformed group name from `group`; most entries use locked/admin placeholders (`*` or `x`).
- **Dependencies:** Parsed jointly with `group` by `grpck`; name mismatch/invalidity checks depend on this 1:1 mapping.
- **Integration role:** Ensures test exercises both public and shadow group databases, not just one file.
- **Risks/edge behavior:** If parser handling differs between `group` and `gshadow`, this can expose inconsistent validation paths.
- **Study notes:** Verify whether `grpck` reports invalid names from both files or deduplicates by group key.

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config/etc/passwd`
- **Purpose:** Provides account baseline for group/account cross-validation during `grpck` execution.
- **Important symbols/configuration:** Includes user `foo:x:1000:1000:::/bin/false`; user’s primary GID is `1000`.
- **Dependencies:** Linked to `group` via primary GID mapping and potential member-name validation.
- **Integration role:** Creates a realistic consistency context where GID 1000 exists but corresponding group name is malformed (`f o o` instead of valid `foo`).
- **Risks/edge behavior:** Could produce additional diagnostics about primary group naming/lookup, depending on `grpck` implementation.
- **Study notes:** Check whether `grpck` uses only GID existence or also enforces canonical name expectations for primary groups.

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config/etc/shadow`
- **Purpose:** Completes account fixture set; mostly environmental support for a full `/etc`-style test config.
- **Important symbols/configuration:** Standard locked/password states; includes `foo:!` and `Debian-exim:!`.
- **Dependencies:** Primarily relevant to `pwck`; for `grpck`, likely incidental unless shared setup tooling expects all account DB files present.
- **Integration role:** Keeps fixture coherent and reusable across checker-tool tests that may load multiple account databases.
- **Risks/edge behavior:** Minimal direct risk for invalid-group-name logic; stale shadow/passwd mismatches could add unrelated noise if broader checks run.
- **Study notes:** Treat as baseline context, not the trigger for this specific invalid-group-name test.

