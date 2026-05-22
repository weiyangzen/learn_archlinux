# Research: sources/base-system/btrfs-progs/Documentation/ch-fs-limits.rst
- Purpose: Enumerates implementation and practical limits of Btrfs (sizes, counts, structural ceilings).
- Important symbols/config: Limits for filesystem/subvolume/object IDs, filename/path characteristics, device/chunk constraints, and feature-conditioned ceilings.
- Dependencies: Kernel version, architecture assumptions, and chosen on-disk parameters.
- Integration role: Capacity-planning guardrail for long-lived deployments and tooling assumptions.
- Risks: Ignoring limits can surface late-stage scaling failures in namespace-heavy or snapshot-heavy environments.
- Study notes: Incorporate limits into design docs and alert thresholds early in platform lifecycle.

