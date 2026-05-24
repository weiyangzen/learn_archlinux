# Research: sources/desktop/qtbase/src/widgets/doc/images/widgets-tutorial-nestedlayouts.png

Source group: `group-014774-11968e48cb78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-border-image-wrong.png`
- **Purpose:** Example screenshot for Qt Style Sheets border-image behavior (the “wrong” case).
- **Key config/symbols:** PNG, `357x34`, RGB; referenced via `\image stylesheet-border-image-wrong.png`.
- **Dependencies:** QDoc image resolution + stylesheet docs page.
- **Integration role:** Used in `widgets-and-layouts/stylesheet.qdoc:4490`.
- **Risks:** If style engine output changes, doc screenshot can become misleading.
- **Study notes:** Compare with nearby border-image examples in same qdoc section.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-boxmodel.png`
- **Purpose:** Box model diagram/screenshot for style sheet documentation.
- **Key config/symbols:** PNG, `400x354`, RGBA; `\image stylesheet-boxmodel.png`.
- **Dependencies:** QDoc + style sheet chapter.
- **Integration role:** `stylesheet.qdoc:572`.
- **Risks:** Conceptual mismatch if wording or box-model semantics evolve.
- **Study notes:** Read section around line 572 to confirm labels and padding/margin semantics.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-branch-closed.png`
- **Purpose:** Inline branch icon legend (closed/right arrow).
- **Key config/symbols:** PNG, `8x12`, RGBA; used with `\inlineimage`.
- **Dependencies:** QDoc inline image handling.
- **Integration role:** `stylesheet.qdoc:4428`.
- **Risks:** Tiny pixel asset; scaling/HiDPI can blur.
- **Study notes:** Validate alongside other branch glyph assets (`open`, `more`, `end`, `vline`).

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-branch-end.png`
- **Purpose:** Inline legend for terminating branch line.
- **Key config/symbols:** PNG, `81x58`, 4-bit palette.
- **Dependencies:** QDoc inline image rendering.
- **Integration role:** `stylesheet.qdoc:4427`.
- **Risks:** Palette asset may show banding if converted.
- **Study notes:** Check that intended size in docs is consistent with neighboring branch assets.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-branch-more.png`
- **Purpose:** Inline legend for branch junction line.
- **Key config/symbols:** PNG, `24x17`, 4-bit palette.
- **Dependencies:** QDoc inline image path lookup.
- **Integration role:** `stylesheet.qdoc:4426`.
- **Risks:** Visual inconsistency if branch style examples are updated.
- **Study notes:** Keep synchronized with branch pseudo-state examples.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-branch-open.png`
- **Purpose:** Inline legend for opened/down branch arrow.
- **Key config/symbols:** PNG, `12x8`, RGBA.
- **Dependencies:** QDoc.
- **Integration role:** `stylesheet.qdoc:4429`.
- **Risks:** Small icon readability in generated docs.
- **Study notes:** Verify semantic pairing with “closed” icon in same list.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-redbutton1.png`
- **Purpose:** Visual result of first red button style example (flat).
- **Key config/symbols:** PNG, `125x47`, 8-bit palette.
- **Dependencies:** Style sheet docs examples.
- **Integration role:** `stylesheet.qdoc:3967`.
- **Risks:** Screenshot drift vs current platform style/theme.
- **Study notes:** Check with following redbutton2/3 progression for narrative continuity.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-redbutton2.png`
- **Purpose:** Second red button style variant (bordered).
- **Key config/symbols:** PNG, `124x41`, 8-bit palette.
- **Dependencies:** Same style sheet chapter.
- **Integration role:** `stylesheet.qdoc:3986`.
- **Risks:** Inconsistent size/look vs redbutton1/3 can confuse.
- **Study notes:** Confirm each image maps to the exact preceding QSS snippet.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-redbutton3.png`
- **Purpose:** Third red button style variant.
- **Key config/symbols:** PNG, `228x64`, 8-bit palette.
- **Dependencies:** QDoc + style sheet examples.
- **Integration role:** `stylesheet.qdoc:3996`.
- **Risks:** Larger dimensions can alter relative layout in docs.
- **Study notes:** Ensure this is intentionally wider than first two examples.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-scrollbar1.png`
- **Purpose:** Styled scrollbar screenshot (green stylized).
- **Key config/symbols:** PNG, `182x31`, 2-bit palette.
- **Dependencies:** QDoc style sheet docs.
- **Integration role:** `stylesheet.qdoc:4237`.
- **Risks:** Very low bit-depth; conversion/editing can easily corrupt look.
- **Study notes:** Compare against related styled scrollbar image 2.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-scrollbar2.png`
- **Purpose:** Colorized scrollbar screenshot.
- **Key config/symbols:** PNG, `271x21`, 4-bit palette.
- **Dependencies:** Same section as scrollbar1.
- **Integration role:** `stylesheet.qdoc:4261`.
- **Risks:** Theme updates can invalidate appearance explanation.
- **Study notes:** Verify surrounding text still describes this visual correctly.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-treeview.png`
- **Purpose:** Tree view screenshot with styled branches.
- **Key config/symbols:** PNG, `272x214`, 8-bit palette.
- **Dependencies:** Tree branch style examples + branch legend assets.
- **Integration role:** `stylesheet.qdoc:4442`.
- **Risks:** If branch pseudo-controls change, legend/image mismatch appears.
- **Study notes:** Cross-check against branch inline images listed nearby.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-vline.png`
- **Purpose:** Inline legend for vertical branch line.
- **Key config/symbols:** PNG, `81x58`, 2-bit palette.
- **Dependencies:** QDoc inline rendering.
- **Integration role:** `stylesheet.qdoc:4425`.
- **Risks:** Potential scaling artifacts due to tiny binary asset.
- **Study notes:** Keep in sync with branch-end/more/open/closed docs.

### `sources/desktop/qtbase/src/widgets/doc/images/swipegesture.png`
- **Purpose:** API docs illustration for swipe gesture.
- **Key config/symbols:** PNG, `221x131`, RGBA.
- **Dependencies:** `qgesture.cpp` embedded docs (`\image` command).
- **Integration role:** `src/widgets/kernel/qgesture.cpp:594`.
- **Risks:** If gesture semantics/UI wording changes, image may become stale.
- **Study notes:** Check adjacent gesture docs for direction/state interpretation.

### `sources/desktop/qtbase/src/widgets/doc/images/system-tray.webp`
- **Purpose:** System tray example image (Windows 10 in caption).
- **Key config/symbols:** WebP asset; referenced by `\image system-tray.webp`.
- **Dependencies:** QDoc/WebP support in doc toolchain.
- **Integration role:** `src/widgets/util/qsystemtrayicon.cpp:67`.
- **Risks:** WebP decode support differences in tooling; platform screenshot can age quickly.
- **Study notes:** Confirm docs pipeline keeps WebP untouched or converts consistently.

### `sources/desktop/qtbase/src/widgets/doc/images/tabWidget-stylesheet1.png`
- **Purpose:** First tab widget style screenshot.
- **Key config/symbols:** PNG, `319x35`, 8-bit palette.
- **Dependencies:** Style sheet tab examples.
- **Integration role:** `stylesheet.qdoc:4310`.
- **Risks:** Tab geometry/text can drift when style code snippets change.
- **Study notes:** Validate against tabWidget-stylesheet2/3 sequence.

### `sources/desktop/qtbase/src/widgets/doc/images/tabWidget-stylesheet2.png`
- **Purpose:** Overlapped tabs screenshot.
- **Key config/symbols:** PNG, `315x33`, 8-bit palette.
- **Dependencies:** Same tab section.
- **Integration role:** `stylesheet.qdoc:4317`.
- **Risks:** Visual mismatch with prose (“overlapped”) if replaced incorrectly.
- **Study notes:** Confirm overlap is visually clear at generated doc scale.

### `sources/desktop/qtbase/src/widgets/doc/images/tabWidget-stylesheet3.png`
- **Purpose:** Centered tabs screenshot.
- **Key config/symbols:** PNG, `317x31`, 8-bit palette.
- **Dependencies:** Tab style docs.
- **Integration role:** `stylesheet.qdoc:4328`.
- **Risks:** Center alignment may look ambiguous in narrow snapshots.
- **Study notes:** Keep dimensions consistent with neighboring tab screenshots.

### `sources/desktop/qtbase/src/widgets/doc/images/tableWidget-stylesheet.png`
- **Purpose:** Styled table view/widget screenshot.
- **Key config/symbols:** PNG, `475x112`, RGB.
- **Dependencies:** Style sheet docs for table styling.
- **Integration role:** `stylesheet.qdoc:4343`.
- **Risks:** If table style snippet changes, screenshot quickly goes stale.
- **Study notes:** Check if it still demonstrates target selectors/pseudo-states.

### `sources/desktop/qtbase/src/widgets/doc/images/tableview.png`
- **Purpose:** Model/View docs inline image for table view.
- **Key config/symbols:** PNG, `266x202`, RGB.
- **Dependencies:** `modelview.qdoc` image inclusion.
- **Integration role:** `modelview.qdoc:122` (`\inlineimage tableview.png`).
- **Risks:** Separate API docs use `fusion-tableview.png`; naming overlap can confuse maintenance.
- **Study notes:** Distinguish this from fusion-themed assets used in itemviews cpp docs.

### `sources/desktop/qtbase/src/widgets/doc/images/tree_2_with_algorithm.png`
- **Purpose:** Diagram of model/view with algorithmic flow.
- **Key config/symbols:** PNG, `800x220`, RGB.
- **Dependencies:** Model/View conceptual docs.
- **Integration role:** `modelview.qdoc:419`.
- **Risks:** Conceptual diagrams age when architecture text is revised.
- **Study notes:** Review with associated explanatory paragraph, not standalone.

### `sources/desktop/qtbase/src/widgets/doc/images/treeview.png`
- **Purpose:** Tree view screenshot for Model/View docs.
- **Key config/symbols:** PNG, `367x199`, RGB.
- **Dependencies:** `modelview.qdoc` image refs.
- **Integration role:** `modelview.qdoc:28`, `modelview.qdoc:127`.
- **Risks:** Multiple similarly named tree images exist (`fusion-treeview.png`, `stylesheet-treeview.png`).
- **Study notes:** Maintain clear semantic split: generic modelview vs fusion vs stylesheet.

### `sources/desktop/qtbase/src/widgets/doc/images/whatsthis.png`
- **Purpose:** “What’s This?” mode illustration.
- **Key config/symbols:** PNG, `284x246`, 8-bit palette.
- **Dependencies:** `qwhatsthis.cpp` docs.
- **Integration role:** `src/widgets/kernel/qwhatsthis.cpp:76`.
- **Risks:** UI mode visuals can look dated across OS versions.
- **Study notes:** Ensure caption still matches highlighted UI element.

### `sources/desktop/qtbase/src/widgets/doc/images/widget-examples.png`
- **Purpose:** Gallery image for widgets examples index.
- **Key config/symbols:** PNG, `150x108`, RGB.
- **Dependencies:** examples overview qdoc.
- **Integration role:** `qtwidgets-examples.qdoc:10`.
- **Risks:** New/removed examples can make gallery outdated.
- **Study notes:** Good candidate for periodic refresh during docs releases.

### `sources/desktop/qtbase/src/widgets/doc/images/widgetdelegate.png`
- **Purpose:** Item delegate API illustration (e.g., progress in a view).
- **Key config/symbols:** PNG, `303x151`, RGBA.
- **Dependencies:** `qabstractitemdelegate.cpp` docs.
- **Integration role:** `src/widgets/itemviews/qabstractitemdelegate.cpp:65`.
- **Risks:** Delegate visuals may diverge from modern style defaults.
- **Study notes:** Verify it still demonstrates custom painting/editing intent.

### `sources/desktop/qtbase/src/widgets/doc/images/widgetmapper.png`
- **Purpose:** Form screenshot for widget mapper concept.
- **Key config/symbols:** PNG, `270x214`, RGBA.
- **Dependencies:** Model/View docs.
- **Integration role:** `modelview.qdoc:156`.
- **Risks:** If mapper walkthrough changes fields, screenshot mismatch occurs.
- **Study notes:** Align with any code snippet naming person/info fields.

### `sources/desktop/qtbase/src/widgets/doc/images/widgets-tutorial-childwidget.png`
- **Purpose:** Tutorial inline screenshot for child widget step.
- **Key config/symbols:** PNG, `348x306`, RGBA.
- **Dependencies:** widgets tutorial qdoc.
- **Integration role:** `widgets-tutorial.qdoc:143`.
- **Risks:** Tutorial sequence confusion if steps/images are reordered.
- **Study notes:** Validate sequence with toplevel/windowlayout/nestedlayouts images.

### `sources/desktop/qtbase/src/widgets/doc/images/widgets-tutorial-nestedlayouts.png`
- **Purpose:** Tutorial screenshot showing nested layouts.
- **Key config/symbols:** PNG, `332x312`, RGBA.
- **Dependencies:** same tutorial.
- **Integration role:** `widgets-tutorial.qdoc:209`.
- **Risks:** Layout behavior may differ under modern style/font defaults.
- **Study notes:** Confirm this frame still reflects described step output.

### `sources/desktop/qtbase/src/widgets/doc/images/widgets-tutorial-toplevel.png`
- **Purpose:** Tutorial screenshot for top-level widget stage.
- **Key config/symbols:** PNG, `348x306`, RGBA.
- **Dependencies:** widgets tutorial.
- **Integration role:** `widgets-tutorial.qdoc:118`.
- **Risks:** If initial scaffold changed, this image can become misleading.
- **Study notes:** Keep consistent with first runnable example in tutorial text.

### `sources/desktop/qtbase/src/widgets/doc/images/widgets-tutorial-windowlayout.png`
- **Purpose:** Tutorial screenshot for window layout step.
- **Key config/symbols:** PNG, `386x146`, RGBA.
- **Dependencies:** widgets tutorial qdoc.
- **Integration role:** `widgets-tutorial.qdoc:168`.
- **Risks:** Short-height crop may hide controls if theme metrics change.
- **Study notes:** Check readability in generated HTML/PDF at default zoom.

---

**Cross-file research summary**
- These files are **documentation assets**, not executable source; no code symbols beyond QDoc `\image` / `\inlineimage` references.
- Primary dependency is the **Qt QDoc toolchain** and stable relative image paths under `src/widgets/doc/images`.
- Main maintenance risk is **visual drift** (styles/platform screenshots) and **naming collisions** among similarly named images (`treeview`, `stylesheet-treeview`, fusion variants).

