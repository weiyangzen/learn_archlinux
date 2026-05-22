# Research: sources/base-system/btrfs-progs/Documentation/Auto-repair.rst

## Purpose
Explains read-time auto repair behavior with redundant profiles.

## Important Symbols and Config
- Profiles mentioned: DUP, RAID1-like, RAID5/6
- Recommends scrub operation for complete verification coverage

## Dependencies
- Depends on checksum validation and mirror copies
- Depends on scrub tooling for full-surface validation

## Integration Role
Clarifies limits of passive healing and need for active maintenance.

## Risks
- Unread damaged copies are not detected until accessed or scrubbed
- Users may overestimate auto-repair guarantees

## Study Notes
- Good pairing with scrub scheduling guidance.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Auto-repair.rst
- File type: Unicode text, UTF-8 text
- File size: 768 bytes
- Line count: 16
