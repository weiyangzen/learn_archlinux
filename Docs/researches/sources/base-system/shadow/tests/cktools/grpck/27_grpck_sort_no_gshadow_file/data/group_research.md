# Research: sources/base-system/shadow/tests/cktools/grpck/27_grpck_sort_no_gshadow_file/data/group

Source group: `group-004912-85f45f34272e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/27_grpck_sort_no_gshadow_file/data/group`

### Purpose
Static test fixture for `grpck` in shadow’s `cktools` suite, specifically scenario **“sort, no gshadow file”**.  
It models a realistic `/etc/group`-style file used as input when validating behavior without a companion `/etc/gshadow`.

### Important symbols / configuration
- Format per line: `group_name:password_field:gid:members`.
- `password_field` is consistently `x` (placeholder, typical shadow-managed layout).
- Mostly system groups with low GIDs, then regular/user-defined groups:
  - `users:x:100:foo` includes member `foo`.
  - `foo:x:1000:` as a user-private group.
  - `nogroup:x:65534:` boundary-style high GID case.
- Ordering appears canonical/system-like and stable, suitable for sort/normalization checks.

### Dependencies
- Consumed by shadow test harness under `tests/cktools/grpck/...`.
- Implicit dependency on `grpck` parser semantics for `/etc/group` line structure.
- Scenario dependency: absence of `gshadow` companion file is part of test setup.

### Integration role
- Acts as deterministic input data for regression testing of `grpck` behavior when:
  - group entries are already well-formed,
  - membership fields are mostly empty,
  - no `gshadow` backing data exists.
- Likely paired with expected output/status checks in neighboring test assets/scripts.

### Risks / edge considerations
- Dataset is “clean”; limited malformed/duplicate coverage (no invalid lines, no duplicate names/GIDs).
- Assumes locale/ordering-insensitive interpretation unless harness enforces exact textual sort.
- Real-world variance (non-`x` password fields, multiple members, unusual characters) is not represented.

### Study notes
- Good baseline fixture for parser + stable-sort path, not a stress corpus.
- Key verification point is interaction between `grpck` and missing `gshadow`, not syntax recovery.
- `users` + member `foo` and separate `foo` group provide a minimal membership linkage case.

