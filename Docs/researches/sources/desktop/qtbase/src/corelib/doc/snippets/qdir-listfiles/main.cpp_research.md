# Research: sources/desktop/qtbase/src/corelib/doc/snippets/qdir-listfiles/main.cpp

Source group: `group-014159-7632761bb684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/qdir-listfiles/main.cpp`

### Purpose
Demonstration snippet for Qt Core showing how to list directory files with `QDir`, apply filters/sorting, and print size/name rows to stdout.

### Important symbols and configuration
- `QCoreApplication app(argc, argv);`
  - Initializes a Qt console application context (even though no event loop is started).
- `QDir dir;`
  - Uses default directory context (current working directory unless changed externally).
- `dir.setFilter(QDir::Files | QDir::Hidden | QDir::NoSymLinks);`
  - Includes regular files and hidden files; excludes symlinks.
- `dir.setSorting(QDir::Size | QDir::Reversed);`
  - Sorts by size and reverses order relative to default size sort behavior.
- `QFileInfoList list = dir.entryInfoList();`
  - Materializes filtered/sorted file metadata.
- Output formatting:
  - Header: `"     Bytes Filename"`
  - Per item: `QString("%1 %2").arg(fileInfo.size(), 10).arg(fileInfo.fileName())`
  - `qPrintable(...)` bridges Qt string to `std::cout`.

### Dependencies
- Qt Core classes: `QCoreApplication`, `QDir`, `QFileInfo`, `QFileInfoList`, `QString`.
- C++ standard I/O: `<iostream>`.
- Runtime dependency on filesystem state of current directory.

### Integration role
- Located under `doc/snippets`, so this is documentation/example code rather than production library logic.
- Illustrates canonical `QDir` usage pattern likely embedded in Qt docs/tutorial pages.

### Risks / caveats
- Uses current working directory implicitly; output varies by launch context.
- Hidden-file visibility and metadata behavior can differ across platforms/filesystems.
- `QFileInfoList` loads all entries eagerly; not suitable as-is for very large directories.
- Formatting uses simple fixed-width alignment; long filenames may reduce readability.

### Study notes
- Good minimal reference for combining `QDir` filters and sorting flags.
- Compare with alternatives:
  - `QDirIterator` for streaming large directory traversals.
  - Explicit path via `QDir("path")` for deterministic behavior.
- Useful for understanding Qt-to-std output interop through `qPrintable(QString)`.

