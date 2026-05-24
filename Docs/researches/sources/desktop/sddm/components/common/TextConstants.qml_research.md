# Research: sources/desktop/sddm/components/common/TextConstants.qml

Source group: `group-017514-da54fce3c47a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/components/common/TextConstants.qml`

- **Purpose:** Centralized, translatable UI string catalog for SDDM QML components/themes (`QtObject` with `readonly property string` values).
- **Important symbols/configuration:**
- `capslockWarning`, `login*`, `password*`, `prompt*`, power actions (`reboot/shutdown/suspend/hibernate`), `welcomeText` (`%1` placeholder), and PAM password-change messages (`pamMaxtriesError`, `pamMaxtriesInfo`).
- Uses `qsTr(...)` for i18n extraction.
- **Dependencies:**
- `import QtQuick 2.0`.
- Consumed via `import SddmComponents 2.0` and `TextConstants { id: textConstants }`.
- Translation pipeline depends on these exact source strings/contexts (`TextConstants` appears broadly in `data/translations/*.ts`).
- **Integration role:**
- Used by component layer (`components/2.0/PasswordBox.qml`, tooltip uses `capslockWarning`).
- Used by multiple themes (`data/themes/maldives`, `elarun`, `maya`) and greeter theme entrypoint (`src/greeter/theme/Main.qml`).
- **Risks:**
- Renaming/removing properties is a runtime break for existing QML bindings.
- Changing source text invalidates existing translations until TS updates.
- Placeholder correctness in `welcomeText` must be preserved where formatted.
- Minor wording quality risk (`pamMaxtriesInfo` phrasing) but functional.
- **Study notes:**
- Treat this file as a stable contract API for themes/components.
- If adding new UI messages, add here + refresh translation catalogs.

---

### `sources/desktop/sddm/components/common/qmldir`

- **Purpose:** QML module manifest declaring `module SddmComponents` and mapping type names/version `2.0` to concrete QML files.
- **Important symbols/configuration:**
- Exposes reusable types: `Background`, `Button`, `Clock`, `ComboBox`, `ImageButton`, `LayoutBox`, `Menu`, `PasswordBox`, `PictureBox`, `TextBox`, `TextConstants`.
- **Dependencies:**
- Consumed by any QML using `import SddmComponents 2.0`.
- Installed by CMake (`components/CMakeLists.txt` installs `common/` into `${QML_INSTALL_DIR}/SddmComponents`).
- **Integration role:**
- Core type registry for both stock greeter theme and bundled themes; without this, imports fail.
- **Risks:**
- Entry/type/version mismatch causes QML load-time failures.
- Filename/type drift (e.g., renaming a file without updating `qmldir`) breaks module resolution.
- Version pinning at `2.0` means compatibility changes should be deliberate.
- **Study notes:**
- Any new shared component must be added here to be importable.
- Keep this aligned with install layout and actual filenames.

---

### `sources/desktop/sddm/components/common/warning.png`

- **Purpose:** Raster warning icon asset used in password UI (caps-lock indicator).
- **Important symbols/configuration:**
- PNG asset (binary); metadata in file indicates original creation/modify timestamp `2013-07-07T00:53:43+07:00`.
- **Dependencies:**
- Loaded by `components/2.0/PasswordBox.qml` via `source: "warning.png"` (relative to component/module path).
- Installed with `common/` assets by CMake install rule.
- **Integration role:**
- Visual affordance shown when `keyboard.capsLock` is active; paired with tooltip text from `TextConstants.capslockWarning`.
- **Risks:**
- Missing/renamed file yields broken image at runtime.
- DPI/scaling quality depends on source resolution and `sourceSize` usage.
- Licensing/compliance must remain documented; maldives README notes it as public-domain source.
- **Study notes:**
- If replacing icon, preserve filename or update all references.
- Verify appearance under different scale factors and themes to avoid blurry/oversized warning glyph.

