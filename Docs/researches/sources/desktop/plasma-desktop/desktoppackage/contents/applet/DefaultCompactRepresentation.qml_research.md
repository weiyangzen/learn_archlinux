# Research: sources/desktop/plasma-desktop/desktoppackage/contents/applet/DefaultCompactRepresentation.qml

Source group: `group-011783-086b34bcdfed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/applet/AppletError.qml`

**Purpose**
- Renders a fallback/error UI for a plasmoid, adapting layout for desktop vs panel form factors and offering copy/view-details actions.

**Important symbols / configuration**
- `PlasmoidItem root` with `errorInformation` input.
- `LayoutType` enum: `HorizontalPanel`, `VerticalPanel`, `Desktop`, `DesktopCompact`.
- `layoutForm` computed from `fullRepresentationItem` size and `Plasmoid.formFactor`.
- `fullRepresentation: GridLayout` defines sizing (`Layout.minimum/preferred/maximum*`) and flow switching.
- `copyButton` copies full error text via `TextArea.selectAll/copy/deselect`.
- `compactContentLoader` creates a `QQC2.ApplicationWindow` dialog for details when space is constrained.
- `fullContentView` + `PC3.TextArea` shows full joined errors (`errors.join("\n\n")`).

**Dependencies**
- Qt Quick + Layouts + Window + QQC2.
- KDE UI stack: `PlasmaCore`, `PC3`, `Kirigami`, `org.kde.plasma.plasmoid`.
- i18n via `i18ndc`.

**Integration role**
- Acts as the applet-side error presentation component used when the main representation cannot operate normally.
- Reuses common Plasma sizing/style conventions so behavior matches panel/systray popup ergonomics.

**Risks / edge cases**
- Multiple sizing branches can produce hard-to-debug clipping in unusual geometry transitions.
- Existing “binding loop” workaround (`implicitWidth: 0`) indicates fragile TextArea sizing behavior.
- Dialog toggling state (`checked: dialog.visible`) may desync under external window-manager close events.
- Fallback text `"No error information."` appears in several places; if `errorInformation` shape changes, user messaging may be inconsistent.

**Study notes**
- Trace producer/shape of `errorInformation` to confirm expected keys (`compactError`, `errors`).
- Verify accessibility behavior in compact panel mode (icon-only buttons + tooltip reliance).
- Compare with other Plasma error surfaces for consistency of copy/export behavior.

---

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/applet/CompactApplet.qml`

**Purpose**
- Container/controller for compact plasmoid representation and popup full representation, including tooltip, focus/accessibility, popup positioning, and panel separator rendering.

**Important symbols / configuration**
- Root `PlasmaCore.ToolTipArea` with tooltip text sourced from `plasmoidItem`.
- `compactRepresentation`/`fullRepresentation` reparented on change into `compactRepresentationParent` and `appletParent`.
- `expandedItem` (`KSvg.FrameSvgItem`) draws active-tab background behind expanded applet with animated opacity.
- `PlasmaCore.AppletPopup dialog` handles popup direction, margin policy, border strategy, floating mode, background hints, and visibility binding to `plasmoidItem.expanded`.
- `onVisibleChanged` stores/restores `Plasmoid.status` and calls `dialog.requestActivate()` (noted runtime limitation in comment).
- `separator` (`KSvg.SvgItem`) plus `State`s adjusts 1px divider and extra dimensions per panel edge.
- `expandedSync` timer syncs `plasmoidItem.expanded` from dialog visibility after close.

**Dependencies**
- Qt Quick, Layouts, Window.
- KDE libs: `PlasmaCore`, `KSvg`, `Kirigami`, `kquickcontrolsaddons` (`MouseEventListener`), `org.kde.plasma.plasmoid`.

**Integration role**
- Core bridge between panel-hosted compact icon/button and full popup UI, likely shared across many applets.
- Encodes panel-edge behavior (top/left/right/bottom/floating), accessibility activation, and keyboard escape handling.

**Risks / edge cases**
- Reparenting representations dynamically can break local assumptions in child components.
- Visibility/expanded synchronization (`expandedSync` timer) is race-prone around rapid open/close or external close paths.
- `requestActivate()` known to fail for `Qt::WindowActive`; focus behavior may depend on WM.
- Separator margin/extra size adjustments are geometry-sensitive and may regress with theme/padding changes.
- Focus-chain traversal in `compactRepresentationParent.onActiveFocusChanged` assumes valid focus chain continuity.

**Study notes**
- Follow `plasmoidItem.expanded` lifecycle across other files to understand authoritative state owner.
- Validate popup close behavior for configure/context menu actions (connections already special-cased).
- Check RTL and floating-panel behavior in runtime screenshots/tests.

---

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/applet/DefaultCompactRepresentation.qml`

**Purpose**
- Default compact visual/interaction for applets: icon button with click/keyboard activation, drag-hover expansion support, and optional badge overlay.

**Important symbols / configuration**
- Root `Kirigami.Icon` with dynamic minimum size based on `Plasmoid.formFactor`.
- `source: Plasmoid.icon || "plasma"` fallback icon.
- Keyboard activation handler triggers `Plasmoid.activated()` and explicitly accepts event (comment references BUG 481393).
- `MouseArea` toggles expansion; middle-click triggers `Plasmoid.secondaryActivated()`.
- Drag-hover expansion path: `Loader` + `DropArea` + `Timer(interval: 250)` sets expanded true when hovered.
- Badge rendering: `badgeLoader` active when `plasmoidItem.badgeText.length != 0`, using `WorkspaceComponents.BadgeOverlay`, with state to center oversized badge.

**Dependencies**
- Qt Quick + Layouts.
- KDE: `PlasmaCore`, `org.kde.plasma.plasmoid`, `WorkspaceComponents`, `Kirigami`.

**Integration role**
- Serves as reusable fallback compact representation when applet does not provide a custom one.
- Provides standardized input semantics (click/keyboard/middle-click/drag-hover) and badge visuals.

**Risks / edge cases**
- Expansion toggle uses `wasExpanded` captured on press; unusual input sequences may create unintuitive toggles.
- Drag-hover auto-expand timing may conflict with applets expecting different delay behavior.
- Badge width state handles only one overflow case (horizontal centering); extreme text may still overlap.
- Accessibility text depends on `Plasmoid.title` and tooltip subtext presence.

**Study notes**
- Confirm how `expandedOnDragHover` is set by different applets and whether delay is configurable elsewhere.
- Review badge text length/localization constraints to avoid clipping in small panel sizes.
- Compare with custom compact representations for consistency in keyboard and middle-click behavior.

