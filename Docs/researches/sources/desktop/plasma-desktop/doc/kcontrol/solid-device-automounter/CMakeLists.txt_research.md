# Research: sources/desktop/plasma-desktop/doc/kcontrol/solid-device-automounter/CMakeLists.txt

Source group: `group-011806-61e3132171b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-device-automounter/CMakeLists.txt`

**Purpose**
- Registers and installs the handbook documentation for the Solid Device Automounter KCM.

**Important symbols / configuration**
- `kdoctools_create_handbook(index.docbook ...)`
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
- `SUBDIR kcontrol/solid-device-automounter`

**Dependencies**
- KDE ECM/KDocTools CMake macros (specifically `kdoctools_create_handbook`).
- `index.docbook` must exist and be valid DocBook.

**Integration role**
- Build-system glue that converts/packages DocBook docs and installs them into KDE’s bundled docs tree under the expected KControl path.

**Risks**
- Hardcoded `en` destination implies this target is for English docs; translation handling is elsewhere.
- Wrong subdir or missing macro setup would break discoverability in Help Center/System Settings help.

**Study notes**
- This file is minimal and declarative; behavior is mostly defined by KDocTools macro internals, not local logic.

---

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-device-automounter/index.docbook`

**Purpose**
- User-facing handbook page for the “Device Auto-Mount” settings module in Plasma System Settings.

**Important symbols / configuration**
- Doc metadata: `<article id="solid-device-automounter">`, `<date>2021-04-08</date>`, `<releaseinfo>&plasma; 5.20</releaseinfo>`.
- DTD/entity setup: KDE DocBook variant (`kdedbx45.dtd`), language/entity placeholders (`&language;`, `&plasma;`, `&USB;`, `&eg;`).
- Key UI options documented:
  - Enable global automount
  - Only mount previously manually mounted devices
  - Mount all at login
  - Mount on attach
  - Per-device overrides (`On Login`, `On Attach`)
  - `Forget Device`

**Dependencies**
- KDE DocBook toolchain and shared entities.
- Runtime conceptual dependency on Plasma automounter behavior and remembered-device state model.

**Integration role**
- Defines canonical help text explaining precedence rules:
  - Global disable overrides all per-device settings.
  - Per-device entries can override some global “all devices” toggles.
- Serves as UX contract for users/admins and for translators/localizers.

**Risks**
- Documentation can drift from actual KCM behavior if option semantics change.
- Ambiguity risk around what counts as “manually mounted before” if backend logic evolves.
- Release info (`5.20`) may signal stale docs in newer Plasma versions.

**Study notes**
- The strongest behavioral detail is precedence/order of settings, useful for testing expected automount outcomes.
- “Remembered device” concept appears stateful and likely tied to prior successful content access, not mere connection/power.

