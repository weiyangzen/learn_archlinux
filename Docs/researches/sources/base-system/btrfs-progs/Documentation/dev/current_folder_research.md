# Folder Research: sources/base-system/btrfs-progs/Documentation/dev

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 15
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/Documentation/dev/CmdLineConventions.rst`

- Status: `OK`
- Defines practical UI/CLI conventions for `btrfs-progs` commands: option naming, help text quality, output formatting, and verbosity behavior.
- - Core parser assumption: `getopt(3)`/`getopt_long` semantics.

### `sources/base-system/btrfs-progs/Documentation/dev/Copy-Design-r.png`

- Status: `OK`
- - Path: `sources/base-system/btrfs-progs/Documentation/dev/Copy-Design-r.png`
- - File type: PNG image, RGBA, 480x463, non-interlaced

### `sources/base-system/btrfs-progs/Documentation/dev/Developer-s-FAQ.rst`

- Status: `OK`
- Comprehensive contributor/developer process guide: patch tags, submission flow, patchset hygiene, mailing-list expectations, branch conventions, licensing/SPDX stance, and development-cycle timing.
- - Patch tags: `Signed-off-by`, `Reviewed-by`, `Acked-by`, `Tested-by`, `CC`, `Fixes`, ordering recommendations.

### `sources/base-system/btrfs-progs/Documentation/dev/Development-notes.rst`

- Status: `OK`
- Operational engineering playbook for kernel-side btrfs development: logging style, error/abort policy, coding preferences, debug configs, and fstests environment requirements.
- - Logging/trace conventions (`btrfs_err/warn/info`, `key=value` tracepoint formatting).

### `sources/base-system/btrfs-progs/Documentation/dev/Experimental.rst`

- Status: `OK`
- Documents how experimental features are enabled and guarded in userspace (`btrfs-progs`) and kernel btrfs.
- - Userspace enable flag: `./configure --enable-experimental`.

### `sources/base-system/btrfs-progs/Documentation/dev/GithubReviewWorkflow.rst`

- Status: `OK`
- Defines practical pull-request review flow in GitHub for `btrfs-progs`, including reviewer and submitter responsibilities.
- - Target branch preference: `devel` (with caveat about `master`).

### `sources/base-system/btrfs-progs/Documentation/dev/Leaf-structure.png`

- Status: `OK`
- - Path: `sources/base-system/btrfs-progs/Documentation/dev/Leaf-structure.png`
- - File type: PNG image, RGB, 739x402, non-interlaced

### `sources/base-system/btrfs-progs/Documentation/dev/On-disk-format.rst`

- Status: `OK`
- Large reference for Btrfs on-disk structures: keys, superblock/header/node layouts, object IDs, tree roles, and many item-type structures.
- - Includes explicit warning: document is outdated/incomplete and partially migrated from old wiki.

### `sources/base-system/btrfs-progs/Documentation/dev/ReleaseChecklist.rst`

- Status: `OK`
- Compact release operations checklist for `btrfs-progs`, covering final code prep, prechecks, packaging, tagging, publication, and announcement.
- - Test gates: local functional tests (default/ASAN/UBSAN), `tests/build-tests.sh`, fstests, GitHub Actions branches.

### `sources/base-system/btrfs-progs/Documentation/dev/design-raid-stripe-tree.txt`

- Status: `OK`
- Design proposal/spec for RAID Stripe Tree feature to support non-deterministic placement (notably zoned devices) and improve RAID write safety model.
- - Problem framing: deterministic vs non-deterministic stripe placement.

### `sources/base-system/btrfs-progs/Documentation/dev/dev-btrees.rst`

- Status: `OK`
- High-level taxonomy of Btrfs trees and what each tree stores (root, chunk, device allocation, extent, fs trees, csum, uuid, quota, free-space, block-group, raid-stripe).
- - Core trees and responsibilities are enumerated with key-shape hints (e.g., extent tree uses extent start as objectid).

### `sources/base-system/btrfs-progs/Documentation/dev/dev-btrfs-design.rst`

- Status: `OK`
- Foundational architecture narrative for Btrfs: COW btree model, key/item/header primitives, object layout, extent/reference model, snapshots/subvolumes, and transaction commit behavior.
- - Core structures shown: `btrfs_header`, `btrfs_disk_key`, `btrfs_item`.

### `sources/base-system/btrfs-progs/Documentation/dev/dev-internal-apis.rst`

- Status: `OK`
- Index of reusable internal userspace helper APIs in `btrfs-progs` meant to reduce ad-hoc duplicate implementations.
- - Option parsing helpers (`clean_args_no_options`, `check_argc_*`, `usage_*`, `parse_*`, getopt/getopt_long usage).

### `sources/base-system/btrfs-progs/Documentation/dev/dev-json.rst`

- Status: `OK`
- Defines JSON output conventions for `btrfs-progs`: supported formatter types, command coverage, and schema/rowspec design recommendations.
- - Type catalog includes `number`, `str`-escaped strings, `bool`, `qgroupid`, `size`, `size-or-none`, `uuid`, `date-time`, `duration`.

### `sources/base-system/btrfs-progs/Documentation/dev/dev-send-stream.rst`

- Status: `OK`
- Formal-ish protocol description of Btrfs send stream format used for full and incremental replication workflows.
- - Stream header: `btrfs-stream` magic + little-endian version.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
