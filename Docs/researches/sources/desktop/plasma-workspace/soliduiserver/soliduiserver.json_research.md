# Research: sources/desktop/plasma-workspace/soliduiserver/soliduiserver.json

Source group: `group-013151-98d96ab1c17e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/soliduiserver/CMakeLists.txt`

- **Purpose**: Builds and registers `soliduiserver` as a KDE `kded` plugin module, and declares its logging category.
- **Important symbols/config**:
  - `add_definitions(-DTRANSLATION_DOMAIN="soliduiserver")` binds i18n lookup domain.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")` installs as a KDED-loadable plugin.
  - `ecm_qt_declare_logging_category(... IDENTIFIER SOLIDUISERVER_DEBUG ...)` generates logging header/category wiring.
- **Dependencies**: Links against `KF6::Solid`, `DBusAddons`, `Wallet`, `KIOCore`, `WindowSystem`, `I18n`, `WidgetsAddons`.
- **Integration role**: This is the build-time glue that makes the runtime D-Bus/UI service visible to KDE’s KDED infrastructure.
- **Risks**: Tight coupling to multiple KF6 modules; missing/changed KF component names or logging export macros would break build or diagnostics.
- **Study notes**: If behavior tracing is needed, follow `SOLIDUISERVER_DEBUG` category usage in source and runtime logging config.

---

### `sources/desktop/plasma-workspace/soliduiserver/Messages.sh`

- **Purpose**: Extraction script for localization templates.
- **Important symbols/config**:
  - `$EXTRACTRC *.ui >> rc.cpp` extracts translatable strings from `.ui`.
  - `$XGETTEXT *.cpp -o $podir/soliduiserver.pot` produces POT catalog from C++.
- **Dependencies**: KDE l10n tooling environment (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role**: Feeds translation pipeline for strings used by the plugin.
- **Risks**: Assumes presence of `.ui`/`.cpp` in working dir; shell glob/tool env issues can produce incomplete catalogs.
- **Study notes**: No custom filtering logic here; localization coverage depends on KDE tooling defaults and source annotations.

---

### `sources/desktop/plasma-workspace/soliduiserver/soliduiserver.cpp`

- **Purpose**: Implements `SolidUiServer` KDED module that shows passphrase dialogs for Solid storage events and returns responses over D-Bus.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(SolidUiServer, "soliduiserver.json")` plugin entry point.
  - `showPassphraseDialog(...)` main D-Bus-exposed flow.
  - `m_idToPassphraseDialog` deduplicates dialogs per `returnService:udi`.
  - Wallet folder key: `"SolidLuks"`; UUID used as password key.
  - `reparentDialog(...)` sets parent window + modal state, with X11-specific state toggling under `HAVE_X11`.
- **Dependencies**:
  - Qt: D-Bus, widgets, object properties/signals.
  - KDE: `KPasswordDialog`, `KWallet`, `KWindowSystem`, `KUserTimestamp`, optional `KX11Extras`.
  - Solid: device metadata and storage-volume UUID.
- **Integration role**:
  - Acts as broker between hardware/storage events and UI credential prompt.
  - Sends entered passphrase back to requesting service via `passphraseReply` D-Bus call.
  - Optionally persists secrets in KWallet for future prefill.
- **Risks**:
  - Sensitive data handling: passphrase is moved through D-Bus and optionally persisted; error paths avoid storing on failed reply, but security posture depends on external D-Bus/service trust.
  - Ownership/lifecycle: raw `KWallet::Wallet*` manual deletion; dialog map entries removed on completion path only.
  - Platform variance: modal behavior differs on non-X11 (X11 state code gated).
  - Deprecated/legacy build pattern possibility: both `#include "soliduiserver.moc"` and `"moc_soliduiserver.cpp"` appear; may rely on specific build setup.
- **Study notes**:
  - Investigate who invokes `org.kde.SolidUiServer::showPassphraseDialog` and expected `returnService/returnObject`.
  - Confirm wallet-open behavior with `wId` vs `0` between read/write phases and UX implications.

---

### `sources/desktop/plasma-workspace/soliduiserver/soliduiserver.h`

- **Purpose**: Declares `SolidUiServer` interface as a `KDEDModule` with D-Bus exposure.
- **Important symbols/config**:
  - `Q_CLASSINFO("D-Bus Interface", "org.kde.SolidUiServer")` sets exported interface name.
  - `Q_SCRIPTABLE` on `showPassphraseDialog(...)` marks method for D-Bus scripting/introspection.
  - `QMap<QString, KPasswordDialog*> m_idToPassphraseDialog` tracks active dialogs.
- **Dependencies**: `kdedmodule.h`, Qt object system/macros, `WId` from `qwindowdefs.h`.
- **Integration role**: Contract surface for external callers and signal-slot handlers implemented in `.cpp`.
- **Risks**: Raw pointer map requires disciplined cleanup; header alone does not show destruction strategy for still-open dialogs.
- **Study notes**: Signature includes `appId` but implementation currently `Q_UNUSED(appId)` in reparenting path; potential future integration point.

---

### `sources/desktop/plasma-workspace/soliduiserver/soliduiserver.json`

- **Purpose**: Plugin metadata for discovery, naming, description, localization, and KDED loading behavior.
- **Important symbols/config**:
  - `KPlugin.Name`/`Description` plus many locale variants.
  - `"X-KDE-Kded-autoload": false` and `"X-KDE-Kded-load-on-demand": true` indicate lazy activation model.
- **Dependencies**: KDE plugin metadata schema and KDED loader interpretation.
- **Integration role**: Controls how/when module is advertised and instantiated in desktop session.
- **Risks**:
  - Metadata drift (name/description translations) affects UX but not core logic.
  - Load-on-demand means callers must trigger activation correctly; otherwise functionality appears absent.
- **Study notes**: Runtime behavior likely depends on D-Bus activation path rather than session-start autoload.

