# Research: sources/desktop/glib/gio/tests/desktop-files/usr/applications/kde4/konqbrowser.desktop

Source group: `group-009806-ef74e196d75b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/kde4/dolphin.desktop`

- **Purpose**
  - KDE file manager `.desktop` fixture used by GLib/GIO desktop-entry parsing tests.
- **Important symbols/configuration**
  - `Type=Application`, `Terminal=false`
  - `Exec=true %i -caption %c %u` (includes field codes `%i`, `%c`, `%u`)
  - `MimeType=inode/directory;` and `InitialPreference=10`
  - Localized `Name[...]` and `GenericName[...]`
  - KDE extension key: `X-DocPath=...`
  - `Categories=Qt;KDE;System;FileTools;FileManager;`
- **Dependencies**
  - Desktop Entry spec semantics (field code expansion, locale fallback, semicolon lists)
  - KDE-specific metadata handling (`X-*` keys)
- **Integration role**
  - Exercises how GIO discovers handlers for directories and ranks candidates via `InitialPreference`.
  - Validates localized string extraction and category/mimetype tokenization.
- **Risks**
  - `Exec=true ...` is intentionally synthetic; not representative of real command behavior.
  - KDE4-era keys/categories may differ from modern desktop files.
- **Study notes**
  - Good case for testing `%` token expansion and localized key precedence (`Name` vs `Name[locale]`).

---

### FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/kde4/kate.desktop`

- **Purpose**
  - KDE text editor fixture for MIME association and startup metadata parsing.
- **Important symbols/configuration**
  - `MimeType=text/plain;`
  - `Exec=true -b %U` (multi-URL token `%U`)
  - `InitialPreference=9`
  - D-Bus/KDE keys: `X-DBUS-StartupType=Multi`, `X-DBUS-ServiceName=org.kde.kate`, `X-KDE-StartupNotify`, `X-KDE-HasTempFileOption`
  - `Categories=Qt;KDE;Utility;TextEditor;`
- **Dependencies**
  - GIO parser support for standard keys plus tolerance/preservation of vendor extensions.
  - MIME app ranking behavior (`InitialPreference`) for `text/plain`.
- **Integration role**
  - Serves as one of potentially competing handlers for plain text and tests multi-instance startup metadata presence.
- **Risks**
  - Test fixture may not validate actual D-Bus activation behavior, only key parsing.
  - Synthetic `Exec=true` can hide quoting/argument edge cases.
- **Study notes**
  - Useful for checking that unknown/vendor keys do not break parsing and that `%U` is accepted for multi-file launch.

---

### FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/kde4/konqbrowser.desktop`

- **Purpose**
  - KDE browser fixture focused on URL-scheme handler registration.
- **Important symbols/configuration**
  - `MimeType=x-scheme-handler/http;`
  - `Exec=true openProfile webbrowsing`
  - `Type=Application`, `Icon=konqueror`, `X-DocPath=...`
  - Localized `Name[...]` and `GenericName[...]`
  - `Categories=Qt;KDE;Network;WebBrowser;`
- **Dependencies**
  - Scheme-handler resolution logic in desktop app lookup.
  - Locale-aware display-name handling.
- **Integration role**
  - Represents a browser candidate for `http` handling in MIME/scheme association tests.
- **Risks**
  - Only declares HTTP scheme; HTTPS/other schemes absent, so coverage is intentionally narrow.
  - No `Terminal`/`InitialPreference` here, so ranking behavior may rely on external defaults.
- **Study notes**
  - Good fixture for testing non-file MIME token (`x-scheme-handler/*`) and category classification.

---

### FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/kde4/okular.desktop`

- **Purpose**
  - KDE document viewer fixture for app discovery against a specific document MIME.
- **Important symbols/configuration**
  - `MimeType=application/vnd.kde.okular-archive;`
  - `Exec=true %U %i -caption %c`
  - `InitialPreference=7`, `Terminal=false`
  - `Categories=Qt;KDE;Graphics;VectorGraphics;Viewer;`
  - Localized `Name[...]` and `GenericName[...]`
- **Dependencies**
  - Desktop-entry parser for field codes and MIME list parsing.
  - MIME-app selection logic with preference weighting.
- **Integration role**
  - Provides a non-default, app-specific MIME association case (KDE vendor MIME type).
- **Risks**
  - Very specific MIME reduces generality; may not cover common PDF/doc flows.
  - Synthetic command still limits runtime realism.
- **Study notes**
  - Useful to test handling of vendor MIME namespaces and lower preference ordering versus other handlers.

