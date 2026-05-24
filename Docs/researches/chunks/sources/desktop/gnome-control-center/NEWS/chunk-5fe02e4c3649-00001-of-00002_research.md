## `sources/desktop/gnome-control-center/NEWS` (Chunk `5fe02e4c3649-00001-of-00002`)

### Purpose
- Human-maintained release history for GNOME Control Center, spanning modern `50.x` back to early `2.x`.
- Tracks user-visible changes, panel-specific fixes, dependency bumps, build-system changes, and translation updates.

### Important Symbols / Configuration Signals
- Version blocks: `Version <major>.<minor|alpha|beta|rc>` indicate release cadence and stabilization phases.
- Repeated per-panel sections (`Accessibility`, `Network`, `Power`, `Users`, `Wacom`, etc.) map change ownership by feature area.
- Build/config flags and migration markers are explicitly recorded, e.g.:
  - `-Dx11` build option and eventual X11 backend removal.
  - UI migration to Blueprint (`blueprint-compiler` minimums).
  - “single-panel-mode” distro launch behavior.
- Dependency floor changes are embedded in release notes (examples in this chunk): `libadwaita`, `upower`, `NetworkManager`, `gnome-settings-daemon`, `mutter`, `malcontent`, `libgnome-volume-control`.

### Dependencies Observed
- Desktop stack: `GTK/libadwaita`, `mutter`, `gnome-shell`, `gnome-settings-daemon`.
- System/service interfaces: `UPower`, `systemd`, `hostnamed`, `accountsservice`, `fprintd`, `goa`, `NetworkManager`, `polkit`.
- Feature-specific libs/services: `libwacom`, `libgxdp`, `malcontent`, remote-desktop/keyring integrations.
- Frequent translation sync implies strong coupling to GNOME i18n workflow.

### Integration Role
- Not runtime logic; this file is release/process metadata.
- Useful for:
  - Packagers and distro maintainers validating dependency requirements per release.
  - QA/regression triage by panel and version.
  - Archaeology of architectural shifts (GTK3→GTK4, libadwaita adoption, dialog/subpage redesigns, panel reorganizations).

### Risks / Caveats
- Free-form prose: not stable for machine parsing.
- Very large and dense; easy to miss critical dependency changes hidden among translation lines.
- Historical inconsistencies/typos and duplicated headings exist (e.g., repeated `46.beta.1` heading in this chunk), so automation should treat as advisory, not authoritative.
- Mixed naming over time (`User Accounts` vs `Users`, `Privacy` vs `Privacy & Security`) complicates naive trend extraction.

### Study Notes
- For research, index by:
  1. Version → dependency bump lines.
  2. Panel name → behavior/regression history.
  3. Major migrations (Blueprint, libadwaita, X11 deprecation/removal).
- If building timeline docs, separate “translation-only” releases from “behavioral/ABI-impacting” releases.
- Correlate high-impact notes (e.g., dependency minimums, API switches) with Meson/build files in source for verification.
