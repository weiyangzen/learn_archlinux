# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/src/com/lamerman/FileDialog.java

Source group: `group-023845-0184936d2543`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/src/com/lamerman/FileDialog.java`

**Purpose**
Implements a reusable Android `ListActivity` file picker dialog that lets users browse directories, optionally filter files by extension, select a file, and return the chosen path to the caller activity.

**Important symbols / configuration**
- `ROOT = "/"`: filesystem root used as navigation baseline.
- Intent input extras:
- `START_PATH`: initial directory to open.
- `FORMAT_FILTER`: `String[]` of allowed filename suffixes (case-insensitive `endsWith` match).
- Intent output extra:
- `RESULT_PATH`: selected file path on `RESULT_OK`.
- UI/data keys:
- `ITEM_KEY`, `ITEM_IMAGE`: keys for `SimpleAdapter` rows.
- State/control fields:
- `currentPath`, `parentPath`, `selectedFile`, `lastPositions` (directory scroll-position memory).

**Dependencies**
- Java: `java.io.File`, collections (`ArrayList`, `HashMap`, `TreeMap`).
- Android framework: `ListActivity`, `AlertDialog`, `ListView`, `SimpleAdapter`, lifecycle/input APIs.
- App resources: layouts (`file_dialog_main`, `file_dialog_row`), drawables (`folder`, `file`), strings (`location`, `cant_read_folder`) from `org.freedesktop.gstreamer.tutorials.tutorial_5.R`.

**Integration role**
Acts as a standalone picker activity in the tutorial app flow. Caller launches it with optional start path/filter and reads back `RESULT_PATH` if user confirms. Inferred role in tutorial context: selecting media/content files for playback-related steps.

**Risks / limitations**
- Legacy storage model (`File` + direct `/` traversal) may fail under modern Android scoped storage rules.
- Permission handling is not implemented here; unreadable dirs only show warning dialog.
- Extension filtering is suffix-based only (no MIME/content validation).
- `onKeyDown(KEYCODE_BACK)` is older back-navigation handling style.
- Uses intent mutation (`getIntent().putExtra(...)`) as result carrier; works, but is easy to misuse in refactors.

**Study notes**
- Directory and file display are alphabetically sorted separately via `TreeMap`, then concatenated (dirs first).
- Back navigation restores prior list position using `lastPositions`.
- Clicking a file selects it and enables Select; clicking same file again immediately confirms/finishes.
- Robustness fallback exists if `listFiles()` is `null`: resets to root and retries.

