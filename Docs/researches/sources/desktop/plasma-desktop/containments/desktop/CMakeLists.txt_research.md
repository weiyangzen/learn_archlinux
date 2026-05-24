# Research: sources/desktop/plasma-desktop/containments/desktop/CMakeLists.txt

Source group: `group-011769-049986bfcbe7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/plasma-desktop/containments/desktop/CMakeLists.txt

**Purpose**
Defines build/install setup for the desktop containment plasmoid module in Plasma Desktop.

**Important symbols / configuration**
- `add_definitions(-DTRANSLATION_DOMAIN=\"plasma_applet_org.kde.desktopcontainment\")`
  - Injects translation domain macro at compile time for i18n lookup.
- `add_subdirectory(plugins)`
  - Includes plugin sub-builds under this containment.
- `plasma_install_package(package org.kde.desktopcontainment plasmoids containment)`
  - Installs the `package` directory as containment package ID `org.kde.desktopcontainment` into Plasma’s `plasmoids/containment` target location.

**Dependencies**
- KDE/ECM/CMake tooling that provides `plasma_install_package`.
- A `plugins/` directory with its own CMake logic.
- A `package/` directory containing the containment metadata/UI payload.

**Integration role**
This is the entry point connecting source layout (`plugins`, `package`) to Plasma’s runtime package system and translation domain wiring.

**Risks / gotchas**
- Translation domain must match message extraction and runtime usage; mismatch causes untranslated strings.
- Missing or malformed `package` structure would install incorrectly or fail discovery at runtime.
- `add_definitions` is global-ish in scope; could affect subtargets unexpectedly if not isolated elsewhere.

**Study notes**
- Verify where `TRANSLATION_DOMAIN` is consumed (`i18n*` calls in C++/QML).
- Cross-check package metadata (`metadata.json`/equivalent) against `org.kde.desktopcontainment`.
- Inspect `plugins/CMakeLists.txt` for runtime extension points.

---

## sources/desktop/plasma-desktop/containments/desktop/Messages.sh

**Purpose**
Generates the POT template for localization extraction of this containment’s C++/header/QML sources.

**Important symbols / configuration**
- Uses `$XGETTEXT` over files from:
  - `find . -name \*.cpp -o -name \*.h -o -name \*.qml`
- Outputs:
  - `$podir/plasma_applet_org.kde.desktopcontainment.pot`

**Dependencies**
- KDE translation tooling environment variables (`XGETTEXT`, `podir`).
- Source files in current subtree using extractable i18n markers.

**Integration role**
Part of KDE l10n pipeline; produces translatable string catalog aligned with the containment translation domain.

**Risks / gotchas**
- `find` expression lacks explicit parentheses; precedence can be error-prone in some shells/find variants (usually works, but fragile style).
- If domain/name diverges from build-time translation domain, catalogs may fragment.
- QML extraction quality depends on correct i18n function usage and xgettext support/options.

**Study notes**
- Confirm POT filename/domain alignment with CMake translation domain macro.
- Check whether project-wide scripts wrap/override this `Messages.sh` for additional extractor flags.
- Validate extracted strings include both plugin and package QML where expected.

