# Research: sources/virtualization-containers/qemu/qga/installer/qemu-ga.wxs

Source group: `group-036570-6e331c9dab21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/qga/installer/qemu-ga.wxs`

### Purpose
WiX installer definition for the Windows QEMU Guest Agent MSI. It packages `qemu-ga.exe` as a Windows service, includes required runtime DLLs, optional VSS provider artifacts, and registry/event-log integration.

### Important symbols and configuration
- Architecture gating:
  - `$(var.Arch)` selects 32/64-bit behavior.
  - `ArchLib` maps to `libgcc_s_dw2-1.dll` (32-bit) or `libgcc_s_seh-1.dll` (64-bit).
  - `GaProgramFilesFolder` switches between `ProgramFilesFolder` and `ProgramFiles64Folder`.
  - 32-bit package explicitly blocked on 64-bit Windows via `<Condition>NOT VersionNT64</Condition>`.
- Product/package metadata:
  - `UpgradeCode` fixed GUID enables major-upgrade detection.
  - `Version`, `Manufacturer`, distro branding come from build vars (`QEMU_GA_*`).
  - `MajorUpgrade` prevents downgrades.
- Service install:
  - Service name `QEMU-GA`, auto-start, `LocalSystem`, args `-d --retry-path`.
  - `ServiceControl` starts on install and stops/removes on uninstall.
- Optional VSS path (`<?ifdef var.InstallVss?>`):
  - Installs `qga-vss.dll`/`.tlb` and `libstdc++-6.dll`.
  - Registers/unregisters COM via deferred/rollback/uninstall custom actions using `rundll32.exe`.
  - Explicit `InstallExecuteSequence` numbers enforce rollback/register ordering.
- Runtime selection:
  - PCRE library is conditional on `$(var.LIBPCRE)` (`libpcre-1.dll` vs `libpcre2-8-0.dll`).
- Registry:
  - Product/version tracking under `HKLM\Software\...\Tools\QemuGA`.
  - EventLog source registration for `qemu-ga`.
  - VSS provider key sets `VssOption=1`.

### Dependencies
- Build artifacts: `$(var.BUILD_DIR)/qga/...`, `$(var.BIN_DIR)/...`.
- WiX toolchain and MSI execution model (service/custom-action sequencing).
- Windows components: SCM (service install), registry, Event Log, `rundll32`.
- MinGW/GLib runtime DLL set (`iconv`, `libglib`, `libintl`, `libwinpthread`, etc.).

### Integration role
This is the packaging boundary between built QGA binaries and deployable Windows MSI behavior. It codifies install/uninstall side effects (service lifecycle, COM registration, registry footprints) and ties feature composition to build-time flags (`Arch`, `InstallVss`, `LIBPCRE`).

### Risks and sharp edges
- Source mismatch likely: `gspawn-helper` components reference helper names but both `Source` paths point to `...-helper-console.exe`; may be intentional reuse or a packaging mistake.
- Hardcoded execute sequence numbers are fragile across MSI/WiX evolution.
- VSS unregister/install conditions are subtle; wrong condition changes can leave COM registration stale.
- Registry paths include manufacturer/distro vars; inconsistent var values could fragment upgrade detection/reporting footprints.
- 32/64 split is compile-time strict; wrong `Arch` var errors build.

### Study notes
- Trace where `InstallVss`, `LIBPCRE`, `Arch`, and `QEMU_GA_*` are set in the build system to understand produced MSI variants.
- Cross-check corresponding runtime expectations in QGA Windows docs/code (service name, VSS behavior, retry-path usage).
- Validate uninstall/rollback behavior in logs for VSS-enabled installs due to explicit sequence customization.

