# Research: sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/gshadow

Source group: `group-007255-3ffacead3564`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/group)
- **Purpose**: Baseline group database fixture for the subid test environment.
- **Important symbols/config**: Standard Debian-like system groups, including `root` (GID 0), `nogroup` (65534), and service groups like `www-data`, `crontab`, `Debian-exim`.
- **Dependencies**: Must stay consistent with `gshadow` group names and with GIDs referenced by `passwd`.
- **Integration role**: Provides a realistic `/etc/group` so subuid/subgid parsing is tested in a normal account database context.
- **Risks**: Name/GID mismatches against `gshadow` or `passwd` can create unrelated test failures that mask subuid-specific behavior.
- **Study notes**: Verify one-to-one group name coverage against `gshadow`; check whether any harness expects exact ordering.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/gshadow)
- **Purpose**: Shadowed group-password fixture paired with `/etc/group`.
- **Important symbols/config**: Most entries use `*` (non-login/locked), with `crontab:x::` and `Debian-exim:x::` present.
- **Dependencies**: Group names should match `/etc/group` exactly.
- **Integration role**: Keeps group shadow state valid so test focus remains on invalid `subuid`.
- **Risks**: Divergence from `/etc/group` can trigger parser/account-db errors unrelated to subid validation.
- **Study notes**: Confirm whether `x` vs `*` values are semantically relevant in this test suite or only syntactic fillers.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/passwd)
- **Purpose**: Base user database fixture for test execution.
- **Important symbols/config**: System/service users only; `root` UID/GID 0; `nobody` 65534; many non-interactive shells (`/bin/sh`, `/bin/false`).
- **Dependencies**: Usernames must align with `/etc/shadow`; primary GIDs should exist in `/etc/group`.
- **Integration role**: Supplies canonical account identities (especially `root`) referenced by `subuid`/`subgid`.
- **Risks**: Missing user for subid owner (e.g., `root`) would change failure mode from “invalid subuid format” to “unknown user”.
- **Study notes**: Confirm harness behavior when passwd/shadow are minimal vs full; this fixture appears intentionally realistic.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/shadow)
- **Purpose**: Password-aging/shadow counterpart to `/etc/passwd`.
- **Important symbols/config**: `root::...` has empty password field; most system users are `*`; `Debian-exim:!` locked.
- **Dependencies**: Username alignment with `/etc/passwd`.
- **Integration role**: Ensures authentication metadata is parseable so subid test path is isolated.
- **Risks**: Empty root password may be intentional fixture shorthand but could be unsafe outside test isolation.
- **Study notes**: For subid-focused debugging, treat shadow aging values (`12977`, `99999`, etc.) as background unless harness asserts them.

### [config/etc/subgid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/subgid)
- **Purpose**: Control/valid subordinate GID allocation fixture.
- **Important symbols/config**: Single mapping `root:100000:599990001` (very large range count).
- **Dependencies**: `root` must exist in passwd; parser must accept large numeric values within implementation limits.
- **Integration role**: Likely proves that subgid is not the failing input in this case, isolating failures to `subuid`.
- **Risks**: Large count may expose integer-overflow or boundary-check bugs in weak parsers.
- **Study notes**: Compare accepted numeric bounds for `subgid` vs `subuid` in shadow subid parser code.

### [config/etc/subuid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/subuid)
- **Purpose**: Primary negative-test fixture containing malformed subordinate UID entries.
- **Important symbols/config**:
  - `root:-1:10000` (invalid negative start)
  - `root:100000:-1` (invalid negative count)
  - `root:100000a:10000` (non-numeric start)
  - `root:100000:10000a` (non-numeric count)
  - `root:200000:10000` (valid-looking trailing entry)
- **Dependencies**: Parser/validator rules for signedness and strict numeric tokenization; `root` identity from passwd.
- **Integration role**: Drives `70_invalid_subuid_file4` by mixing invalid and valid lines to test rejection/handling strategy.
- **Risks**: If parser partially accepts malformed records, privilege boundary issues can occur; behavior on mixed-validity files (fail-fast vs skip-invalid) is security-critical.
- **Study notes**: Key question for this case is expected semantics when invalid and valid lines coexist: entire file invalidation or selective acceptance.

