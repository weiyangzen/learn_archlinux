# Research: sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/ui/config/ConfigAppearance.qml

Source group: `group-012477-bd81dc99126e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ConfigAppearance.qml`
**Purpose**
- Wraps the System Monitor face “appearance” configuration UI inside a `KCM.SimpleKCM` page and bridges config-change signaling/saving to the host plasmoid.

**Important symbols / configuration**
- `signal configurationChanged`: re-emits child UI changes upward.
- `function saveConfig()`: calls `configUi.saveConfig()` then `Plasmoid.faceController.reloadConfig()`.
- `readonly property Item configUi`: `Plasmoid.workaroundController(root).appearanceConfigUi` (explicit workaround path for bug 424458).
- Placeholder `Item contents`:
  - mirrors `configUi` implicit size (`implicitWidth/implicitHeight`)
  - reparents via `children: root.configUi`
  - binds `configUi.width` to `contents.width`.
- `Connections` listens for `configUi.configurationChanged` and forwards it.

**Dependencies**
- `QtQuick`
- `org.kde.kcmutils` (`KCM.SimpleKCM`)
- `org.kde.plasma.plasmoid` (`Plasmoid.faceController`, `Plasmoid.workaroundController`)

**Integration role**
- Adapter layer between plasmoid face controller-provided QML config UI and KCM page lifecycle/layout expectations.

**Risks**
- Assumes `configUi` exists and has `saveConfig` + `configurationChanged`; missing/late object can break bindings/connections.
- Manual width binding only; height behavior relies on implicit sizing, which may fail for dynamic content.
- Special workaround path suggests fragile controller reuse behavior.

**Study notes**
- Key behavioral difference vs sibling files: only this one reloads face controller after save and uses workaround controller API.

---

## `ConfigSensors.qml`
**Purpose**
- Hosts sensor-selection/configuration UI in a `KCM.SimpleKCM` wrapper and forwards change/save operations.

**Important symbols / configuration**
- `signal configurationChanged`.
- `saveConfig()` only calls `configUi.saveConfig();` (no explicit reload call).
- `configUi`: `Plasmoid.faceController.sensorsConfigUi`.
- Same placeholder `contents` pattern for reparenting and width binding.
- Same `Connections` forwarding child `configurationChanged`.

**Dependencies**
- `QtQuick`
- `org.kde.kcmutils`
- `org.kde.plasma.plasmoid` (`faceController.sensorsConfigUi`)

**Integration role**
- Thin bridge so controller-provided sensor config UI can live inside `SimpleKCM` without overriding `contentItem`.

**Risks**
- Same contract risk: expects `configUi` API/signal shape.
- No explicit `reloadConfig()` after save; correctness depends on controller internals reacting automatically.

**Study notes**
- Structurally near-identical to `FaceDetails.qml`; likely intentional template pattern for different config surfaces.

---

## `FaceDetails.qml`
**Purpose**
- Embeds “face details” configuration UI into KCM container and relays save/change events.

**Important symbols / configuration**
- `signal configurationChanged`.
- `saveConfig()` delegates to `configUi.saveConfig();`.
- `configUi`: `Plasmoid.faceController.faceConfigUi`.
- Uses same `contents` reparenting workaround (implicit sizing + width binding).
- `Connections` forwards child `configurationChanged` signal.

**Dependencies**
- `QtQuick`
- `org.kde.kcmutils`
- `org.kde.plasma.plasmoid` (`faceController.faceConfigUi`)

**Integration role**
- Standard wrapper entry for face-specific config page in the applet’s configuration stack.

**Risks**
- Tight coupling to face controller-provided item contract.
- Reparenting-based layout workaround can be brittle if child UI assumes different parent/anchors behavior.

**Study notes**
- Compare with `ConfigAppearance.qml` when debugging post-save refresh issues; this file does not trigger `reloadConfig()`.

