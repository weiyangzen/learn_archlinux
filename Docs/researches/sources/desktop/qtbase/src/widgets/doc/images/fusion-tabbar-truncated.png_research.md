# Research: sources/desktop/qtbase/src/widgets/doc/images/fusion-tabbar-truncated.png

Source group: `group-014760-f328deeda52b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-style.png`

- **Purpose**: Gallery screenshot for Qt Fusion style.
- **Important symbols/configuration**:
  - Referenced by qdoc: `widgets-and-layouts/gallery.qdoc` (`\image fusion-style.png`).
  - PNG metadata: `545x474`, RGB, non-interlaced, `69799 bytes`.
  - SHA-256: `b05ce80c7447ef913b65883e401f273840045097b2ea1703c674fecf36cc7596`.
- **Dependencies**: QDoc image resolver + docs build pipeline expecting this basename in `doc/images/`.
- **Integration role**: Visual asset for “Fusion Style” in Widgets & Layouts gallery docs.
- **Risks**:
  - Rename/move breaks qdoc render.
  - Large binary; diffs are opaque, review relies on visual/manual checks.
- **Study notes**: Treat as documentation fixture; verify rendered docs after any replacement.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-tabbar-truncated.png`

- **Purpose**: Inline doc screenshot of truncated `QTabBar`.
- **Important symbols/configuration**:
  - Referenced in `widgets/qtabbar.cpp` qdoc table via `\inlineimage {fusion-tabbar-truncated.png}`.
  - PNG metadata: `289x49`, RGB, `3581 bytes`.
  - SHA-256: `1686e0ab3d277738139f281869af1bb869ec5f36bacbb4c36d2506bab4406ff0`.
- **Dependencies**: QTabBar class docs + qdoc inlineimage handling.
- **Integration role**: Demonstrates truncated-tab appearance in API reference.
- **Risks**:
  - Missing file degrades API docs table.
  - Tiny dimensions: accidental rescale/compression artifacts are easy to miss.
- **Study notes**: Keep pair consistency with `fusion-tabbar.png` (same style/visual baseline).

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-tabbar.png`

- **Purpose**: Inline doc screenshot of normal `QTabBar`.
- **Important symbols/configuration**:
  - Referenced in `widgets/qtabbar.cpp` qdoc table via `\inlineimage {fusion-tabbar.png}`.
  - PNG metadata: `304x48`, RGB, `3115 bytes`.
  - SHA-256: `ba7ccbc27ccabb6ec585fabddaa07e5dcb044ccbe801a1a278c33fc938dbff41`.
- **Dependencies**: QTabBar docs generation.
- **Integration role**: Baseline tabbar visual companion to truncated variant.
- **Risks**: Same as above; if mismatched with truncated image, documentation comparison becomes misleading.
- **Study notes**: Verify both inline images render in one row/table after doc build.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-tableview.png`

- **Purpose**: Table screenshot used by both `QTableView` and `QTableWidget` docs.
- **Important symbols/configuration**:
  - Referenced in:
    - `widgets/itemviews/qtableview.cpp` (`\image fusion-tableview.png`)
    - `widgets/itemviews/qtablewidget.cpp` (`\image fusion-tableview.png`)
  - PNG metadata: `272x208`, RGBA, `9458 bytes`.
  - SHA-256: `26f073e4b1e04868c9200a1f6a3afeb009d3fe488c39424459d11cce32a223f8`.
- **Dependencies**: Two API doc pages share this asset.
- **Integration role**: Shared visual for model/view table concepts.
- **Risks**:
  - One asset change affects two classes’ docs.
  - Alpha channel (RGBA) can expose rendering differences in some doc themes/backgrounds.
- **Study notes**: Any replacement should be reviewed in both `QTableView` and `QTableWidget` outputs.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-tabwidget.png`

- **Purpose**: Fusion-style tab widget gallery/index screenshot.
- **Important symbols/configuration**:
  - Referenced by `doc/src/qtwidgets-index.qdoc` in style comparison table.
  - PNG metadata: `225x165`, RGBA, `6146 bytes`.
  - SHA-256: `673106c949f161fdaafa436d9a91ccd52247df7d8e92d8bac7f02a252a75a639`.
- **Dependencies**: QtWidgets module index page.
- **Integration role**: Side-by-side style comparison (Windows/macOS/Fusion).
- **Risks**:
  - Visual inconsistency across style trio if only Fusion image updates.
  - Alpha channel/theme interaction.
- **Study notes**: Keep framing/composition aligned with sibling tabwidget images for fair comparison.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-timeedit.png`

- **Purpose**: `QTimeEdit` editable-time control screenshot.
- **Important symbols/configuration**:
  - Referenced in `widgets/qdatetimeedit.cpp` (`\class QTimeEdit` block).
  - PNG metadata: `134x41`, RGBA, `1793 bytes`.
  - SHA-256: `73c1281c513b134d1fa3e49fe39340aeece9a42307a164fd19d16006c0fa8a60`.
- **Dependencies**: QTimeEdit API doc page.
- **Integration role**: Small visual cue for widget appearance.
- **Risks**:
  - Very small asset; readability can regress quickly with compression/rescaling.
- **Study notes**: Validate legibility in generated HTML/PDF at target zoom.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-treeview.png`

- **Purpose**: Tree view screenshot used in multiple high-level docs.
- **Important symbols/configuration**:
  - Referenced in:
    - `doc/src/qtwidgets-index.qdoc`
    - `doc/src/widgets-and-layouts/widgets.qdoc`
  - PNG metadata: `471x287`, RGBA, `53684 bytes`.
  - SHA-256: `294167db153e5caefb7141b4b3251b65b7b74c050a929a7a59ff80d136c6f84e`.
- **Dependencies**: Module index + Widgets & Layouts docs.
- **Integration role**: Representative model/view tree example reused across docs.
- **Risks**:
  - One file impacts multiple pages.
  - Larger binary increases repo/doc artifact churn.
- **Study notes**: Check both pages after updates; captions/context differ though image is shared.

---

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/graphicseffect-blur.png`

- **Purpose**: Blur-effect result image for `QGraphicsEffect` docs.
- **Important symbols/configuration**:
  - Referenced in `widgets/effects/qgraphicseffect.cpp` twice:
    - Overview effects table.
    - `QGraphicsBlurEffect` class section.
  - PNG metadata: `320x195`, RGB, `58586 bytes`.
  - SHA-256: `5f54fb9255a334e9081f28e2dae85eb2f19f04a7c980fd9a9b664f3100a14377`.
- **Dependencies**: Shared by both conceptual and class-level graphics-effect documentation.
- **Integration role**: Canonical blur example reused in two documentation contexts.
- **Risks**:
  - Asset mismatch can desync overview vs class-specific explanation.
  - Medium-large binary; no textual diff visibility.
- **Study notes**: If regenerated, ensure it still matches neighboring `graphicseffect-*` examples stylistically.

