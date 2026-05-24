# Research: sources/base-system/shadow/tests/grouptools/gpasswd/16_gpasswd_change_member_list-no_gshadow_file/data/group

Source group: `group-005809-85f02da8d4e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/16_gpasswd_change_member_list-no_gshadow_file/data/group`

**Purpose**
- Test fixture for `gpasswd` behavior when modifying group member lists while **no `gshadow` file is present** (per test directory name).
- Provides a realistic `/etc/group`-style baseline with many system groups plus a target regular user/group entry (`foo`).

**Important symbols / configuration**
- Format is standard group DB: `group_name:password_placeholder:gid:member_list`.
- Key entries likely relevant to the test scenario:
  - `users:x:100:foo` (member list initially contains `foo`).
  - `foo:x:1000:` (separate group named `foo`, empty member list).
- Most other entries are canonical system groups and help simulate a normal distro group file.

**Dependencies**
- Consumed by shadow test tooling around `gpasswd` (and likely helper scripts that stage passwd/group files).
- Implicit dependency on parsers expecting strict `/etc/group` syntax and newline-delimited records.

**Integration role**
- Acts as input state for a regression/integration test case (`16_gpasswd_change_member_list-no_gshadow_file`).
- Lets the test verify that member-list changes are correctly applied to `group` even without `gshadow` sidecar metadata.

**Risks / edge considerations**
- If test logic matches by group name/member assumptions, both `users` and `foo` entries may be semantically important; accidental edits can invalidate intent.
- Changes in system-group set/order might break brittle golden-output comparisons.
- Missing `gshadow` is the core condition; introducing one in fixture setup would change test meaning.

**Study notes**
- Focus review on how the test mutates `users` membership and what output/state is asserted afterward.
- Confirm whether assertions check exact file content vs semantic membership, since this affects fixture maintenance sensitivity.

