# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-drag/xdg-toplevel-drag-v1.xml

Source group: `group-014079-651e88cf3bf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-drag/REUSE.toml`

**Purpose**
- Declares REUSE licensing metadata for this protocol subtree.
- Maps SPDX attribution/license to the protocol XML file for compliance automation.

**Important symbols / configuration**
- `version = 1`: REUSE spec format version.
- `[[annotations]]` with:
  - `path = "xdg-toplevel-drag-v1.xml"`
  - `precedence = "closest"` (this annotation should win for the nearest matching file)
  - `SPDX-FileCopyrightText = "Copyright 2023 David Redondo"`
  - `SPDX-License-Identifier = "MIT"`

**Dependencies**
- Depends on REUSE/SPDX tooling conventions in the repo/toolchain.
- Tightly coupled to the presence/path of `xdg-toplevel-drag-v1.xml`.

**Integration role**
- Compliance layer for imported Wayland protocol definition under Qt’s `3rdparty` tree.
- Ensures downstream packaging/auditing can attribute and license this file correctly.

**Risks**
- Path drift risk: renaming/moving XML without updating `path` breaks metadata coverage.
- Precedence misunderstanding could cause conflicting annotations if broader REUSE files exist.

**Study notes**
- Verify whether sibling protocol files use similar per-file annotations for consistency.
- If protocol version files multiply, check whether this file should expand to glob patterns or additional entries.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-drag/xdg-toplevel-drag-v1.xml`

**Purpose**
- Defines Wayland extension protocol `xdg_toplevel_drag_v1` for dragging and moving a toplevel window during DnD.
- Enables detachable/dockable window UX (e.g., tear-off tabs/panels) while reusing standard DnD flow.

**Important symbols / configuration**
- Protocol name: `xdg_toplevel_drag_v1`.
- Interfaces:
  - `xdg_toplevel_drag_manager_v1` (factory/manager, `version="1"`).
  - `xdg_toplevel_drag_v1` (per-drag object controlling toplevel attachment).
- Manager requests:
  - `destroy` (destructor).
  - `get_xdg_toplevel_drag(id, data_source)` creates drag helper bound to `wl_data_source`.
- Manager error enum:
  - `invalid_source` (`0`): source already used improperly / already used for toplevel drag semantics.
- Drag object requests:
  - `destroy` (only after drag end; else `ongoing_drag`).
  - `attach(toplevel, x_offset, y_offset)` to move window with cursor.
- Drag object error enum:
  - `toplevel_attached` (`0`): active-role toplevel already attached.
  - `ongoing_drag` (`1`): object destroyed before drag completion.
- Stability note in spec: explicitly “testing phase”; compatible changes via version bump, incompatible via new major extension.

**Dependencies**
- Core Wayland DnD stack: `wl_data_source`, `wl_data_device.start_drag`, DnD end/cancel events.
- XDG shell objects: `xdg_toplevel` role/lifecycle.
- Compositor behavior: interprets attach hints (`x_offset`, `y_offset`) and handles move semantics like `xdg_toplevel.move`.

**Integration role**
- Sits between client DnD logic and compositor window-move control.
- Lets client attach newly created or existing toplevels to an in-flight drag operation.
- Works with existing docking/undocking policy implemented by client-side DnD target logic.

**Risks**
- Lifecycle hazards:
  - Spec says destroying `data_source` while a toplevel is attached is undefined.
  - Destroy timing is strict; early destroy triggers protocol error.
- State-machine complexity:
  - Attach/remap/unmap transitions can auto-detach and require reattach.
  - Calling `attach` with an already active attached toplevel raises error.
- Protocol maturity risk:
  - “Testing phase” indicates potential API evolution; consumers must handle versioning cautiously.
- Interop ambiguity:
  - Offset is a compositor hint, not guaranteed exact positioning behavior across compositors.

**Study notes**
- Model this as a strict finite state flow: create source -> create `xdg_toplevel_drag_v1` -> start drag -> attach/detach windows -> wait for drop/cancel -> destroy.
- Audit client implementations for undefined behavior around source/toplevel teardown ordering.
- Track compositor support/version negotiation before relying on production-critical docking UX.

