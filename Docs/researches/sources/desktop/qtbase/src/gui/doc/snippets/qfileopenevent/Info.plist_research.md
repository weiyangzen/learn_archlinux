# Research: sources/desktop/qtbase/src/gui/doc/snippets/qfileopenevent/Info.plist

Source group: `group-014311-317175e6d83d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/doc/snippets/qfileopenevent/Info.plist`

**Purpose**
- Documentation snippet showing minimal Apple `Info.plist` entries needed so app launch/open flows can deliver file-open events to Qt (`QFileOpenEvent`), with a separate iOS key example.

**Important symbols / configuration**
- `CFBundleDocumentTypes`:
  - Declares supported document types for the app.
- `LSItemContentTypes` = `public.png`:
  - Registers PNG UTI handling.
- `CFBundleTypeRole` = `Viewer`:
  - Declares app’s role for that document type.
- iOS snippet:
  - `UISupportsDocumentBrowser` = `true` for document-browser-based file workflows.

**Dependencies**
- Apple bundle metadata system (`Info.plist`, UTI model, Launch Services).
- Platform behavior that maps file associations/open actions into app events consumed by Qt.

**Integration role**
- Platform-side prerequisite for the runtime `QEvent::FileOpen` path shown in the C++ snippet.
- Without matching plist declarations, open-file actions may not route into the Qt app as expected.

**Risks / caveats**
- Overly narrow type (`public.png`) limits which files trigger open handling.
- iOS key is shown standalone; real app plist must preserve valid structure/placement.
- Role mismatch (`Viewer` vs editor intent) can cause UX or OS association inconsistencies.

**Study notes**
- This snippet is intentionally minimal and illustrative; real apps typically add bundle type names/icons/extensions and broader/explicit UTI coverage.
- Correlate this file with the `main.cpp` event override to understand end-to-end flow (OS association -> Qt event dispatch).

---

## `sources/desktop/qtbase/src/gui/doc/snippets/qfileopenevent/main.cpp`

**Purpose**
- Demonstrates handling `QEvent::FileOpen` by subclassing `QApplication` and overriding `event()`.

**Important symbols / configuration**
- `class MyApplication : public QApplication`
- `bool event(QEvent *event) override`
- `QEvent::FileOpen` type check.
- `QFileOpenEvent` extraction and input variants:
  - `openEvent->url()`
  - local file path via `url.toLocalFile()`
  - fallback mention of `openEvent->file()`
- Main loop wiring:
  - `QPushButton` quit button
  - signal-slot connect to `QApplication::quit`
  - `app.exec()`

**Dependencies**
- Qt GUI/application stack: `QApplication`, `QEvent`, `QFileOpenEvent`, `QUrl`, `QFile`, widgets/signal-slot.
- Platform open-file delivery (enabled by plist/app metadata on Apple platforms).

**Integration role**
- Runtime handler endpoint for OS-delivered open requests.
- Shows branching strategy for local file URLs vs other valid URLs vs plain filename fallback.

**Risks / caveats**
- Uses `static_cast` after type check; safe in this pattern, but correctness depends on maintaining that guard.
- Snippet omits real file I/O/error handling, URL-scheme validation, and security checks.
- Always calls base `QApplication::event(event)` after handling; no explicit acceptance/short-circuit, so behavior depends on base processing expectations.

**Study notes**
- Key takeaway is centralizing file-open handling at application event level rather than per-widget.
- Compare URL-first handling (`url()`) with legacy/file-string fallback (`file()`) when designing cross-platform open logic.

