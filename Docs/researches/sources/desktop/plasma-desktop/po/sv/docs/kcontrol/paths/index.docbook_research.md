# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/paths/index.docbook

Source group: `group-012316-24f0ffe8962a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/paths/index.docbook`

- **Purpose:** Swedish DocBook help page for Plasma’s “Paths/Locations” KCM module, explaining what each user directory path setting does (Desktop, Documents, Downloads, Videos, Pictures, Music) and behavior when applying changes.
- **Important symbols/configuration:**
  - DocBook doctype: KDE `kdedbx45.dtd` variant.
  - Entities: `addindex` set to `IGNORE`, `Swedish` set to `INCLUDE` (language-selection switch).
  - Article metadata: date `2021-09-05`, release `Plasma 5.22`, translator credit included.
  - UI labels are Swedish (`Sökväg för skrivbord`, `Sökväg för dokument`, etc.).
  - Includes explicit note that auto-mounted-at-login devices cannot be used persistently for these paths.
- **Dependencies:**
  - KDE DocBook toolchain/entities (`&plasma;`, `&kde;`, `&language;`).
  - Screenshot asset: `paths.png`.
  - Relies on Plasma/KCM behavior matching the described “Apply” dialog (move contents vs keep in place).
- **Integration role:**
  - Part of `po/sv/docs` localized documentation set for Plasma Desktop.
  - Serves as user-facing guidance tied to the System Settings “Paths/Locations” module, helping Swedish users understand XDG-like directory defaults and path migration choice.
- **Risks / maintenance concerns:**
  - Version drift risk: text is pinned to Plasma 5.22; UI or behavior may differ in later Plasma versions.
  - Terminology drift: Swedish labels must track actual KCM strings; mismatches can confuse users.
  - Path example (`~/Desktop`) may not match all locale/user setups.
  - If `paths.png` changes or is missing, documentation quality degrades.
- **Study notes:**
  - This file is documentation-only (no runtime logic), but it captures product behavior contracts worth checking against current KCM implementation.
  - The most behavior-specific statement is the auto-mounted-device limitation and reset-on-restart note; verify this first when auditing doc accuracy.

