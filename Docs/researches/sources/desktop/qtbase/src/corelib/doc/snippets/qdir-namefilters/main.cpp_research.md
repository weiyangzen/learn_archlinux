# Research: sources/desktop/qtbase/src/corelib/doc/snippets/qdir-namefilters/main.cpp

Source group: `group-014160-7510c44cd4f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/qdir-namefilters/main.cpp`

**Purpose**
- Demonstrates how to use `QDir::setNameFilters()` to restrict directory entries by filename patterns (`*.cpp`, `*.cxx`, `*.cc`) in a Qt Core snippet context.
- Also shows combining directory filters and sorting before listing matching files.

**Important symbols / configuration**
- `QDir dir;`
- `dir.setFilter(QDir::Files | QDir::Hidden | QDir::NoSymLinks);`
  - Includes only files, includes hidden files, excludes symbolic links.
- `dir.setSorting(QDir::Size | QDir::Reversed);`
  - Sorts by size with reversed order.
- Snippet block:
  - `QStringList filters; filters << "*.cpp" << "*.cxx" << "*.cc";`
  - `dir.setNameFilters(filters);`
- `QFileInfoList list = dir.entryInfoList();` gathers filtered/sorted entries.
- Output formatting uses `QString("%1 %2").arg(fileInfo.size(), 10).arg(fileInfo.fileName())` and `qPrintable(...)`.

**Dependencies**
- Qt Core types: `QDir`, `QStringList`, `QFileInfoList`, `QFileInfo`, `QString`.
- C++ standard I/O: `<iostream>`.
- Implicit current working directory behavior from default-constructed `QDir`.

**Integration role**
- This is a documentation snippet source under `doc/snippets`, intended for examples in Qt docs rather than production library logic.
- `//! [0] ... //! [0]` markers indicate extractable snippet regions for documentation tooling.

**Risks / caveats**
- Operates on current process directory; results depend on runtime location.
- Hidden-file semantics can vary by platform/filesystem conventions.
- `QDir::Reversed` may invert sort order in ways that are easy to misread without checking `QDir` sort flag behavior.
- Uses `qPrintable`, which is fine for console demos but not robust for all encoding/display environments.

**Study notes**
- Good minimal example of layering three controls: `setFilter` (entry class), `setNameFilters` (pattern match), `setSorting` (ordering).
- Useful reference for `QDir` glob-style matching and `entryInfoList()` workflow.
- Keep in mind this snippet’s goal is API illustration, not portability-hardening or error handling.

