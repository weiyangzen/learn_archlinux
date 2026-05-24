# Research: sources/virtualization-containers/podman/contrib/win-installer/wix/podman-ui-welcome-dlg.wxs

Source group: `group-034613-322761be0195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/contrib/win-installer/wix/podman-main.wxs`

**Purpose**  
Defines the main WiX v4 MSI package for Podman CLI on Windows: install scope, prerequisites, features/components, custom actions, UI wiring, PATH updates, and machine-provider config-file behavior.

**Important symbols/configuration**  
- `Package` with `Scope="perUserOrMachine"` and `UpgradeCode="a6a9dd9c-0732-44ba-9279-ffe22ea50671"`.
- Preprocessor guard requires `VERSION`; optional `UseGVProxy` env switch controls inclusion of `gvproxy.exe`.
- Launch conditions:
  - Windows build must be `>= 19041`.
  - Blocks install if legacy HKLM `SOFTWARE\Red Hat\Podman` key exists.
  - Architecture guard via `util:QueryNativeMachine` and `WIX_NATIVE_MACHINE = 34404` for x64.
- Runtime properties:
  - `MACHINE_PROVIDER` default `wsl`.
  - `CONFDIR` set differently for per-user vs per-machine (unless upgrade path condition blocks it).
  - `CREATE_MACHINE_PROVIDER_CONFIG_FILE` and `HIDE_PROVIDER_CHOICE` are computed from install state, existing files, and `SKIP_CONFIG_FILE_CREATION`.
- Features:
  - `Complete` installs binaries/docs/env entries.
  - `MachineProviderConfig` installs `99-podman-machine-provider.conf` (INI line `provider="[MACHINE_PROVIDER]"`) when condition passes.
- UI integration:
  - `UIRef Id="PodmanUI"`.
  - Exit dialog optional checkbox opens `welcome-podman.html` via `WixShellExec`.

**Dependencies**  
- WiX core + util extension namespace (`util`), PanelSW namespace declared.
- Artifacts from `..\artifacts\` (`podman.exe`, `win-sshproxy.exe`, optional `gvproxy.exe`).
- Docs/resources (`..\docs\podman-for-windows.html`, `resources/*.png`, `resources/podman-logo.ico`).
- MSI properties from standard actions (`Installed`, `ALLUSERS`, `MSIINSTALLPERUSER`, `UpdateStarted`, etc.).

**Integration role**  
Central authoring file tying filesystem layout, registry, environment mutation, feature composition, custom actions, and custom UI behavior into one installer package.

**Risks**  
- `CONFDIR` assignment is gated by `NOT IS_UPGRADE`; if upgrade semantics differ from assumptions, config placement logic may skip unexpectedly.
- Conditional config-file creation/preservation is subtle; property timing (`After="AppSearch"`) and search paths are critical.
- Legacy-installer block is hard fail; migration UX depends on clear messaging and user action.
- PATH mutation (`Part="last"`) may interact with user/system PATH length/ordering edge cases.

**Study notes**  
- Verify how `ProgramFiles6432Folder` resolves under dual-scope MSI (comment references single-package authoring behavior).
- Trace install/upgrade/uninstall state transitions for `CREATE_MACHINE_PROVIDER_CONFIG_FILE` and `HIDE_PROVIDER_CHOICE`.
- Confirm where `IS_UPGRADE` is set in the broader installer pipeline.

---

## `sources/virtualization-containers/podman/contrib/win-installer/wix/podman-ui-main.wxs`

**Purpose**  
Defines the primary UI flow fragment `PodmanUI` (welcome/maintenance/patch dialog sequencing, shared dialog refs, and ARP UI policy).

**Important symbols/configuration**  
- `UI Id="PodmanUI"` with Tahoma text styles and `WixUI_Mode="Minimal"`.
- Dialog refs include standard WiX dialogs plus custom `WelcomeInstallDlg`.
- Publish map customizes navigation:
  - Maintenance path: `MaintenanceWelcomeDlg -> MaintenanceTypeDlg -> VerifyReadyDlg`.
  - Patch/back navigation overrides.
  - Exit finish ends dialog with high order (`Order="999"`).
- `InstallUISequence` shows `WelcomeInstallDlg` before `ProgressDlg` only for first install (`NOT Installed`) and not after reboot.
- `ARPNOMODIFY=1` disables Modify in ARP.

**Dependencies**  
- Depends on custom dialog defined in `podman-ui-welcome-dlg.wxs`.
- Depends on `WixUI_Common` (`UIRef`) and WiX built-in dialog IDs.

**Integration role**  
Provides the UI state machine used by `podman-main.wxs` (`<UIRef Id="PodmanUI" />`) and controls which path users see in install vs maintenance vs patch contexts.

**Risks**  
- Dialog routing is condition-heavy; wrong condition precedence can strand Back/Next navigation.
- Minimal UI mode plus custom welcome may hide options users expect during maintenance.

**Study notes**  
- Validate navigation matrix for first install, upgrade/patch, repair, and uninstall.
- Check localization/source of referenced dialog strings and bitmap identifiers.

---

## `sources/virtualization-containers/podman/contrib/win-installer/wix/podman-ui-welcome-dlg.wxs`

**Purpose**  
Implements the custom `WelcomeInstallDlg` UI, including machine-provider selection controls and install/cancel actions.

**Important symbols/configuration**  
- Dialog layout uses a bitmap background and localized title/description strings.
- Two description controls toggle via `WIX_UPGRADE_DETECTED`.
- Provider chooser:
  - Text + `RadioButtonGroup` bound to `MACHINE_PROVIDER`.
  - Options: `wsl` and `hyperv`.
  - Hidden when `HIDE_PROVIDER_CHOICE` is set.
- Install button publishes costing/disk-space flow and ends dialog to continue execution.
- Cancel button opens `CancelDlg`.

**Dependencies**  
- Consumes properties defined in main MSI authoring (`MACHINE_PROVIDER`, `HIDE_PROVIDER_CHOICE`).
- Uses WiX localization tokens (`!(loc.*)`) and standard disk-costing properties/events.

**Integration role**  
Front-end surface for selecting virtualization provider during eligible first-time installs; behavior is driven by runtime property logic from `podman-main.wxs`.

**Risks**  
- If `HIDE_PROVIDER_CHOICE` is miscomputed, users may lose provider choice or see stale choice when they should not.
- Provider labels include “WSLv2”; wording/localization consistency should be checked.
- Relies on accurate costing/disk-space events from standard MSI pipeline.

**Study notes**  
- Confirm final persisted provider value path into generated INI component.
- Test both visible and hidden provider-choice paths for clean and existing-install scenarios.

---

## `sources/virtualization-containers/podman/contrib/win-installer/wix/podman.wixproj`

**Purpose**  
Build project for WiX Toolset SDK, wiring compilation inputs, harvested docs, extension packages, and build-level settings.

**Important symbols/configuration**  
- `Sdk="WixToolset.Sdk/5.0.2"`.
- `EnableDefaultCompileItems=false` forces explicit compile list.
- `SuppressIces=ICE24` suppresses that MSI validation rule.
- Harvest config:
  - `HarvestDirectory Include="..\docs"`.
  - Output `ComponentGroupName=ManFiles`, targeted to `DirectoryRefId=INSTALLDIR`.
  - `SuppressRootDirectory=true`.
- Explicit compile items: `podman-main.wxs`, `podman-ui-main.wxs`, `podman-ui-welcome-dlg.wxs`.
- Package references include PanelSW extension, Heat, UI and Util wix extensions.

**Dependencies**  
- NuGet packages: `PanelSwWixExtension4`, `WixToolset.Heat`, `WixToolset.UI.wixext`, `WixToolset.Util.wixext`.
- Filesystem inputs from `..\docs` and all referenced `.wxs` files.

**Integration role**  
Build orchestrator that materializes the MSI authoring into an installer artifact and injects harvested documentation components (`ManFiles`) consumed by main feature wiring.

**Risks**  
- ICE24 suppression can hide real validation issues if not periodically reviewed.
- Harvested docs can change component identities/content unexpectedly between builds if doc set changes.
- Version pinning to WiX `5.0.2` and PanelSW version ties behavior to these toolchain releases.

**Study notes**  
- Track why ICE24 is suppressed and whether the underlying issue is still relevant.
- Confirm harvested `ManFiles` component IDs are stable enough for upgrade scenarios.

