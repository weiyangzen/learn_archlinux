# Research: sources/base-system/btrfs-progs/Documentation/btrfs-image.rst
- Purpose: Describes `btrfs-image` for creating/restoring metadata-focused filesystem images, mainly for debugging, support, and offline analysis.
- Important symbols/config: Metadump behavior, sanitization options, compression controls, and restore mode semantics for reproducing metadata state.
- Dependencies: Requires source device/file and enough destination space; restore/analysis workflows rely on compatible btrfs-progs versions.
- Integration role: Data-minimizing artifact generator for bug reports and recovery labs; links production incidents to reproducible developer diagnostics.
- Risks: Sanitization may still require validation before sharing; restore misuse can overwrite target data if destination handling is sloppy.
- Study notes: Distinguish clearly between metadata image workflows and full data backups; this tool is diagnostic, not a substitute for backup strategy.

