# Research: sources/desktop/plasma-desktop/doc/kcontrol/kcmsmserver/CMakeLists.txt

Source group: `group-011799-59096d530e1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/kcmsmserver/CMakeLists.txt`

**Purpose**
- Defines handbook installation/build rule for the `kcmsmserver` documentation.

**Important symbols/configuration**
- `kdoctools_create_handbook(index.docbook ...)`: KDE docs macro that processes DocBook into installed help.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into English doc bundle path.
- `SUBDIR kcontrol/kcmsmserver`: places docs under this KControl module subtree.
- Commented `#KDE_LANG = en` indicates language intent, but actual behavior is set by install destination.

**Dependencies**
- KDE CMake tooling (`kdoctools`) and KDE install dir variables (`KDE_INSTALL_DOCBUNDLEDIR`).
- Presence of `index.docbook` in the same directory.

**Integration role**
- Connects module docs into KDE help/documentation packaging so System Settings help can resolve this page.

**Risks**
- Hardcoded `/en` may limit or complicate localization packaging if multilingual docs are expected.
- If `kdoctools`/doc tooling is missing in build environment, docs target may fail or be skipped depending on project setup.

**Study notes**
- Verify whether other modules use a language-agnostic destination pattern; this file may be intentionally English-only source with translation handled elsewhere.


### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/kcmsmserver/index.docbook`

**Purpose**
- User-facing handbook page for Plasma “Session Management” settings in System Settings (`kcmsmserver`).

**Important symbols/configuration**
- DocBook article metadata:
  - `<article id="kcmsmserver" ...>`
  - `<date>2023-01-30</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`
- Structural sections:
  - `Desktop Session`
  - `General` (logout/shutdown/restart confirmation)
  - `On login, launch apps that were open` (restore policy options)
  - `Firmware` (enter UEFI setup on next restart)
- Session restore options documented:
  - `On last logout`
  - `When session was manually saved`
  - `Start with an empty session`
- Exclusion list format for restore suppression: colon/comma separated app names.
- Uses KDE entities and DTD (`kdedbx45.dtd`, `&systemsettings;`, `&plasma;`, `&language;`).

**Dependencies**
- KDE DocBook DTD/entities and kdoctools processing pipeline.
- UI text coupling to actual KCM controls/labels and Plasma features (including “Save Session” entry points and firmware reboot hook).

**Integration role**
- Canonical help content backing the Session Management KCM in Plasma desktop docs/help center.
- Acts as specification-like user guidance for expected behavior of session restore/logout settings.

**Risks**
- Potential drift with current Plasma UI/behavior (metadata still targets Plasma 5.27).
- Label mismatch risk if UI strings changed (e.g., launcher/search wording, firmware option text).
- Firmware option availability can be platform/polkit/systemd-dependent; docs describe behavior without explicit prerequisites.

**Study notes**
- Cross-check this page against current KCM implementation and string catalog to catch stale labels/options.
- Validate whether manual session-save flow and exclusion list parsing (`:`/`,`) still match runtime behavior.

