# Research: sources/desktop/plasma-desktop/kcms/ksmserver/org.freedesktop.login1.Manager.xml

Source group: `group-011885-e79c1a81bb2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/CMakeLists.txt`
- **Purpose:** Build definition for the `kcm_smserver` KCM (System Settings module), including generated settings/data and D-Bus bindings.
- **Important symbols/config:**
  - `add_definitions(-DTRANSLATION_DOMAIN="kcm_smserver")` sets i18n domain.
  - `kcmutils_add_qml_kcm(kcm_smserver)` registers this as a QML KCM target.
  - `kcmutils_generate_module_data(...)` generates `SMServerData` from settings metadata.
  - `kconfig_add_kcfg_files(... smserversettings.kcfgc ...)` generates `SMServerSettings`.
  - `qt_add_dbus_interface(... org.freedesktop.login1.Manager.xml login1_manager)` generates login1 interface wrapper.
- **Dependencies:** Qt Core/DBus, KF6 KCM and config/i18n libs, `PW::KWorkspace` (for session management).
- **Integration role:** Central build glue connecting C++ module code with generated config and D-Bus client code.
- **Risks:** Build breaks if generated artifacts (`smserverdata.h`, `login1_manager.*`, kcfg output) drift from source schemas.
- **Study notes:** This file defines the generation pipeline; useful when tracing where `SMServerSettings` and `OrgFreedesktopLogin1ManagerInterface` come from.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/Messages.sh`
- **Purpose:** Extract translatable strings for this KCM.
- **Important symbols/config:**
  - `$EXTRACTRC` over `*.kcfg` to `rc.cpp`.
  - `$XGETTEXT` over `*.cpp` and `*.qml` into `kcm_smserver.pot`.
- **Dependencies:** KDE translation tooling environment (`EXTRACTRC`, `XGETTEXT`, `$podir`).
- **Integration role:** i18n catalog generation in translation workflow.
- **Risks:** `find` command substitution is shell-fragile for unusual filenames; typical KDE tree naming usually avoids this issue.
- **Study notes:** Confirms text sources include both C++ backend and QML UI.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/kcm_smserver.json`
- **Purpose:** KPlugin metadata for discovery, presentation, categorization, and search in System Settings.
- **Important symbols/config:**
  - `KPlugin.Name` / `Description` with extensive translations.
  - `Icon: system-log-out`, `FormFactors: ["desktop"]`.
  - `X-KDE-System-Settings-Parent-Category: "session"`, `X-KDE-Weight: 60`.
  - `X-DocPath` and large multilingual `X-KDE-Keywords` for search indexing.
- **Dependencies:** KDE plugin metadata loader and System Settings shell behavior.
- **Integration role:** Enables this module to appear correctly in UI navigation/search and ties to bug reporting/docs.
- **Risks:** High-maintenance localization payload; keyword/translation inconsistencies can affect search relevance.
- **Study notes:** Keywords show scope beyond login/logout, including firmware reboot/session restore behavior.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/kcmsmserver.cpp`
- **Purpose:** Runtime logic for session settings KCM, including login1 firmware-setup toggle and save/reboot actions.
- **Important symbols/config:**
  - `K_PLUGIN_FACTORY_WITH_JSON(...)` registers `SMServerConfig` and `SMServerData`.
  - Constructor creates `OrgFreedesktopLogin1ManagerInterface` on system bus and `SMServerSettings`.
  - `CanRebootToFirmwareSetup()` gates firmware support; `/sys/firmware/efi` check sets UEFI flag.
  - `setRestartInSetupScreen()` sends manual D-Bus method call with `setInteractiveAuthorizationAllowed(true)` for Polkit prompt support.
  - `reboot()` uses `SessionManagement::requestReboot()`.
  - `save()` emits `ksmserverSettingsChanged()` after base save.
- **Dependencies:** Generated login1 D-Bus interface, generated settings class, `SessionManagement` from KWorkspace, Qt DBus async APIs.
- **Integration role:** Bridges UI state/properties to persisted config and privileged system-level reboot-to-firmware control.
- **Risks:**
  - `isUefiChanged` signal exists in header but is not emitted here (possible unused/legacy API surface).
  - `m_restartInSetupScreenInitial` is set but not used in shown code.
  - Tail `if (!restartInSetupScreen) return;` block has no follow-up logic, suggesting leftover/unfinished intent.
- **Study notes:** Error handling intentionally suppresses user-canceled auth (`AccessDenied`) to avoid noisy UX.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/kcmsmserver.h`
- **Purpose:** Public interface for the KCM class exposed to QML/System Settings.
- **Important symbols/config:**
  - Class `SMServerConfig : KQuickManagedConfigModule`.
  - Q_PROPERTY surface:
    - `isUefi` (constant),
    - `restartInSetupScreen` (read/write + notify),
    - `error` (notify),
    - `canFirmwareSetup` (constant),
    - `settings` (`SMServerSettings*`).
  - `Q_INVOKABLE void reboot()`, overridden `defaults()` and `save()`.
- **Dependencies:** KCM framework type, forward declarations for settings and login1 interface.
- **Integration role:** Contract between QML frontend and backend logic/settings.
- **Risks:** API cleanliness issues if declared signals/properties are not actively updated (e.g., `isUefiChanged` not used in snippet).
- **Study notes:** The design cleanly separates generated persistent settings (`settings`) from live system action properties (firmware reboot).

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/org.freedesktop.login1.Manager.xml`
- **Purpose:** D-Bus introspection subset used to generate Qt client bindings for login1 manager.
- **Important symbols/config:**
  - Property: `RebootToFirmwareSetup` (`b`, read, emits const change semantics).
  - Methods: `SetRebootToFirmwareSetup(bool)`, `CanRebootToFirmwareSetup() -> string`.
- **Dependencies:** systemd-logind D-Bus interface compatibility.
- **Integration role:** Source schema for `qt_add_dbus_interface` generated wrapper used by `kcmsmserver.cpp`.
- **Risks:** If upstream login1 API changes, generated wrapper and runtime behavior can break.
- **Study notes:** The module only consumes firmware-related subset, not full login1 manager API.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/smserversettings.kcfg`
- **Purpose:** Declarative schema for persisted KSMServer settings in `ksmserverrc`.
- **Important symbols/config:**
  - Config file: `<kcfgfile name="ksmserverrc"/>`, group `General`.
  - Entries:
    - `confirmLogout` (Bool, default `true`),
    - `shutdownType` (Int, default `0`),
    - `loginMode` (Enum: `restorePreviousLogout`, `restoreSavedSession`, `emptySession`; default `restorePreviousLogout`),
    - `excludeApps` (String, default empty).
- **Dependencies:** KConfigXT code generation/runtime.
- **Integration role:** Defines persistent user preferences exposed via generated `SMServerSettings`.
- **Risks:** Integer `shutdownType` is semantically opaque without mapped constants in consumer code.
- **Study notes:** `loginMode` enum names are important for compatibility with existing config values.

### FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/smserversettings.kcfgc`
- **Purpose:** KConfigXT codegen instructions for `smserversettings.kcfg`.
- **Important symbols/config:**
  - `ClassName=SMServerSettings`
  - `Mutators=true`, `GenerateProperties=true`, `Notifiers=true`
  - `DefaultValueGetters=true`, `ParentInConstructor=true`
- **Dependencies:** `kconfig_add_kcfg_files` generation step in CMake.
- **Integration role:** Controls API shape of generated settings class consumed by the KCM/QML layer.
- **Risks:** Changing flags alters generated ABI/API and may break QML/property expectations.
- **Study notes:** This setup is aligned with QML-friendly usage (properties + notifiers).

