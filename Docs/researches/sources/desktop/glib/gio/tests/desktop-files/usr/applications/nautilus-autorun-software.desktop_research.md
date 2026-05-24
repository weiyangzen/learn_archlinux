# Research: sources/desktop/glib/gio/tests/desktop-files/usr/applications/nautilus-autorun-software.desktop

Source group: `group-009805-c24afd3a318f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/baobab.desktop`
- **Purpose:** Desktop entry fixture for GNOME Disk Usage Analyzer.
- **Important symbols/config:** Localized `Name`/`Comment`/`Keywords`, `MimeType=inode/directory`, `NotShowIn=KDE`, GNOME Bugzilla metadata, `Exec=true` placeholder.
- **Dependencies/integration:** Depends on icon name `baobab`, MIME association with directories, category-based menu indexing.
- **Risks/study notes:** `Exec=true` is test-friendly but non-real; useful for parser/metadata tests rather than runtime launch behavior.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/cheese.desktop`
- **Purpose:** Desktop entry fixture for webcam app (Cheese).
- **Important symbols/config:** `X-GNOME-FullName`, localized fields, `Implements=org.freedesktop.ImageProvider`, `Categories=AudioVideo;Video;Recorder`, `Exec=true`.
- **Dependencies/integration:** Shell search/menu integration; provider interface declaration for GNOME ecosystem.
- **Risks/study notes:** Placeholder exec; good case for testing `Implements` key handling and localized metadata parsing.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/dconf-editor.desktop`
- **Purpose:** Entry for dconf editor utility.
- **Important symbols/config:** Settings-focused `Keywords`, `Categories=GNOME;GTK;System`, GNOME bug metadata, `Exec=true`.
- **Dependencies/integration:** Meant for system utility menus and desktop indexing.
- **Risks/study notes:** Represents high-impact app semantics (“edit entire config DB”) but this fixture only validates metadata parsing/display.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/eog.desktop`
- **Purpose:** Image Viewer desktop entry fixture.
- **Important symbols/config:** `Exec=false --nonsearchable %U`, extensive image `MimeType`, `Implements=org.gnome.Shell.SearchProvider2`, doc path and bug metadata.
- **Dependencies/integration:** MIME handler candidate for many image types; shell search provider integration.
- **Risks/study notes:** `Exec=false ...` intentionally atypical and likely test-oriented; validates argument tokenization and MIME breadth handling.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/evince-previewer.desktop`
- **Purpose:** Hidden print-preview helper entry.
- **Important symbols/config:** `NoDisplay=true`, `Exec=true %U`, document/image MIME coverage, viewer/office categories.
- **Dependencies/integration:** Secondary handler for `application/pdf` and related formats; appears in `mimeinfo.cache` alongside `evince.desktop`.
- **Risks/study notes:** Hidden helper semantics are important for resolver behavior; placeholder exec avoids real app invocation.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/evince.desktop`
- **Purpose:** Main GNOME document viewer entry.
- **Important symbols/config:** Document-focused keywords, `Exec=true %U`, broad doc `MimeType` set (PDF/XPS/comics/TIFF), bug metadata.
- **Dependencies/integration:** Primary document handler and peer with `evince-previewer.desktop` in MIME cache.
- **Risks/study notes:** Multi-handler MIME relationships are key to default app resolution tests.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/file-roller.desktop`
- **Purpose:** Archive manager entry with very broad archive MIME support.
- **Important symbols/config:** Huge `MimeType` list for compressed/archive formats, `NotShowIn=KDE`, notifications flag, `Exec=true %U`.
- **Dependencies/integration:** Central archive handler in `mimeinfo.cache`; competes on formats like `cbz/cbr` with document viewers.
- **Risks/study notes:** Excellent stress input for MIME parser size/format and multi-association precedence behavior.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/frobnicator.desktop`
- **Purpose:** Intentionally synthetic/invalid-ish app entry.
- **Important symbols/config:** `Exec=/does-not-exist`, minimal required fields, nonstandard-looking category token `Utilities`.
- **Dependencies/integration:** Useful negative case for executable existence and category parsing tolerance.
- **Risks/study notes:** Should not be launchable; good fixture for failure-path coverage.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gcr-prompter.desktop`
- **Purpose:** Access prompt helper for secrets unlocking.
- **Important symbols/config:** `OnlyShowIn=GNOME-Classic`, `NotShowIn=GNOME`, `Exec=true`, security-themed metadata.
- **Dependencies/integration:** Session/environment visibility filtering test case.
- **Risks/study notes:** Contrasting `OnlyShowIn`/`NotShowIn` makes it useful for desktop-environment gating logic tests.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gcr-viewer.desktop`
- **Purpose:** Hidden certificate/key material viewer association entry.
- **Important symbols/config:** `NoDisplay=true`, large PKCS/X.509 `MimeType` set, bug metadata.
- **Dependencies/integration:** MIME target for security/cert formats in `mimeinfo.cache`.
- **Risks/study notes:** Sensitive file type associations; mostly resolver/parsing coverage here, not UX launch path.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gedit.desktop`
- **Purpose:** Text editor entry with desktop actions.
- **Important symbols/config:** `MimeType=text/plain`, `Actions=Window;Document;` plus `[Desktop Action ...]` groups, full GNOME metadata, `Exec=true`.
- **Dependencies/integration:** Default plain-text handler candidate; action submenu parsing case.
- **Risks/study notes:** Action-group parsing (`Desktop Action`) is a key spec feature to verify.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/glade.desktop`
- **Purpose:** GTK UI designer app entry.
- **Important symbols/config:** `MimeType=application/x-glade`, development categories, full-name metadata, `Exec=true`.
- **Dependencies/integration:** Specialized handler for Glade project files.
- **Risks/study notes:** Good example of tool-specific MIME registration.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gnome-contacts.desktop`
- **Purpose:** Contacts manager entry.
- **Important symbols/config:** `OnlyShowIn=GNOME;Unity;`, `Implements=org.gnome.Shell.SearchProvider2`, utility categories.
- **Dependencies/integration:** Search provider + DE gating behavior.
- **Risks/study notes:** No MIME declarations; integration is shell/service-facing rather than file-opening.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gnome-font-viewer.desktop`
- **Purpose:** Font preview utility entry.
- **Important symbols/config:** Font MIME handlers (`ttf/pcf/type1/otf`), `Exec=true %u`, bug metadata.
- **Dependencies/integration:** Opens font files from file manager; appears in MIME cache.
- **Risks/study notes:** `%u` single-URL arg behavior is useful for command-line placeholder parsing tests.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gnome-music.desktop`
- **Purpose:** Music player/organizer entry.
- **Important symbols/config:** `GenericName=Music Player`, search provider `Implements=org.gnome.Shell.SearchProvider2`, AV categories.
- **Dependencies/integration:** Shell search integration; no explicit MIME list in file (associations likely elsewhere).
- **Risks/study notes:** Minimal entry mainly exercises metadata + provider declaration.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gnome-terminal.desktop`
- **Purpose:** Terminal emulator entry.
- **Important symbols/config:** command-line keywords, terminal emulator categories, doc/bug metadata, `Exec=true`.
- **Dependencies/integration:** Menu/search classification for system tool.
- **Risks/study notes:** Placeholder exec avoids actual terminal launch; parser still sees realistic metadata surface.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/gucharmap.desktop`
- **Purpose:** Character map utility entry.
- **Important symbols/config:** Unicode/font keywords, utility category, icon mapping, `Exec=true`.
- **Dependencies/integration:** Menu/search placement as text-support utility.
- **Risks/study notes:** Straightforward baseline desktop entry fixture.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/invalid-desktop.desktop`
- **Purpose:** Explicit invalid-data fixture.
- **Important symbols/config:** `OnlyShowIn=../invalid/desktop;GNOME` contains malformed DE token; `NotShowIn=ROX;`.
- **Dependencies/integration:** Negative parser/validator coverage.
- **Risks/study notes:** Critical for testing sanitization and spec-compliance checks on environment list values.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/libreoffice-calc.desktop`
- **Purpose:** Spreadsheet app entry with extensive office MIME support.
- **Important symbols/config:** Large `MimeType` list for spreadsheet formats, `Actions=NewDocument`, `X-GIO-NoFuse=true`, `InitialPreference=5`, `Exec=true %U`.
- **Dependencies/integration:** Main spreadsheet handler in MIME cache; desktop action support.
- **Risks/study notes:** Good for testing heavy MIME declarations, action parsing, and LO-specific extension keys.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/mimeinfo.cache`
- **Purpose:** MIME-to-desktop resolution cache fixture.
- **Important symbols/config:** `[MIME Cache]` mappings, ordered semicolon-separated handler lists, many multi-handler cases (`pdf`, `tiff`, `inode/directory`, etc.).
- **Dependencies/integration:** Integrates all `.desktop` entries into resolver behavior; key artifact for default/open-with logic tests.
- **Risks/study notes:** Ordering matters; malformed or stale entries can change chosen app. Includes references to desktop files not shown in this subset (expected in broader fixture set).

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/nautilus-autorun-software.desktop`
- **Purpose:** Hidden autorun entry for Unix software media content.
- **Important symbols/config:** `NoDisplay=true`, `MimeType=x-content/unix-software`, `Exec=true %u`.
- **Dependencies/integration:** Used by content-type autorun flow, not regular launcher UI.
- **Risks/study notes:** Security-sensitive behavior domain; here represented as metadata-only fixture.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/nautilus-classic.desktop`
- **Purpose:** Classic-session autostart helper for desktop icons.
- **Important symbols/config:** `X-GNOME-Autostart-*`, `X-GNOME-AutoRestart=true`, `X-GNOME-Provides=filemanager`, `Exec=true --no-default-window --force-desktop`.
- **Dependencies/integration:** Session startup integration rather than end-user app launching.
- **Risks/study notes:** Valuable for autostart key parsing and GNOME-specific extension handling.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/nautilus-connect-server.desktop`
- **Purpose:** Hidden “Connect to Server” helper entry.
- **Important symbols/config:** `NoDisplay=true`, network-themed icon, `Exec=true`.
- **Dependencies/integration:** Likely invoked from file manager UI actions, not launcher listing.
- **Risks/study notes:** Minimal fixture; useful for hidden-helper behavior validation.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/nautilus.desktop`
- **Purpose:** Main Files app entry.
- **Important symbols/config:** `Exec=true --new-window %U`, `OnlyShowIn=GNOME;Unity;`, file-manager categories, MIME for directories and saved searches.
- **Dependencies/integration:** Core file manager candidate; appears with `baobab` and KDE entries for `inode/directory` in cache.
- **Risks/study notes:** Multi-handler directory mapping is important for open-default selection tests.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/org.gnome.Calculator.desktop`
- **Purpose:** Calculator app entry with very large localization corpus.
- **Important symbols/config:** Massive localized `Name`/`Comment`/`Keywords`, `Exec=true %U`, `X-Purism-FormFactor=Workstation;Mobile;`, standard utility categories.
- **Dependencies/integration:** Strong i18n and keyword-index fixture; mobile/workstation form-factor metadata.
- **Risks/study notes:** High-value for localization parsing robustness and semicolon-terminated keyword list handling.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/org.gnome.clocks.desktop`
- **Purpose:** Clocks app entry with rich metadata and flatpak-style launch command.
- **Important symbols/config:** Extensive localized fields, `DBusActivatable=true`, `X-Flatpak=org.gnome.clocks`, geolocation rationale (`X-Geoclue-Reason[*]`), `Exec=/bin/sh run --branch=stable --arch=x86_64 --command=gnome-clocks org.gnome.clocks`.
- **Dependencies/integration:** D-Bus activation, notifications, flatpak identity metadata, geoclue disclosure text.
- **Risks/study notes:** Command line is intentionally unusual; comment notes command-existence constraints for `GDesktopAppInfo` tests. Excellent parser edge-case fixture.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/totem.desktop`
- **Purpose:** Videos player entry with extremely broad multimedia MIME and URI-scheme support.
- **Important symbols/config:** Huge `MimeType` list (audio/video/content types + `x-scheme-handler/*`), bug metadata, `Exec=true %U`.
- **Dependencies/integration:** Dominant multimedia handler in MIME cache; covers streaming protocols and media files.
- **Risks/study notes:** Large association surface can mask conflicts; good stress case for resolver precedence and parser performance.

## FILE: `sources/desktop/glib/gio/tests/desktop-files/usr/applications/yelp.desktop`
- **Purpose:** GNOME Help browser entry.
- **Important symbols/config:** `OnlyShowIn=GNOME;Unity;`, scheme-handler MIME types (`ghelp/help/info/man`), `Exec=true %u`.
- **Dependencies/integration:** Route for help/man/info URI handling.
- **Risks/study notes:** URI-scheme handler mapping is core integration point; placeholder exec keeps tests deterministic.

