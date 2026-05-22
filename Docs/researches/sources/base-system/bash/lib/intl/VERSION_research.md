# Research: sources/base-system/bash/lib/intl/VERSION
- Purpose: Declares upstream gettext snapshot identity (`gettext-0.21.1`) for this vendored subtree.
- Important symbols/config: Plain text version string; no compile-time macros.
- Dependencies: None.
- Integration role: Human/package provenance marker when system gettext is unavailable.
- Risks: Can drift from actual file contents if subtree is partially updated.
- Study notes: Use this with `ChangeLog` and header copyrights to estimate upstream baseline.
