# Research: sources/desktop/plasma-desktop/kcms/desktoppaths/ui/UrlRequester.qml

Source group: `group-011871-cd63e3a7f1ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/desktoppaths/ui/UrlRequester.qml`

**Purpose**
Reusable row widget for one desktop-path setting: shows current folder path (read-only), highlights when changed from default, and opens a folder picker to emit a new selection upstream.

**Important symbols / configuration**
- `required property url location`, `defaultLocation`: current and baseline values from settings backend.
- `required property int textFieldWidth`: externally controlled width to keep rows aligned.
- `readonly property int implicitTextFieldWidth`: computed from `TextMetrics` + paddings; used by parent to size all fields consistently.
- `signal newLocationSelected(url newLocation)`: only output event for updates.
- `Component fileDialogComponent` with `FolderDialog`:
  - `currentFolder` initialized to home directory via `StandardPaths`.
  - `onAccepted`: emits `newLocationSelected(selectedFolder)`, then `destroy()`.
  - `onRejected`: `destroy()`.
  - `Component.onCompleted: open()` for immediate display.
- `KCM.SettingHighlighter { highlight: location !== defaultLocation }`: visual dirty-state indicator.
- `QQC2.TextField`:
  - Displays `location.toString().substr(7)` (strips `file://` prefix).
  - `readOnly: true`; tooltip and accessible description forwarded from container.
- `QQC2.Button`:
  - Icon-only “document-open”; on click creates dialog via `incubateObject(urlRequester)`.

**Dependencies**
- Qt: `QtCore`, `QtQuick`, `QtQuick.Controls`, `QtQuick.Dialogs`.
- KDE: `Kirigami`, `KCM` (`SettingHighlighter`).
- Relies on `i18nc` text passed by parent for accessibility/tooltips.

**Integration role**
Child component consumed repeatedly by `main.qml`; centralizes folder-picking behavior and dirty highlighting while leaving labels, setting bindings, and update handlers to parent.

**Risks / edge cases**
- `substr(7)` assumes `file://` URL form; non-file schemes or encoded paths may render oddly.
- Dialog is dynamically created/destroyed; safe but easy to break if lifecycle callbacks change.
- Uses home as initial folder rather than current setting path, which may be less convenient UX.

**Study notes**
- Good example of “dumb UI + emitted signal” pattern in QML KCMs.
- Width negotiation strategy (`implicitTextFieldWidth`) is intentional for FormLayout narrow-mode overflow control.

---

## `sources/desktop/plasma-desktop/kcms/desktoppaths/ui/main.qml`

**Purpose**
Top-level KCM page for configuring standard user folders (Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects) using repeated `UrlRequester` instances bound to `kcm.settings`.

**Important symbols / configuration**
- Root: `KCM.SimpleKCM` with buttons `Default | Apply`.
- Sizing: `implicitWidth/implicitHeight` based on `Kirigami.Units.gridUnit`.
- `availableSpace`:
  - Computes horizontal space for text fields.
  - Subtracts assumed scrollbar width (`gridUnit`) when `__flickableOverflows` is true (noted FIXME).
  - Also subtracts button width, spacing, paddings.
- `commonFieldWidth`:
  - `min(availableSpace, max(all requesters' implicitTextFieldWidth))`.
  - Ensures consistent field widths without overflow.
- Hidden `buttonMetrics` (`QQC2.Button`) captures standard open-button implicit width for layout math.
- `Kirigami.FormLayout` contains 9 `UrlRequester`s, each with:
  - Localized label and accessible description.
  - `location`/`defaultLocation` bound to corresponding `kcm.settings.*`.
  - `onNewLocationSelected` writing back to `kcm.settings.*Location`.

**Dependencies**
- QtQuick stack + Layouts + QQC2.
- KDE Kirigami and KCM modules.
- Local component dependency: `UrlRequester.qml`.
- Backend dependency: injected `kcm.settings` object with per-folder properties.

**Integration role**
Acts as the binding layer between UI controls and persistent KCM settings object; delegates folder-selection UI details to `UrlRequester` and keeps uniform layout/behavior across all path types.

**Risks / edge cases**
- Scrollbar width heuristic (`gridUnit`) is explicitly approximate; possible layout mismatch across styles/platforms.
- Relies on private-ish `__flickableOverflows`; could be fragile if upstream API behavior changes.
- `commonFieldWidth` depends on each child’s text metrics; very long localized/encoded paths may still stress narrow layouts.

**Study notes**
- Clear pattern for multi-setting KCM forms: repeated component instances + direct property assignment handlers.
- `buttonMetrics` trick is a pragmatic layout workaround worth reusing in FormLayout-based pages.

