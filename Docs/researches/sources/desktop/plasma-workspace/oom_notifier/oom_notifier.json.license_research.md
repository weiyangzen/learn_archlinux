# Research: sources/desktop/plasma-workspace/oom_notifier/oom_notifier.json.license

Source group: `group-012696-b3ce7819183b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/oom_notifier/CMakeLists.txt`
- **Purpose:** Build/install the `oom_notifier` KDED plugin and its notification metadata; include autotests.
- **Important symbols/config:** `TRANSLATION_DOMAIN="oom_notifier"`, `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")`, install of `oom_notifier.notifyrc` to `${KDE_INSTALL_KNOTIFYRCDIR}`.
- **Dependencies:** Links `KF6::DBusAddons`, `KF6::I18n`, `KF6::Notifications`, `KF6::CoreAddons`, `KF6::Service`, `KF6::KIOGui`.
- **Integration role:** Registers module as a KDE daemon plugin discoverable by KDED and KNotify.
- **Risks:** Missing/incorrect KF6 link targets would break runtime features (DBus listening, notifications, service lookup, restart action).
- **Study notes:** `add_subdirectory(autotests)` indicates behavior is expected to be unit/integration tested separately.

### `sources/desktop/plasma-workspace/oom_notifier/Messages.sh`
- **Purpose:** Extract translatable strings for this subcomponent into `oom_notifier.pot`.
- **Important symbols/config:** Requires `podir` env var (`podir=${podir:?}`), uses `$XGETTEXT` over `*.cpp`/`*.h`.
- **Dependencies:** KDE l10n toolchain (`XGETTEXT`, translation infra).
- **Integration role:** Keeps plugin UI text localizable; works with `TRANSLATION_DOMAIN`.
- **Risks:** Script intentionally relies on word-splitting; paths with spaces are explicitly unsupported.
- **Study notes:** Very small but critical for i18n release quality.

### `sources/desktop/plasma-workspace/oom_notifier/decode.h`
- **Purpose:** Decode systemd unit-name encodings and derive candidate desktop service names.
- **Important symbols/config:** `narrow(int)`, `unescapeBackslashEncoding(QStringView)`, `decodeUnitName(QStringView)`, `unitNameToServiceName(QStringView)`.
- **Dependencies:** Qt types (`QString`, `QStringView`, `QByteArray`, `Q_ASSERT_X`), C++ `std::optional`.
- **Integration role:** Translates DBus/systemd unit identifiers into app/service names usable by `KService` lookup.
- **Risks:** Heuristic parsing of unit names may fail for edge-case naming (hyphens, launcher prefixes, truncated forms), reducing restart/action quality.
- **Study notes:** Logic handles multiple encodings (`_xx` hex and `\xNN` sequences) and both `@uuid.scope` / `-uuid.scope` suffix variants.

### `sources/desktop/plasma-workspace/oom_notifier/module.cpp`
- **Purpose:** Core runtime module that listens for systemd OOM kill results and surfaces persistent notifications with optional restart action.
- **Important symbols/config:** `OrgFreedesktopDBusPropertiesInterface` proxy; `OOMNotifierModule`; `PropertiesChanged` filter on interfaces `org.freedesktop.systemd1.Scope/Service`; checks `Result == "oom-kill"` and `MainPID != 0`; event id `catastrophe`; component `oom_notifier`; plugin entry `K_PLUGIN_CLASS_WITH_JSON(...)`.
- **Dependencies:** Qt DBus, `KDEDModule`, `KNotification`, `KService`, `KIO::ApplicationLauncherJob`, `QStandardPaths`, local `decode.h`.
- **Integration role:** Bridge between session bus systemd property changes and KDE user-visible notifications/relaunch UX.
- **Risks:** DBus object-path/name parsing assumptions; unit→desktop resolution can fail and falls back to generic message; restart may not reproduce original launch context.
- **Study notes:** Uses systemd events instead of oomd-specific interface to catch kills by “other actors”; includes autostart fallback lookup under `GenericConfigLocation/autostart`.

### `sources/desktop/plasma-workspace/oom_notifier/oom_notifier.json`
- **Purpose:** KPlugin metadata for module identity, localized name/description, and autoload behavior.
- **Important symbols/config:** `"X-KDE-Kded-autoload": true`, large set of `Name[...]` and `Description[...]` translations.
- **Dependencies:** KDE plugin metadata loader/KDED.
- **Integration role:** Enables automatic startup and discoverability in KDE plugin ecosystem.
- **Risks:** Translation staleness/inconsistency affects UX clarity but not core functionality.
- **Study notes:** Functional behavior hinges mainly on autoload flag; remainder is localization payload.

### `sources/desktop/plasma-workspace/oom_notifier/oom_notifier.json.license`
- **Purpose:** SPDX licensing metadata sidecar for `oom_notifier.json`.
- **Important symbols/config:** `SPDX-License-Identifier: BSD-2-Clause`, copyright.
- **Dependencies:** SPDX/compliance tooling.
- **Integration role:** Ensures metadata file has explicit licensing for distribution/compliance.
- **Risks:** Low runtime risk; compliance/documentation risk if missing.
- **Study notes:** Pure legal metadata, no execution impact.

### `sources/desktop/plasma-workspace/oom_notifier/oom_notifier.notifyrc`
- **Purpose:** Defines KNotify application/event metadata used by emitted notifications.
- **Important symbols/config:** `[Global]` app identity (`IconName`, localized `Name`, `Comment`); `[Event/catastrophe]` with `Urgency=Critical`, `Action=Popup|Sound`, `Sound=dialog-error-serious`, localized event strings.
- **Dependencies:** KNotify configuration format and KDE notification subsystem.
- **Integration role:** Binds `module.cpp` event id `catastrophe` to severity, sound, and localized presentation.
- **Risks:** Event-id mismatch with code would silently degrade notification behavior; translation quality impacts comprehensibility.
- **Study notes:** Critical urgency plus persistent notifications in code creates intentionally high-visibility OOM alerts.

