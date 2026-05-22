# Research: sources/base-system/btrfs-progs/Documentation/ch-quota-intro.rst

## Purpose
Conceptual introduction to Btrfs quota groups (qgroups) and simple quotas (squota), with accounting semantics and use-case patterns.

## Important symbols/config
- Core metrics: `referenced` vs `exclusive` space.
- Hierarchical naming: `level/id` (`0/<subvolid>` auto-created for subvolumes).
- Tracking qgroups for snapshot inheritance correctness.
- Squota model: local accounting to first allocator, lower overhead, different semantics under sharing/deletion.

## Dependencies
- Uses subvolume/snapshot model and `btrfs qgroup` tooling.
- Relates to quota enablement and rescan workflows described elsewhere (`btrfs-quota`, sysfs qgroup status).

## Integration role
- Explains why quota behavior can differ from partition-style expectations.
- Provides rationale for selecting qgroups vs squota based on performance and correctness tradeoffs.

## Risks
- Misunderstanding `exclusive` can lead to wrong free-space expectations when deleting snapshots.
- Qgroup global accounting can add latency under heavy snapshot churn.
- Squota can report non-intuitive ownership after snapshot/COW lifecycles.

## Study notes
- For high-snapshot environments, evaluate squota early.
- Document policy per tenant/workload: whether snapshots count toward user limits.
- Build operational checks for qgroup inconsistency and rescan triggers.
