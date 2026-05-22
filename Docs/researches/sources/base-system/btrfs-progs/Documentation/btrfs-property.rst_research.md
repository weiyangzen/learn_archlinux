# Research: sources/base-system/btrfs-progs/Documentation/btrfs-property.rst
- Purpose: Reference for querying and changing Btrfs object properties across supported object types.
- Important symbols/config: `get`, `set`, and `list` flows; common properties include subvolume read-only state and per-file compression property semantics.
- Dependencies: Requires object-path resolution and property support in current kernel/progs versions.
- Integration role: Fine-grained policy control used by backup/send workflows, immutability conventions, and compression governance.
- Risks: Setting properties on active datasets (especially read-only flips) can break automation expectations if not coordinated.
- Study notes: Prefer property-based controls over ad hoc conventions when building deterministic snapshot/send pipelines.

