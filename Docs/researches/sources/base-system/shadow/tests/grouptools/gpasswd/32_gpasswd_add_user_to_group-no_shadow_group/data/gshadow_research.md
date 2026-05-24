# Research: sources/base-system/shadow/tests/grouptools/gpasswd/32_gpasswd_add_user_to_group-no_shadow_group/data/gshadow

Source group: `group-005865-d030777b15d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/32_gpasswd_add_user_to_group-no_shadow_group/data/group`
- **Purpose**: Test fixture for `/etc/group` input in a `gpasswd -a` scenario (`no_shadow_group` case).
- **Important symbols/config**:
  - Format is `group_name:passwd_field:gid:members`.
  - `foo` user exists as a standalone group (`foo:x:1000:`) and appears as a member in `bin` and `users`.
  - `users:x:100:foo` is the main non-system membership-bearing group besides `bin`.
  - `x` in passwd field indicates shadowed group password handling is expected via `/etc/gshadow`.
- **Dependencies**:
  - Consumed by shadow test tooling that simulates NSS/group DB files.
  - Semantics depend on `group(5)` parsing rules and `gpasswd` behavior.
- **Integration role**:
  - Acts as the authoritative visible membership list before mutation.
  - Paired with sibling `gshadow` fixture to validate synchronized updates or error paths.
- **Risks / edge cases**:
  - If test logic assumes strict group ordering, this Debian-like system group list can hide ordering bugs.
  - Membership for `foo` in multiple groups can mask duplicate-add handling issues.
- **Study notes**:
  - Useful baseline to diff pre/post test output: focus on targeted group member list and whether `foo` gets appended vs duplicated.

### `sources/base-system/shadow/tests/grouptools/gpasswd/32_gpasswd_add_user_to_group-no_shadow_group/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for the same `gpasswd` test case; validates shadow-group side effects.
- **Important symbols/config**:
  - Format is `group_name:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password); some use `x` (`crontab`, `Debian-exim`, `bin`), creating mixed password-field states.
  - `users:*::foo` and `bin:x::foo` mirror member data relevant to `foo`.
  - `bin` appears at file end (not aligned with `/etc/group` order), which can exercise name-based lookup rather than positional assumptions.
- **Dependencies**:
  - Parsed by `gpasswd`/shadow library code following `gshadow(5)` rules.
  - Must stay logically consistent with paired `group` fixture for the same groups.
- **Integration role**:
  - Provides privileged/hidden group metadata source that `gpasswd` should also update when adding members.
  - Critical for tests around missing/inconsistent shadow-group handling implied by `no_shadow_group`.
- **Risks / edge cases**:
  - Any group present in `/etc/group` but absent/misaligned in `/etc/gshadow` can trigger failure or repair paths; this fixture likely probes that class of behavior.
  - Mixed `*`/`x` password tokens may expose parser or normalization bugs if code assumes one style.
- **Study notes**:
  - For debugging, compare member field changes in both files for the target group; mismatch indicates partial update logic.

