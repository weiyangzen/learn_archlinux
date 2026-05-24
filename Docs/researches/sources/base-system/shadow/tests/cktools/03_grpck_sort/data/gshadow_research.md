# Research: sources/base-system/shadow/tests/cktools/03_grpck_sort/data/gshadow

Source group: `group-004835-70c326f84c94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/cktools/03_grpck_sort/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/03_grpck_sort/data/group)

- **Purpose**: Expected post-`grpck -s` `/etc/group` fixture for the `03_grpck_sort` test; validates that group entries end up in deterministic sorted order.
- **Important symbols/configuration**:
  - Canonical `group` format: `name:passwd:gid:members`.
  - GIDs are in ascending numeric order (`0 ... 102, 1000, 65534`), which is the core assertion target for sorting behavior.
  - `users:x:100:foo` captures a non-empty membership list; most others have empty members.
- **Dependencies**:
  - Consumed by `grpck.test` via `../../common/compare_file.pl data/group /etc/group`.
  - Coupled to test setup from `config.sh`/`change_config` that installs fixture-backed `/etc/*` files before running `grpck -s`.
- **Integration role**:
  - Acts as golden output after `grpck -s`; if runtime `/etc/group` differs, test fails.
  - Must stay logically aligned with sibling `data/gshadow` group-name set/order.
- **Risks**:
  - Editing entries without preserving numeric-sort expectation can create false failures.
  - Name/order drift versus `data/gshadow` can break consistency checks in related tooling.
  - Membership semantics are minimally represented; future checks that validate member/admin sync could expose fixture gaps.
- **Study notes**:
  - This fixture tests **sorting**, not account policy correctness.
  - Presence of common Debian-style system groups suggests portability assumptions from Debian-like baselines.

## [sources/base-system/shadow/tests/cktools/03_grpck_sort/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/03_grpck_sort/data/gshadow)

- **Purpose**: Expected post-`grpck -s` `/etc/gshadow` fixture for the same sort test; ensures sorted group ordering is mirrored in shadow-group metadata.
- **Important symbols/configuration**:
  - Canonical `gshadow` format: `name:passwd:admins:members`.
  - Group-name order matches `data/group` line-for-line.
  - Password field is mostly `*`, with notable `x` for `crontab` and `Debian-exim`; this verifies sort should not normalize/change credential markers.
- **Dependencies**:
  - Compared in `grpck.test` with `../../common/compare_file.pl data/gshadow /etc/gshadow`.
  - Implicitly dependent on same test harness config swap/restore flow.
- **Integration role**:
  - Golden output confirming `grpck -s` preserves `gshadow` record content while reordering entries.
  - Companion to `data/group` for cross-file consistency under sorted state.
- **Risks**:
  - Any mismatch in group names/order versus `data/group` can invalidate expected behavior and obscure root cause.
  - Changing `*`/`x` markers alters security-related semantics and may accidentally test a different behavior than sorting.
- **Study notes**:
  - Empty `admins`/`members` fields keep focus on ordering, not membership reconciliation.
  - Fixture emphasizes that `grpck -s` test scope is structural ordering of entries across both files.

