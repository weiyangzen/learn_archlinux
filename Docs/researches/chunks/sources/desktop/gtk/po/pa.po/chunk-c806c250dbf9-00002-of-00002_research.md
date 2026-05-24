### `sources/desktop/gtk/po/pa.po` (chunk `c806c250dbf9-00002-of-00002`)

**Purpose**
- Punjabi (`pa`) gettext catalog content for GTK stack UI/error strings.
- This chunk is almost entirely `#~` obsolete entries, so it is primarily historical translation data, not currently active runtime catalog content.

**Important symbols/configuration observed**
- Gettext structures: `msgid`, `msgstr`, `msgctxt`, plural forms (`msgid_plural` + `msgstr[0/1]`), and `#, fuzzy`.
- Obsolete marker `#~` dominates this chunk.
- Format placeholders that must stay exact: `%s`, `%d`, `%u`, `%ld`, positional forms like `%2$d`.
- UI accelerator markers (`_`) embedded in labels.
- Runtime/config strings referenced in messages: `GTK_TEST_TOUCHSCREEN`, `GDK_GL=always|disable`, `--gdk-debug`, `--gdk-no-debug`, `G_FILENAME_ENCODING`.

**Dependencies and linked subsystems (from string domains)**
- GTK/GDK UI and inspector tooling.
- File chooser/bookmarks/network mounts/workspaces.
- Printing pipeline/status messages.
- Input method menus.
- GdkPixbuf image loader/saver codecs and error paths: ANI, BMP, GIF, ICO, ICNS, JPEG/JPEG2000, PNG, PNM, QTIF, RAS, TGA, TIFF, WBMP, XBM, XPM, EMF/WMF.

**Integration role**
- Serves as localization source for translation tooling (`msgmerge`/`msgfmt`) in GTK localization flow.
- In this chunk’s state (obsolete entries), its role is mostly reference/backlog for translators and merge history rather than active shipped strings.

**Risks**
- Placeholder/positional format mismatches can cause runtime formatting errors if entries are reactivated.
- Accelerator (`_`) conflicts or misplaced markers can break keyboard UX.
- Stale obsolete strings may be accidentally revived during merges.
- Visible inconsistency/typos in legacy metadata (example: `msgctxt "input menthod menu"` typo) can complicate maintenance.
- Potential semantic drift in older technical strings (debug/env-var guidance) vs current code behavior.

**Study notes**
- Treat this chunk as legacy corpus; prioritize active (non-`#~`) entries elsewhere for current product quality.
- If cleanup/validation is needed, run format checks (`msgfmt --check-format`) and accelerator collision review before reusing any obsolete translations.
- This chunk is a good map of historical GTK surface area (inspector, printing, file dialogs, image codecs) for tracing older UI/error terminology in Punjabi.
