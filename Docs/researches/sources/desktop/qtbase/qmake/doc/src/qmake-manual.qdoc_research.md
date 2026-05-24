# Research: sources/desktop/qtbase/qmake/doc/src/qmake-manual.qdoc

Source group: `group-013871-f52507317ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/qmake/doc/src/qmake-manual.qdoc`

- **Purpose:** Primary QDoc source for the qmake manual; defines most end-user pages (manual landing, overview, tutorial, language, advanced usage, platform notes, reference for variables/replace/test functions, config, precompiled headers, common project types, third-party libs).
- **Important symbols/config:** Heavy use of QDoc directives like `\page`, `\title`, `\previouspage`, `\nextpage`, `\keyword`, `\ingroup`, `\section*`, `\list`, `\table`, `\snippet`, `\note`, `\warning`. Documents core qmake control surface: `TEMPLATE`, `CONFIG`, `QT`, `LIBS`, `INCLUDEPATH`, `SUBDIRS`, platform-specific `QMAKE_*`, Android vars, Windows resource/manifest vars, replace/test functions.
- **Dependencies:** Depends on many snippet sources (`code/doc_src_qmake-manual.pro`, `code/doc_src_qmake-manual.cpp`, `qmake/*.pro`, and embedded code blocks), cross-links to other Qt docs (`moc`, `uic`, Qt Creator, deployment docs, resource system), and QDoc generation pipeline.
- **Integration role:** Acts as canonical user-facing specification and tutorial for qmake behavior; also provides intra-doc navigation graph across qmake topics and reference sections.
- **Risks:** Very large single file increases maintenance cost and inconsistency risk; several behaviors are platform/version-sensitive and can drift from actual qmake behavior; duplicated topic lists (also present in separate TOC file) can diverge; there is an explicit omitted note indicating an incomplete/partly incorrect feature-search list in advanced usage.
- **Study notes:** Treat this as authoritative documentation surface, not implementation logic. For behavior analysis, prioritize sections on `CONFIG` semantics, scope evaluation, command-line mode/options, and variable/function reference details (especially overloaded `system()` and build-pass behavior).

## `sources/desktop/qtbase/qmake/doc/src/qmake-toc.qdoc`

- **Purpose:** Dedicated QDoc table-of-contents page (`qmake-toc.html`) listing qmake module topics.
- **Important symbols/config:** Minimal structure with `\page`, `\title`, and nested `\list` links to the same main topic set (overview through reference, plus variables/replace/test functions).
- **Dependencies:** Relies on linked page titles/anchors defined in the manual pages (primarily from `qmake-manual.qdoc`) and QDoc link resolution.
- **Integration role:** Navigation index page for qmake docs module; likely used as an entry/overview page in generated HTML docs.
- **Risks:** Manual duplication of TOC entries can go stale if page names/order change in the main manual; no validation logic here beyond QDoc link checks.
- **Study notes:** Keep this file synchronized with the actual page set and ordering in `qmake-manual.qdoc`; differences here are documentation IA drift, not build/runtime behavior changes.

