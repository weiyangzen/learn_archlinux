# Research: sources/desktop/qtbase/src/widgets/doc/src/windows-and-dialogs/mainwindow.qdoc

Source group: `group-014830-416cfc81e067`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/src/windows-and-dialogs/dialogs.qdoc`

- **Purpose**: Defines Qt documentation nodes for dialog concepts: a `standard-dialogs` group and the `dialogs.html` page (“Dialog Windows”), introducing modal vs modeless dialogs and pointing readers to standard/custom dialog APIs.
- **Important symbols/config**: QDoc commands `\group`, `\page`, `\ingroup`, `\title`, `\brief`, `\previouspage`, `\nextpage`, and `\annotatedlist` (`standard-dialogs`, `dialog-classes`).
- **Dependencies**: Relies on QDoc build/link resolution and existence of the referenced groups/lists (`standard-dialogs`, `dialog-classes`) elsewhere in docs.
- **Integration role**: Acts as a navigation/overview bridge between main-window docs and desktop-integration docs; funnels users toward both ready-made dialogs and `QDialog`-based custom composition.
- **Risks**: If annotated lists or linked pages are renamed/removed, generated docs will have broken navigation or missing content; conceptual brevity may hide important behavior differences (ownership/lifetime/modal event flow) unless covered in linked pages.
- **Study notes**: Cross-check where `dialog-classes` is declared; verify list membership covers current dialog-related classes and examples.

## FILE: `sources/desktop/qtbase/src/widgets/doc/src/windows-and-dialogs/mainwindow.qdoc`

- **Purpose**: Provides two major Qt docs pages: `application-windows.html` (window/dialog concepts, geometry semantics, platform caveats) and `mainwindow.html` (practical `QMainWindow` architecture and usage).
- **Important symbols/config**: Heavy QDoc structure (`\page`, `\section1/2`, `\target`, `\list`, `\snippet`, `\image`, `\annotatedlist`). Key API names documented include `QWidget`, `QMainWindow`, `QDialog`, `QDockWidget`, `QToolBar`, `QMenuBar`, `QStatusBar`, geometry APIs (`x/y/pos/move/frameGeometry` vs `geometry/rect/size/width/height`), and platform notes for X11/Wayland.
- **Dependencies**: Depends on snippet sources (`code/doc_src_qt4-mainwindow.cpp`, `mainwindows/menus/mainwindow.cpp`, `dockwidgets/mainwindow.cpp`) and image assets (`geometry.svg`, `mainwindow-docks-example.svg`) being present and synchronized with APIs.
- **Integration role**: Core conceptual hub in `qt-gui-concepts`; links widget/window model, main-window composition, action system reuse across menus/toolbars, and platform-specific window-manager behavior.
- **Risks**:  
  - Docs can drift if snippets/assets age relative to current Qt APIs.  
  - Platform caveats are easy to overlook; incorrect assumptions about X11 frame geometry or Wayland positioning can cause app bugs.  
  - Statements about automatic taskbar behavior and secondary windows may vary by compositor/window manager policy.
- **Study notes**: Validate snippet compilability against current branch; compare X11/Wayland notes with current Qt platform plugin behavior; map this page to actual tests/examples that cover geometry and top-level window positioning limits.

