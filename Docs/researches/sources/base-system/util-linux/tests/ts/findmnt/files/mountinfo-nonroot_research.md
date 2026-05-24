# Research: sources/base-system/util-linux/tests/ts/findmnt/files/mountinfo-nonroot

Source group: `group-009424-c22bb67f5c69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/findmnt/files/mountinfo`
- Purpose: Baseline “clean-ish” Linux mount tree fixture for `findmnt` tests, exercising normal parsing of `/proc/*/mountinfo`-style rows.
- Important symbols/config:
  - Field structure is standard mountinfo: `mount_id parent_id major:minor root mountpoint options - fstype source super_options`.
  - Includes common fs types: `proc`, `sysfs`, `devtmpfs`, `devpts`, `tmpfs`, `ext3`, `ext4`, `cgroup`, `autofs`, `hugetlbfs`, `mqueue`, `fusectl`, `cifs`, `rpc_pipefs`.
  - Shows parent/child hierarchy and overmount behavior (for example autofs stubs later replaced by real mounts like `/dev/hugepages`, `/dev/mqueue`, `binfmt_misc`).
- Dependencies: Linux kernel mountinfo semantics; cgroup v1 layout; systemd autofs/cgroup conventions; network/filesystem entries (`cifs`, `gvfs`, NFS rpc pipefs) to cover non-core filesystems.
- Integration role: Reference input for parser/tree-building tests in `findmnt`, especially mount inheritance, fs-type decoding, option parsing, and replacement mounts on same mountpoint.
- Risks:
  - Fixture is tied to older system shapes (cgroup v1, ext3, systemd autofs details), so behavior expectations may diverge on modern hosts.
  - Reused mountpoints with multiple IDs can hide ordering-sensitive parser bugs if tests assume uniqueness.
- Study notes: Pay attention to IDs `33/38`, `36/39`, `35/42` (autofs -> concrete fs transitions) and mixed local/remote sources (`/dev/*`, `//foo.home/bar/`).

### FILE: `sources/base-system/util-linux/tests/ts/findmnt/files/mountinfo-messy`
- Purpose: Stress fixture with irregular/edge-case mountinfo content to validate robust parsing beyond idealized trees.
- Important symbols/config:
  - Contains propagation metadata: `shared:N`, `master:N`.
  - Includes unusual roots and paths: `/5` on `/dev/console`, double slashes and `//deleted` suffixes, duplicated target `/proc/sys/kernel/random/boot_id` with differing flags.
  - Uses read-only bind-like proc/sys views plus mixed RW super options.
  - Includes container-related path: `/run/systemd/nspawn/incoming`.
- Dependencies: Parser support for optional propagation fields, odd path tokens, and conflicting/duplicate entries; cgroup v1 controllers and namespace/container mount patterns.
- Integration role: Negative/robustness input for `findmnt` tests, ensuring it does not crash or mis-tokenize when mountinfo lines are semantically messy but syntactically valid.
- Risks:
  - Ambiguous duplicates and deleted-path artifacts can produce nondeterministic expectations if tests over-assume canonicalization.
  - If parser normalizes slashes or deleted markers aggressively, it may regress real-world compatibility.
- Study notes: Focus on lines `105/106/107` (`//deleted`), `225` (`/5` root), and propagation tags (`shared`, `master`) because these are typical failure points in token splitting and tree reconstruction.

### FILE: `sources/base-system/util-linux/tests/ts/findmnt/files/mountinfo-nonroot`
- Purpose: Non-root visibility fixture for `findmnt`, modeling a mountinfo view where some mounts are hidden or filtered.
- Important symbols/config:
  - Very close to `mountinfo` but missing the root filesystem entry (`mount_id 20`), while many entries still reference parent `20`.
  - Retains broad fs diversity and overmount patterns (`autofs` then real mounts), similar to baseline fixture.
- Dependencies: Kernel/user permission behavior for mountinfo exposure; parser logic that tolerates missing parent nodes.
- Integration role: Validates `findmnt` behavior when tree completeness is broken by privilege limits, ensuring graceful handling of orphaned parent references.
- Risks:
  - Code that assumes every parent ID exists can fail tree construction or misreport roots.
  - Tests may mask bugs if they do not assert expected behavior for orphan nodes explicitly.
- Study notes: Compare directly against `mountinfo`; the key research signal is not fs variety but the intentionally incomplete parent chain (non-root perspective).

