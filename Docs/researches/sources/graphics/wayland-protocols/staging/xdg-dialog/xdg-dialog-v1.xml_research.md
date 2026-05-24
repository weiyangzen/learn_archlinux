# Research: sources/graphics/wayland-protocols/staging/xdg-dialog/xdg-dialog-v1.xml

Source group: `group-022214-facbf368a72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/xdg-dialog/README`

### Purpose
Identifies the protocol topic (“Dialog windows”) and current maintainers for the staging `xdg-dialog` extension.

### Important symbols/configuration
- No protocol symbols or config values are defined here.
- Maintainers listed:
  - Carlos Garnacho
  - Jonas Ådahl

### Dependencies
- Indirectly depends on Wayland protocol governance/maintenance process; technical details are in the XML file, not here.

### Integration role
Acts as lightweight metadata for contributors/reviewers: ownership and contact points for protocol evolution.

### Risks
- Minimal technical risk in this file itself.
- Operational risk: if maintainer info becomes stale, contributor routing/review latency may suffer.

### Study notes
- Use this file for ownership context only.
- Pair immediately with `xdg-dialog-v1.xml` for actual behavior and API semantics.


## FILE: `sources/graphics/wayland-protocols/staging/xdg-dialog/xdg-dialog-v1.xml`

### Purpose
Defines staging Wayland protocol `xdg_dialog_v1` for marking an `xdg_toplevel` as a dialog relative to a parent toplevel, and optionally hinting modal behavior.

### Important symbols/configuration
- Protocol: `xdg_dialog_v1`
- Global manager interface: `xdg_wm_dialog_v1` (version 1)
  - `destroy` (destructor)
  - `get_xdg_dialog(id, toplevel)` creates `xdg_dialog_v1` for one `xdg_toplevel`
  - Error enum `already_used=0` if a toplevel is bound more than once
- Per-toplevel ancillary interface: `xdg_dialog_v1` (version 1)
  - `destroy` (destructor)
  - `set_modal`
  - `unset_modal`
- Semantics:
  - Dialog relation is meaningful only with parented toplevels (`xdg_toplevel.set_parent`)
  - If the related `xdg_toplevel` is destroyed, `xdg_dialog_v1` becomes inert

### Dependencies
- Requires core Wayland protocol mechanics (globals, objects, requests, destructors, protocol errors).
- Depends on `xdg_toplevel` from xdg-shell and its parent relationship (`set_parent`).

### Integration role
- Client side: attaches dialog intent metadata to secondary windows.
- Compositor side: may use hints to affect placement/presentation/interaction policy.
- This is advisory: compositor behavior is intentionally policy-flexible, especially for modal event handling.

### Risks
- Staging status warning: protocol is in testing; behavior/contracts can evolve with versioning.
- Hint-only model: clients cannot rely on strict compositor enforcement of modality.
- Responsibility split: clients must still implement parent-event filtering logic for modal UX.
- Cross-compositor variability likely (event delivery and visual treatment may differ).

### Study notes
- Expected lifecycle:
  1. Bind `xdg_wm_dialog_v1` global.
  2. For each `xdg_toplevel`, call `get_xdg_dialog` at most once.
  3. Optionally toggle modal hint via `set_modal`/`unset_modal`.
  4. Destroy ancillary object when no longer needed; compositor should unapply effects.
- Key invariant to remember: one `xdg_dialog_v1` per `xdg_toplevel` (enforced via `already_used`).

