# Research: sources/desktop/systemsettings/examples/external-application.txt

Source group: `group-017551-af55af85961c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/examples/external-application.txt`

### Purpose
Example `.desktop` service entry showing how to register an **external application** inside KDE System Settings (via `SystemSettingsExternalApp`), not a native KCM module.

### Important symbols / configuration
- `Type=Service`: Declares a service plugin-style desktop file.
- `X-KDE-ServiceTypes=SystemSettingsExternalApp`: Key selector that makes System Settings treat this as an external app entry.
- `Exec=kappfinder`: Command launched when user opens this item.
- `X-KDE-System-Settings-Parent-Category=advanced-user-settings`: Placement category in System Settings tree.
- UI metadata:
  - `Name=Menu Updating Tool`
  - `Comment=Allows restoring of missing menu entries`
  - `Icon=kappfinder`
  - `X-KDE-Keywords=Menu Updater`

### Dependencies
- Runtime binary: `kappfinder` must exist in `PATH`.
- KDE plugin/service discovery handling `SystemSettingsExternalApp`.
- Icon theme entry for `kappfinder` (fallback behavior if missing depends on environment).

### Integration role
Acts as a launcher node in System Settings, delegating functionality to an external executable rather than embedding configuration UI as a KCModule.

### Risks
- Hard dependency on `kappfinder`; missing binary leads to broken entry.
- Legacy KDE metadata pattern (`Type=Service`, `X-KDE-*`) may be version-sensitive across Plasma/KF generations.
- Category ID must match existing System Settings taxonomy or entry may be misplaced/hidden.

### Study notes
- Compare with native KCM example to understand external-app vs in-process module integration.
- Verify how modern System Settings resolves `SystemSettingsExternalApp` and whether migration keys are needed in newer frameworks.

---

## `sources/desktop/systemsettings/examples/native-kcm.txt`

### Purpose
Example `.desktop` service entry for a **native KCModule** integrated into KDE configuration, specifically the “Device Actions” module.

### Important symbols / configuration
- `X-KDE-ServiceTypes=KCModule`: Marks entry as a KDE Control Module.
- `X-KDE-Library=kcm_solid_actions`: Backend module/plugin library identifier to load.
- `Exec=kcmshell4 solid-actions`: Direct launch path for the module via KCM shell.
- `X-KDE-ParentApp=kcontrol`: Parent app association (legacy control center linkage).
- `X-KDE-System-Settings-Parent-Category=advanced-user-settings`: Category placement.
- UI metadata:
  - `Name=Device Actions`
  - `Comment=...managing the actions...when connecting new devices...`
  - `Icon=system-run`
  - `X-KDE-Keywords=Solid Devices Actions`

### Dependencies
- KCM plugin/library: `kcm_solid_actions`.
- Launcher tool: `kcmshell4`.
- Solid subsystem context implied by naming/description (`solid-actions`).

### Integration role
Represents an in-framework configuration module entry, intended to be loaded as a KCModule by KDE settings infrastructure and surfaced under advanced user settings.

### Risks
- `kcmshell4`/`kcontrol` naming strongly suggests KDE4-era compatibility concerns.
- If `X-KDE-Library` doesn’t match installed plugin metadata, module load fails.
- Long `Comment` and limited keywords may affect discoverability/localization quality if not translated externally.

### Study notes
- Contrast with external app entry: native module uses `KCModule` + `X-KDE-Library` rather than only `Exec`.
- Check current framework equivalents (`kcmshell5/6`, modern parent app keys) when assessing portability.

