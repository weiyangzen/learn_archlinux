# Research: sources/base-system/btrfs-progs/Documentation/ch-file-attributes.rst
- Purpose: Describes file-level attributes and flags relevant to Btrfs behavior control.
- Important symbols/config: Attributes affecting CoW/compression semantics, attribute tooling (`chattr`/`lsattr`) interplay, and precedence constraints.
- Dependencies: Kernel attribute support and compatibility with mount-level defaults.
- Integration role: Fine-grained override mechanism for workload-specific behavior (databases, VM images, logs, archives).
- Risks: Misapplied NoCoW-like settings can disable checksumming/compression assumptions and reduce integrity observability.
- Study notes: Document attribute policy per directory class to avoid silent drift from intended defaults.

