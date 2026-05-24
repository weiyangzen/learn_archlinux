# Research: sources/desktop/qtbase/src/widgets/doc/images/buttonbox-mac-modeless-horizontal.png

Source group: `group-014758-5e317f7e1f7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/images/assistant-toolbar.png`
- **Purpose:** Screenshot illustrating `QToolButton` usage in a real toolbar (Qt Assistant).
- **Important symbols/config:** `QToolButton`, `QToolBar`, `QAction`; QDoc `\inlineimage`/caption in class docs.
- **Dependencies:** Qt Widgets docs generation (QDoc) + image asset presence.
- **Integration role:** Visual anchor in `QToolButton` API narrative (action sharing, auto-raise behavior context).
- **Risks / study notes:** Can drift from current Assistant UI; verify screenshot still matches behavior described in nearby text.  
  Ref: [qtoolbutton.cpp:132](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qtoolbutton.cpp:132)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-gnomelayout-horizontal.png`
- **Purpose:** Shows horizontal `GnomeLayout` button ordering.
- **Important symbols/config:** `QDialogButtonBox`, layout policy enum (`ButtonLayout`), style hint `SH_DialogButtonLayout`.
- **Dependencies:** Platform/style-specific button-order conventions reflected by QStyle.
- **Integration role:** One cell in the horizontal layout comparison table.
- **Risks / study notes:** If style policy changes, this image may become misleading; keep table and screenshot synchronized.  
  Ref: [qdialogbuttonbox.cpp:69](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:69)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-gnomelayout-vertical.png`
- **Purpose:** Shows vertical `GnomeLayout` arrangement.
- **Important symbols/config:** Same `QDialogButtonBox` layout policy mechanism, vertical orientation.
- **Dependencies:** QStyle-driven policy + orientation path.
- **Integration role:** Vertical comparison table, Gnome column.
- **Risks / study notes:** Visual stale risk on style updates; confirm orientation-specific spacing/order.  
  Ref: [qdialogbuttonbox.cpp:89](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:89)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-kdelayout-horizontal.png`
- **Purpose:** Horizontal KDE-style button order example.
- **Important symbols/config:** `QDialogButtonBox::ButtonLayout` (`KdeLayout` variant in docs).
- **Dependencies:** KDE style conventions represented through style hint.
- **Integration role:** Horizontal layout matrix, KDE row.
- **Risks / study notes:** Cross-desktop style evolution can invalidate ordering shown.  
  Ref: [qdialogbuttonbox.cpp:75](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:75)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-kdelayout-vertical.png`
- **Purpose:** Vertical KDE-style layout screenshot.
- **Important symbols/config:** Orientation-specific rendering under KDE policy.
- **Dependencies:** QStyle layout hint + vertical box layout.
- **Integration role:** Vertical table, KDE column.
- **Risks / study notes:** Keep in sync with actual runtime order/spacing for KDE styles.  
  Ref: [qdialogbuttonbox.cpp:99](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:99)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-mac-modeless-horizontal.png`
- **Purpose:** Horizontal modeless macOS appearance for Action/Help-role-only boxes.
- **Important symbols/config:** Role-based modeless condition (`ActionRole`/`HelpRole`) + macOS variant.
- **Dependencies:** macOS-specific style behavior.
- **Integration role:** Separate table documenting alternate modeless Mac look.
- **Risks / study notes:** High platform-UI drift risk across macOS releases; re-capture periodically.  
  Ref: [qdialogbuttonbox.cpp:110](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:110)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-mac-modeless-vertical.png`
- **Purpose:** Vertical modeless macOS variant screenshot.
- **Important symbols/config:** Same role-gated modeless path, vertical orientation.
- **Dependencies:** macOS style implementation details.
- **Integration role:** Complements horizontal modeless screenshot.
- **Risks / study notes:** Ensure caption text reflects vertical orientation correctly (doc text currently reuses “horizontal modeless style”).  
  Ref: [qdialogbuttonbox.cpp:118](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:118)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-maclayout-horizontal.png`
- **Purpose:** Horizontal standard `MacLayout` ordering.
- **Important symbols/config:** `QDialogButtonBox` style-selected `MacLayout`.
- **Dependencies:** macOS style hint routing.
- **Integration role:** Horizontal layout comparison set.
- **Risks / study notes:** Validate against current native HIG expectations for default/accept/cancel placement.  
  Ref: [qdialogbuttonbox.cpp:79](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:79)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-maclayout-vertical.png`
- **Purpose:** Vertical `MacLayout` example.
- **Important symbols/config:** Orientation + Mac policy.
- **Dependencies:** Same QStyle policy path as other buttonbox images.
- **Integration role:** Vertical comparison table, Mac column.
- **Risks / study notes:** Visual mismatch risk if style spacing metrics change.  
  Ref: [qdialogbuttonbox.cpp:102](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:102)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-winlayout-horizontal.png`
- **Purpose:** Horizontal Windows-style button order.
- **Important symbols/config:** `WinLayout` policy in docs.
- **Dependencies:** Windows style conventions exposed via style hint.
- **Integration role:** Horizontal table row for Win layout.
- **Risks / study notes:** Should be checked against current Windows style/theme defaults.  
  Ref: [qdialogbuttonbox.cpp:83](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:83)

### `sources/desktop/qtbase/src/widgets/doc/images/buttonbox-winlayout-vertical.png`
- **Purpose:** Vertical Windows-style button arrangement.
- **Important symbols/config:** Vertical orientation under `WinLayout`.
- **Dependencies:** QStyle policy + orientation.
- **Integration role:** Vertical table, Win column.
- **Risks / study notes:** Keep aligned with any style plugin changes affecting default ordering.  
  Ref: [qdialogbuttonbox.cpp:105](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp:105)

### `sources/desktop/qtbase/src/widgets/doc/images/checkboxes-exclusive.png`
- **Purpose:** Demonstrates exclusive checkbox behavior.
- **Important symbols/config:** `QCheckBox`, logical grouping via `QButtonGroup` for exclusivity.
- **Dependencies:** QButtonGroup semantics (no visual container by itself).
- **Integration role:** Side-by-side contrast with non-exclusive image in class docs.
- **Risks / study notes:** Users may confuse with radio-button semantics; text/image pair should clearly emphasize “exclusive via grouping.”  
  Ref: [qcheckbox.cpp:68](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qcheckbox.cpp:68)

### `sources/desktop/qtbase/src/widgets/doc/images/checkboxes-non-exclusive.png`
- **Purpose:** Demonstrates independent multi-select checkbox behavior.
- **Important symbols/config:** Default `QCheckBox` state independence.
- **Dependencies:** None beyond base checkbox behavior.
- **Integration role:** Comparative second panel against exclusive grouping.
- **Risks / study notes:** Keep labels/options comparable to exclusive panel to avoid ambiguity in visual comparison.  
  Ref: [qcheckbox.cpp:71](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qcheckbox.cpp:71)

### `sources/desktop/qtbase/src/widgets/doc/images/clock.png`
- **Purpose:** Screenshot for model/view tutorial section where table data updates every second.
- **Important symbols/config:** `QTimer`, `QAbstractItemModel::dataChanged()`, `QTableView::setModel()`.
- **Dependencies:** Tutorial example `examples/widgets/tutorials/modelview/3_changingmodel`.
- **Integration role:** Visual proof of dynamic model updates in a “read-only” table.
- **Risks / study notes:** If tutorial code changes update frequency or display format, screenshot becomes conceptually inconsistent.  
  Ref: [modelview.qdoc:301](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/modelview.qdoc:301)

### `sources/desktop/qtbase/src/widgets/doc/images/collapsed_combobox.png`
- **Purpose:** Shows `QComboBox` in collapsed state.
- **Important symbols/config:** `QComboBox` class intro table pairing collapsed vs expanded.
- **Dependencies:** Companion image `expanded_combobox.png` for state contrast.
- **Integration role:** First visual in class-level behavior explanation.
- **Risks / study notes:** Caption typo in docs (“QCombobox”) may be worth cleanup while touching this area.  
  Ref: [qcombobox.cpp:1209](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/widgets/qcombobox.cpp:1209)

### `sources/desktop/qtbase/src/widgets/doc/images/columnview.png`
- **Purpose:** Depicts directory contents shown as columns.
- **Important symbols/config:** `QColumnView`; listed in model/view widget matrix.
- **Dependencies:** Model/view docs; runtime feature may be gated by `QT_CONFIG(columnview)` in code paths.
- **Integration role:** Visual slot for “tree as hierarchy of lists” explanation.
- **Risks / study notes:** Ensure screenshot matches modern platform style and still clearly communicates column hierarchy.  
  Ref: [modelview.qdoc:132](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/modelview.qdoc:132)

### `sources/desktop/qtbase/src/widgets/doc/images/cuberhiwidget-example.jpg`
- **Purpose:** Hero screenshot for Cube RHI Widget example.
- **Important symbols/config:** `QRhiWidget`, `QPainter` texture source, toggles for MSAA/sample count/fixed buffer size.
- **Dependencies:** Example `rhi/cuberhiwidget`.
- **Integration role:** Establishes what “complex rendering overlays” outcome should look like.
- **Risks / study notes:** High drift risk if rendering pipeline/UI controls change; useful as regression visual for overlay stacking claims.  
  Ref: [cuberhiwidget.qdoc:5](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/doc/src/cuberhiwidget.qdoc:5)

### `sources/desktop/qtbase/src/widgets/doc/images/customcompleter-example.png`
- **Purpose:** Main screenshot for Custom Completer example.
- **Important symbols/config:** `QCompleter`, `TextEdit` subclass, model-backed word suggestions.
- **Dependencies:** Resource word list (`wordlist.txt`) + example wiring.
- **Integration role:** Shows end-user behavior target before code walkthrough.
- **Risks / study notes:** If default font/theme or instruction text changes, screenshot may age quickly.  
  Ref: [customcompleter.qdoc:12](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/customcompleter/doc/src/customcompleter.qdoc:12)

### `sources/desktop/qtbase/src/widgets/doc/images/customcompleter-insertcompletion.png`
- **Purpose:** Diagram/screenshot explaining `insertCompletion()` character insertion.
- **Important symbols/config:** `completion.length()`, `completionPrefix().length()`, `QTextCursor` insertion of suffix.
- **Dependencies:** `QCompleter::activated()` signal flow.
- **Integration role:** Bridges conceptual explanation and actual slot logic.
- **Risks / study notes:** Must stay consistent with shown literal example (“ACT” → “ACTUAL” and extra=3).  
  Ref: [customcompleter.qdoc:84](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/tools/customcompleter/doc/src/customcompleter.qdoc:84)

### `sources/desktop/qtbase/src/widgets/doc/images/designer-stylesheet-options.webp`
- **Purpose:** Shows Designer UI for opening/editing a widget stylesheet.
- **Important symbols/config:** QDoc page `stylesheet-designer.html`; action “Change styleSheet...”.
- **Dependencies:** Qt Widgets Designer UI state.
- **Integration role:** First step image in Designer integration workflow.
- **Risks / study notes:** UI wording/layout can change between Qt Creator/Designer versions; stale screenshots reduce instructional accuracy.  
  Ref: [stylesheet.qdoc:529](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/stylesheet.qdoc:529)

### `sources/desktop/qtbase/src/widgets/doc/images/designer-stylesheet-usage.webp`
- **Purpose:** Preview result after Apply/OK in stylesheet editor.
- **Important symbols/config:** Same `stylesheet-designer.html` section, post-edit rendering.
- **Dependencies:** Designer preview rendering path.
- **Integration role:** Outcome image for the styling workflow.
- **Risks / study notes:** Must match preceding options/highlighter screenshots to preserve flow coherence.  
  Ref: [stylesheet.qdoc:549](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/stylesheet.qdoc:549)

### `sources/desktop/qtbase/src/widgets/doc/images/designer-validator-highlighter.webp`
- **Purpose:** Shows syntax highlighter + validator status in stylesheet editor.
- **Important symbols/config:** Validator validity indicator (bottom-left), highlighting support.
- **Dependencies:** Designer stylesheet editor features.
- **Integration role:** Middle image proving validation support, between edit and preview.
- **Risks / study notes:** If validator UI location/text changes, this can confuse readers following exact steps.  
  Ref: [stylesheet.qdoc:542](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/stylesheet.qdoc:542)

### `sources/desktop/qtbase/src/widgets/doc/images/desktop-examples.png`
- **Purpose:** Category image for “Desktop Examples”.
- **Important symbols/config:** QDoc group `examples-desktop`.
- **Dependencies:** Example set metadata in `qtwidgets-examples.qdoc`.
- **Integration role:** Visual header for desktop-integration examples index section.
- **Risks / study notes:** If example lineup changes, image can become misleading as category representative.  
  Ref: [qtwidgets-examples.qdoc:61](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/qtwidgets-examples.qdoc:61)

### `sources/desktop/qtbase/src/widgets/doc/images/dialog-examples.png`
- **Purpose:** Category image for “Dialog Examples”.
- **Important symbols/config:** QDoc group `examples-dialogs`.
- **Dependencies:** Dialog examples catalog content.
- **Integration role:** Visual anchor for standard/custom dialog examples section.
- **Risks / study notes:** Should reflect both standard and custom dialog themes described in text.  
  Ref: [qtwidgets-examples.qdoc:79](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/widgets/doc/src/qtwidgets-examples.qdoc:79)



