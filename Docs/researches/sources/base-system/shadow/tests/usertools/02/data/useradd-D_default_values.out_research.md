# Research: sources/base-system/shadow/tests/usertools/02/data/useradd-D_default_values.out

Source group: `group-007311-c8a8f4e9229a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/02/data/useradd-D.out`

**Purpose**
- Golden-output fixture for a `shadow` test case around `useradd -D` (display default `useradd` settings).
- Encodes expected defaults when `SHELL` is explicitly set to `/bin/sh`.

**Important symbols / configuration**
- `GROUP=100`: default primary group ID for new users.
- `HOME=/home`: base home directory prefix.
- `INACTIVE=-1`: password inactivity lock disabled.
- `EXPIRE=`: no default account expiration date.
- `SHELL=/bin/sh`: default login shell is set.
- `SKEL=/etc/skel`: skeleton directory for populating new home dirs.
- `CREATE_MAIL_SPOOL=no`: mail spool creation disabled by default.

**Dependencies**
- Consumed by the shadow test harness under `tests/usertools/02`.
- Depends on deterministic formatting/output order from `useradd -D`.

**Integration role**
- Acts as an assertion target to verify compiled/runtime defaults are emitted as expected.
- Helps detect regressions in default shell handling and default-policy rendering.

**Risks**
- Fragile against distro/build-time policy differences (e.g., default group ID, shell, mail spool policy).
- Whitespace/order changes in command output can fail tests even if semantics are unchanged.

**Study notes**
- Compare directly with `useradd-D_default_values.out` to isolate behavior difference when shell default is unset vs set.
- Useful anchor for understanding which defaults are “empty” vs concretely assigned in this test suite.

---

### `sources/base-system/shadow/tests/usertools/02/data/useradd-D_default_values.out`

**Purpose**
- Companion golden fixture for default-value behavior of `useradd -D`.
- Represents expected output when no explicit default shell is configured (`SHELL=` empty).

**Important symbols / configuration**
- Same baseline keys as the other fixture:
  - `GROUP=100`
  - `HOME=/home`
  - `INACTIVE=-1`
  - `EXPIRE=`
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=no`
- Key distinction: `SHELL=` (empty), validating unset/default-empty shell output path.

**Dependencies**
- Read by the same usertools test scenario(s) as a comparison oracle.
- Implicit dependency on how shadow serializes absent defaults in `useradd -D` output.

**Integration role**
- Verifies that “unset shell” is preserved/printed as empty rather than normalized to `/bin/sh` or another fallback.
- Supports coverage of configuration-state transitions in user management defaults.

**Risks**
- Environment-specific default shell policies may conflict with this expected fixture.
- If upstream changes output normalization (e.g., auto-filling shell), this fixture will fail and require update.

**Study notes**
- Pairwise diff with `useradd-D.out` is the main signal: only `SHELL` differs.
- Good candidate for tracing test intent in nearby scripts/cases to confirm whether this is pre/post config mutation behavior.

