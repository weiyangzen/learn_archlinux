# Research: sources/desktop/plasma-workspace/kcms/componentchooser/components/componentchooserarchivemanager.cpp

Source group: `group-012551-b3584110a6b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `componentchooserarchivemanager.cpp`
- **Purpose:** Defines archive-manager chooser behavior; defaults to `org.kde.ark.desktop`.
- **Important symbols/config:** `archiveMimetypes` (large static `QStringList` of archive/compressed formats); constructor seeds base `ComponentChooser` with primary MIME `application/zip`, category `"Archiving"`, and UI text.
- **Dependencies:** `ComponentChooser` base and Qt `QStringList`/`QStringLiteral`.
- **Integration role:** Supplies MIME coverage via `mimeTypes()` so base save/load logic can bind one app across archive types.
- **Risks:** MIME list is hardcoded and maintenance-heavy; missing new formats leads to incomplete default-app behavior.
- **Study notes:** Compare this list with KDE shared-mime-info expectations to detect drift.

### `componentchooserarchivemanager.h`
- **Purpose:** Declares `ComponentChooserArchiveManager` subclass.
- **Important symbols/config:** Constructor + `mimeTypes() const override`.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Type registration point used by the KCM to instantiate this chooser.
- **Risks:** None beyond base-class contract changes.
- **Study notes:** Check where chooser instances are assembled/factory-constructed.

### `componentchooserbrowser.cpp`
- **Purpose:** Browser default-app chooser for HTTP/HTTPS.
- **Important symbols/config:** `browserMimetypes` (`x-scheme-handler/http`, `.../https`); default app `org.kde.falkon.desktop`; custom `save()`.
- **Dependencies:** `ComponentChooser`, `ApplicationModel` roles via `m_model`.
- **Integration role:** Overrides save to force both scheme handlers to same selected app using `saveMimeTypeAssociations`.
- **Risks:** `save()` pulls `m_index` directly; invalid index/model state could save empty/incorrect storage ID if upstream validation is weak.
- **Study notes:** Verify base class guardrails around `m_index` and model lifecycle.

### `componentchooserbrowser.h`
- **Purpose:** Declares browser chooser API.
- **Important symbols/config:** Overrides `mimeTypes()` and `save()`.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Enables specialized persistence behavior for browser schemes.
- **Risks:** Coupled to base model fields used in overridden `save()`.
- **Study notes:** Track if other choosers should match this explicit multi-scheme save pattern.

### `componentchoosercalendar.cpp`
- **Purpose:** Calendar default-app chooser (newer addition, 2026 copyright).
- **Important symbols/config:** Primary and only MIME `text/calendar`; category `"Calendar"`; no explicit default desktop file (empty string).
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Allows selecting app for `.ics`/calendar text MIME through generic base behavior.
- **Risks:** Empty default app may produce no preselection unless base has fallback logic.
- **Study notes:** Confirm UX when no app currently associated.

### `componentchoosercalendar.h`
- **Purpose:** Declares calendar chooser subclass.
- **Important symbols/config:** Constructor + `mimeTypes()` override only.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Simple type hook for calendar KCM entry.
- **Risks:** Minimal.
- **Study notes:** Ensure this class is wired into module UI list.

### `componentchooseremail.cpp`
- **Purpose:** Email client chooser with extra KMail-compatible settings persistence.
- **Important symbols/config:** MIME `x-scheme-handler/mailto`; default `org.kde.kmail2.desktop`; `save()` writes both MIME association and `KEMailSettings`.
- **Dependencies:** `KEMailSettings`, `KService`, base chooser/model utilities.
- **Integration role:** Bridges freedesktop MIME association and legacy/parallel KDE email client settings (`ClientProgram`, `ClientTerminal`).
- **Risks:** `new KEMailSettings()` is never deleted in this scope (possible leak unless internally self-managed); silent return when service lookup fails leaves state unchanged without user feedback.
- **Study notes:** Verify ownership semantics of `KEMailSettings`; check whether failure paths should surface errors.

### `componentchooseremail.h`
- **Purpose:** Declares email chooser with custom save behavior.
- **Important symbols/config:** `mimeTypes()` + `save()` override.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Required to persist email defaults beyond MIME mapping.
- **Risks:** Depends on stable `KEMailSettings` API.
- **Study notes:** Audit unit/integration coverage for KMail special-case branch.

### `componentchooserfilemanager.cpp`
- **Purpose:** File manager chooser for directories.
- **Important symbols/config:** MIME `inode/directory`; category `"FileManager"`; default `org.kde.dolphin.desktop`.
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Defines directory opener association in the Defaults KCM.
- **Risks:** Narrow MIME scope may not cover scheme-based file management use cases (`file://` handler differences).
- **Study notes:** Check if other related MIME/scheme handlers are managed elsewhere.

### `componentchooserfilemanager.h`
- **Purpose:** Declares file manager chooser subclass.
- **Important symbols/config:** Constructor + `mimeTypes()`.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Instantiation target for file-manager component row.
- **Risks:** Minimal.
- **Study notes:** None beyond base integration review.

### `componentchoosergeo.cpp`
- **Purpose:** Geo URI handler chooser.
- **Important symbols/config:** MIME/scheme `x-scheme-handler/geo`; default `marble_geo.desktop`.
- **Dependencies:** `ComponentChooser`; includes `KService` (not directly used in this file).
- **Integration role:** Lets user pick map app for `geo:` links.
- **Risks:** Unused include hints at leftover coupling/cleanup opportunity; single-scheme coverage only.
- **Study notes:** Confirm include can be removed and check related save behavior in base.

### `componentchoosergeo.h`
- **Purpose:** Declares geo chooser type.
- **Important symbols/config:** `explicit` constructor; `mimeTypes()` override.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Type declaration for map handler component.
- **Risks:** Minimal.
- **Study notes:** Note LGPL license in this class pair versus mostly GPL files.

### `componentchooserimageviewer.cpp`
- **Purpose:** Image viewer chooser for common image MIME types.
- **Important symbols/config:** Default `org.kde.gwenview.desktop`; category `"Viewer"`; `imageViewerMimetypes` list (`png`, `jpeg`, `webp`, `avif`, `heif`, etc.).
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Applies one selected app across supported still-image formats.
- **Risks:** MIME coverage is curated and may lag codec/container ecosystem.
- **Study notes:** Compare with Gwenview-supported MIME list to avoid mismatch.

### `componentchooserimageviewer.h`
- **Purpose:** Declares image viewer chooser subclass.
- **Important symbols/config:** Constructor + `mimeTypes()` override.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Header-level contract for chooser registration.
- **Risks:** None significant.
- **Study notes:** Legacy include guards here vs `#pragma once` in other files (style inconsistency only).

### `componentchoosermusicplayer.cpp`
- **Purpose:** Music player chooser over many audio MIME types.
- **Important symbols/config:** Default `org.kde.elisa.desktop`; category `"Player"`; `audioMimetypes` static list.
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Centralizes audio default-app mapping in Defaults KCM.
- **Risks:** Hardcoded list has alias overlap (`audio/mpeg` and `audio/x-mp3`, etc.); possible omissions for modern codecs.
- **Study notes:** Validate list against shared MIME DB and Phonon/Elisa expectations.

### `componentchoosermusicplayer.h`
- **Purpose:** Declares music player chooser.
- **Important symbols/config:** Constructor + `mimeTypes()`.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Enables chooser type hookup.
- **Risks:** Minimal.
- **Study notes:** None beyond consistency with video chooser patterns.

### `componentchooserpdfviewer.cpp`
- **Purpose:** PDF viewer chooser.
- **Important symbols/config:** MIME `application/pdf`; default `okularApplication_pdf.desktop`; empty category string.
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Single-MIME default app mapping for PDFs.
- **Risks:** Empty category may broaden/narrow candidate app filtering depending on base logic.
- **Study notes:** Inspect `ComponentChooser` filtering semantics for empty category.

### `componentchooserpdfviewer.h`
- **Purpose:** Declares PDF viewer chooser subclass.
- **Important symbols/config:** Constructor + `mimeTypes()` override.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Registration surface for PDF component.
- **Risks:** Minimal.
- **Study notes:** Include-guard style differs from neighboring files.

### `componentchoosertel.cpp`
- **Purpose:** Dialer chooser for `tel:` URIs.
- **Important symbols/config:** MIME/scheme `x-scheme-handler/tel`; category `"Dialer"`; default `org.kde.kdeconnect.handler.desktop`.
- **Dependencies:** `ComponentChooser`; includes `KService` (unused here).
- **Integration role:** Routes phone-number links to selected dialer/handler app.
- **Risks:** Desktop default may be unavailable on non-KDEConnect setups; unused include suggests cleanup gap.
- **Study notes:** Check fallback behavior when default app is missing.

### `componentchoosertel.h`
- **Purpose:** Declares tel chooser.
- **Important symbols/config:** `explicit` constructor + `mimeTypes()`.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Type declaration for tel handler component.
- **Risks:** Minimal.
- **Study notes:** LGPL license here as in geo class.

### `componentchooserterminal.cpp`
- **Purpose:** Terminal emulator chooser with custom load/save via generated settings class, not MIME associations.
- **Important symbols/config:** Constructor uses empty MIME and category `"TerminalEmulator"`; `load()` reads `TerminalSettings::terminalService()` and loads model with matching `KService`; `save()` writes `terminalApplication` (exec line) and `terminalService` (storage ID).
- **Dependencies:** `TerminalSettings` (from `terminal_settings.h`), `KService`, `ApplicationModel`, base chooser members (`m_model`, `m_index`, `m_currentApplication`), Qt signals.
- **Integration role:** Specialized component path for terminal defaults, bridging chooser UI to dedicated config keys rather than freedesktop MIME.
- **Risks:** No explicit bounds check on `m_index` before model access in `save()`; writes both exec and service ID, so stale model data could desync settings.
- **Study notes:** Trace `terminal_settings.kcfg`/generated class to see exact storage backend and defaults.

### `componentchooserterminal.h`
- **Purpose:** Declares terminal chooser with custom lifecycle.
- **Important symbols/config:** Overrides `load()` and `save()` only; no `mimeTypes()` override needed.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Signals that terminal component diverges from MIME-based chooser behavior.
- **Risks:** Tight coupling to base internals and generated settings API.
- **Study notes:** Validate behavior under missing/invalid terminal service entries.

### `componentchoosertexteditor.cpp`
- **Purpose:** Text editor chooser for plain text plus common developer/document formats.
- **Important symbols/config:** Default `org.kde.kate.desktop`; category `"TextEditor"`; MIME list includes `text/plain`, `text/markdown`, `application/json`, `application/x-yaml`, etc.
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Applies one editor choice across selected text-centric MIME types.
- **Risks:** MIME curation reflects opinionated scope; could override specialized handlers unexpectedly (e.g., JSON viewers).
- **Study notes:** Review UX expectation: broad “text editor” mapping vs per-format granularity.

### `componentchoosertexteditor.h`
- **Purpose:** Declares text editor chooser class.
- **Important symbols/config:** Constructor + `mimeTypes()` override.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Header contract for instantiation.
- **Risks:** Minimal.
- **Study notes:** None.

### `componentchooservideoplayer.cpp`
- **Purpose:** Video player chooser spanning many video/container MIME types.
- **Important symbols/config:** Default `org.kde.haruna.desktop`; category `"Video"`; extensive `videoMimetypes` including legacy aliases plus `application/x-matroska`.
- **Dependencies:** `ComponentChooser`.
- **Integration role:** Bulk video association setter in the Defaults KCM.
- **Risks:** Large static list prone to staleness/duplication; mixed `video/*` and `application/*` entries may hide edge-case conflicts with other choosers.
- **Study notes:** Compare list to multimedia stack MIME support and to music/player overlap boundaries.

### `componentchooservideoplayer.h`
- **Purpose:** Declares video chooser subclass.
- **Important symbols/config:** Constructor + `mimeTypes()`.
- **Dependencies:** `componentchooser.h`.
- **Integration role:** Enables video component wiring in chooser UI/model.
- **Risks:** Minimal.
- **Study notes:** None beyond standard base-contract tracking.

