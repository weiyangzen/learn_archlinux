# Research: sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/gshadow

Source group: `group-006995-89ba5979436b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/group`

- **Purpose**: Group database fixture for a `shadow` test scenario (`subids/05_useradd_fill_gap_start`), providing baseline GID namespace and group names before `useradd` runs.
- **Important configuration**: Standard Debian-like system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with fixed GIDs; no explicit member lists.
- **Dependencies**: Must stay consistent with `gshadow` entries (same group names) and with `passwd` primary GIDs.
- **Integration role**: Defines available/occupied GIDs so test behavior focuses on subid allocation rather than group creation edge cases.
- **Risks / study notes**: Any mismatch with `gshadow` or `passwd` can make failures unrelated to subid logic; high/legacy IDs (e.g., `65534`) help emulate realistic system state.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture to `/etc/group`.
- **Important configuration**: One line per group; mostly `*` (no usable group password), with `crontab` and `Debian-exim` using `x`; empty admin/member fields.
- **Dependencies**: Must align one-to-one with `/etc/group` group names.
- **Integration role**: Lets `useradd`/group handling code run against a complete, coherent group + gshadow dataset.
- **Risks / study notes**: Divergence from `/etc/group` can trigger parser/consistency errors that mask subuid/subgid test intent.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/passwd`

- **Purpose**: User account fixture for test startup state.
- **Important configuration**: Only system/service accounts plus `nobody`; no normal human user entries. Includes primary UID/GID mappings and shells (`/bin/sh`, `/bin/false`, etc.).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames must have corresponding `/etc/shadow` entries.
- **Integration role**: Provides occupied UID space and account namespace while keeping test focused on subid assignment for newly added users.
- **Risks / study notes**: If UID/GID relations are inconsistent, `useradd` may fail for account-db reasons before subid gap logic is exercised.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important configuration**: Entries for each passwd user; most accounts locked (`*`), `Debian-exim` disabled (`!`), root has empty hash field here.
- **Dependencies**: Must match usernames in `/etc/passwd` exactly.
- **Integration role**: Ensures account creation/modification paths can run with expected shadow semantics in test environment.
- **Risks / study notes**: Username mismatches or malformed aging fields can cause auth-db parse failures unrelated to subid behavior.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/subgid`

- **Purpose**: Initial subordinate GID allocation fixture.
- **Important configuration**: Single mapping: `root:110000:10000`.
- **Dependencies**: Parsed alongside `/etc/subuid`; consumed by `useradd`/libsubid allocation logic.
- **Integration role**: Creates a partially occupied subgid namespace so test can verify “fill gap from start” behavior for new allocations.
- **Risks / study notes**: Sparse fixture is intentional; changing this line materially changes expected allocation start/gap outcomes.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/subuid`

- **Purpose**: Initial subordinate UID allocation fixture (mirror concept of subgid).
- **Important configuration**: Single mapping: `root:110000:10000`.
- **Dependencies**: Works with `/etc/subgid` and `useradd` subid policy/config defaults used by the test harness.
- **Integration role**: Establishes one occupied range, leaving earlier/later gaps for allocator behavior validation.
- **Risks / study notes**: This file is central to the test’s target condition; even small edits shift expected range selection and can invalidate assertions.

