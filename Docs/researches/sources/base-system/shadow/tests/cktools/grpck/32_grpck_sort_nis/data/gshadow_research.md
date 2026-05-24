# Research: sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/data/gshadow

Source group: `group-004930-d9892c151a6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/data/group)

- **Purpose**: Test fixture for `grpck` behavior with mostly normal `/etc/group` data plus NIS-style compatibility entries.
- **Important symbols/config**
  - Standard group records: `name:x:gid:members`.
  - Local groups are mostly ordered by ascending GID (`0..65534` with gaps).
  - `users:x:100:foo` provides a non-empty membership case.
  - NIS compatibility lines at end:
    - `+:::` (include all NIS groups),
    - `+foo1:::` (include specific NIS group),
    - `-foo2:` (exclude specific NIS group).
- **Dependencies**: Parsed by shadow `grpck` test logic; semantics depend on libc/NSS-style group/NIS compatibility parsing conventions.
- **Integration role**: Input dataset for `32_grpck_sort_nis`, likely validating sort/check logic does not break or mis-handle `+/-` NIS directives.
- **Risks**
  - Sorting logic may incorrectly reorder or validate `+/-` lines as normal groups.
  - Parsers may treat NIS entries as malformed because of atypical field content.
  - Membership consistency checks can flag differences versus `gshadow` if strict sync is enforced.
- **Study notes**
  - Keep in mind `+/-` entries are control directives, not ordinary local groups.
  - Test includes both “all NIS” and “specific include/exclude” cases in one file.

### FILE: [sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/data/gshadow)

- **Purpose**: Companion `/etc/gshadow` fixture for the same `grpck` test scenario.
- **Important symbols/config**
  - Format used: `group:passwd:admins:members`.
  - Most entries use `*` in password field; `crontab` and `Debian-exim` use `x`.
  - No NIS `+/-` compatibility lines present here.
  - Member/admin lists are empty across entries.
- **Dependencies**: Consumed jointly with `group` by `grpck` to validate cross-file coherence and structural correctness.
- **Integration role**: Baseline shadow-group mapping for local groups while NIS directives exist only in `group`.
- **Risks**
  - Tools that expect one-to-one semantic sync may react to `group` membership (`users:...:foo`) not mirrored in gshadow members.
  - Different password markers (`*` vs `x`) can expose edge behavior in validation.
  - Absence of NIS directives in `gshadow` may be a deliberate edge case; incorrect assumptions could cause false failures.
- **Study notes**
  - This pairing appears designed to isolate `group`-side NIS sorting/validation behavior.
  - Useful case for checking whether `grpck` treats NIS lines as exempt from normal cross-file matching.

