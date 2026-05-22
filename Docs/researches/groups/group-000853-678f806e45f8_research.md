# Group Research Trace: group-000853-678f806e45f8

## Scope
This worker batch covers qgroup verification/repair and generic check-repair support in `sources/base-system/btrfs-progs/check`.

## Group summary
- `qgroup-verify.c/.h` provide the quota-group verification pipeline: load quota metadata, rebuild accounting from extent/backref graph, detect mismatches, print diagnostics, and optionally repair quota items.
- `repair.c/.h` provide lower-level fsck repair primitives reused broadly: unsafe key fixups, corrupt-block tracking, used-block discovery, block accounting rebuild, orphan dev-extent removal, and block checker integration.
- Together these files form a two-layer model:
- Policy/accounting layer for qgroups (`qgroup-verify*`).
- General repair primitives and metadata maintenance layer (`repair*`).

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/check/qgroup-verify.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/qgroup-verify.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/repair.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/check/repair.h_research.md`

## Notes
- All manifest files were read from local workspace and documented in manifest order.
- Outputs were limited to `Docs/researches` paths for this group.
