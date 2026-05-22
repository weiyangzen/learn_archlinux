# Research: sources/base-system/btrfs-progs/Documentation/btrfs-qgroup.rst
- Purpose: Detailed command guide for quota groups (`qgroup`) including creation, hierarchy, limits, and usage reporting.
- Important symbols/config: `create`, `destroy`, `assign`, `remove`, `show`, `limit`; referenced/exclusive accounting and parent-child qgroup relationships.
- Dependencies: Requires quotas enabled and consistent qgroup metadata; interacts closely with snapshot/subvolume operations.
- Integration role: Multi-tenant capacity governance mechanism for Btrfs subvolume trees in shared systems.
- Risks: Hierarchical accounting complexity and rescans can surprise operators; stale assumptions about referenced vs exclusive usage cause policy errors.
- Study notes: Model expected growth on snapshot-heavy workloads before enforcing hard limits.

