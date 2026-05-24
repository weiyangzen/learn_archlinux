# Research: sources/desktop/plasma-desktop/applets/showActivityManager/CMakeLists.txt

Source group: `group-011757-ccb65725dbb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/applets/showActivityManager/CMakeLists.txt`
- **Purpose:** Declares the Plasma applet build/package target `org.kde.plasma.showActivityManager`.
- **Important symbols/config:** `plasma_add_applet(...)`, `QML_SOURCES` (`qml/main.qml`, `qml/ConfigAppearance.qml`, `qml/config.qml`), `RESOURCES` (`main.xml`), `GENERATE_APPLET_CLASS`.
- **Dependencies:** KDE Plasma CMake tooling (macro `plasma_add_applet`), listed QML files, and `main.xml` as packaged resource.
- **Integration role:** This is the module entry point for build-time wiring; it binds UI/config sources into a loadable Plasma applet artifact.
- **Risks:** File list drift (new QML/config files not added), plugin ID mismatch with runtime metadata/lookup expectations, silent runtime feature loss if resource paths change.
- **Study notes:** Track how `GENERATE_APPLET_CLASS` exposes config/resource access, and confirm the target ID aligns with package metadata and any consumers.

## `sources/desktop/plasma-desktop/applets/showActivityManager/Messages.sh`
- **Purpose:** Extracts translatable strings from local `.qml`/`.cpp` into a POT template.
- **Important symbols/config:** `$XGETTEXT`, `$podir`, output file `plasma_applet_org.kde.plasma.showActivityManager.pot`.
- **Dependencies:** KDE i18n extraction environment variables/tools plus `find`.
- **Integration role:** Hooks this applet into KDE localization workflows.
- **Risks:** Backtick command substitution and unquoted expansion are fragile with unusual filenames; `find` expression is minimal and may be easy to misread/extend incorrectly.
- **Study notes:** If adding non-QML/non-CPP translatable sources, this script likely needs updates.

## `sources/desktop/plasma-desktop/applets/showActivityManager/main.xml`
- **Purpose:** Defines persistent applet settings via KConfigXT schema.
- **Important symbols/config:** Group `General`; bool entries `showActivityName` and `showActivityIcon`; both default `true`.
- **Dependencies:** KDE KConfigXT schema loader/generator and applet-side consumers of these keys.
- **Integration role:** Central contract for runtime/config UI behavior toggles; included as an applet resource from CMake.
- **Risks:** Renaming/removing keys can break existing user settings compatibility; default changes directly alter first-run behavior.
- **Study notes:** Verify key usage paths in `qml/config.qml` and `qml/ConfigAppearance.qml` so schema, defaults, and UI labels stay aligned.

## `sources/desktop/plasma-desktop/applets/showActivityManager/metadata.json`
- **Purpose:** Declares plugin identity, presentation metadata, compatibility, and provided capability.
- **Important symbols/config:** `KPlugin` block (name/description/category/icon/license/authors/bug URL), `X-Plasma-API-Minimum-Version: "6.0"`, `X-Plasma-Provides: ["org.kde.plasma.activities"]`, `EnabledByDefault: true`.
- **Dependencies:** Plasma plugin loader/metadata parser, translation infrastructure for localized `Name`/`Description` fields.
- **Integration role:** Enables discovery/listing/loading in Plasma, advertises capability to other components, and ties support/reporting metadata to KDE infrastructure.
- **Risks:** Metadata drift (capability string, API minimum version, bug component) can cause discoverability or compatibility issues; manual edits to large localized blocks are error-prone.
- **Study notes:** Keep `X-Plasma-Provides` stable unless all downstream consumers are updated, and validate API minimum when using newer Plasma/QML APIs.

