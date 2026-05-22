# Research: sources/base-system/btrfs-progs/Documentation/btrfs-device.rst

## Purpose
Manual page for Btrfs device lifecycle and device-health commands.

## Important Symbols and Config
- Subcommands add/remove/delete/replace alias/ready/scan/stats/usage
- Force and enqueue controls
- Profile-constraint checks on removal
- Detailed device stats error classes and exit code semantics
- Usage display unit-format options

## Dependencies
- Depends on kernel ioctls, blkid scanning, mount state, relocation mechanisms.

## Integration Role
Core admin interface for multi-device topology and diagnostics.

## Risks
- Device removal can be long and can fail under profile constraints
- Force options skip some safety waits but not all logical constraints

## Study Notes
- Automation should handle stats check exit-code bit behavior carefully.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/btrfs-device.rst
- File type: ASCII text
- File size: 11664 bytes
- Line count: 284
