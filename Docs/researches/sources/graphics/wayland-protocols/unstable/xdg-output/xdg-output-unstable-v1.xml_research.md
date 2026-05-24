# Research: sources/graphics/wayland-protocols/unstable/xdg-output/xdg-output-unstable-v1.xml

Source group: `group-022237-9accfa892210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/unstable/xdg-output/README`

- **Purpose**: Minimal metadata file identifying the protocol area (`xdg_output protocol`) and maintainer.
- **Important symbols/configuration**: No protocol/schema content; only maintainer identity: Olivier Fourdan.
- **Dependencies**: Implicitly tied to the sibling XML spec file for actual protocol definition.
- **Integration role**: Acts as ownership/maintenance pointer in `wayland-protocols` unstable tree.
- **Risks**: No technical behavior defined here; main risk is stale maintainer metadata if ownership changes.
- **Study notes**: Treat as a provenance/contacts file, not as normative protocol documentation.

## `sources/graphics/wayland-protocols/unstable/xdg-output/xdg-output-unstable-v1.xml`

- **Purpose**: Defines unstable Wayland extension `xdg_output_unstable_v1` for desktop-oriented logical output geometry (position/size, naming/description), decoupling desktop semantics from core `wl_output`.
- **Important symbols/configuration**:
  - `zxdg_output_manager_v1` (v3): global factory; `get_xdg_output(wl_output)` creates `zxdg_output_v1`; `destroy` destructor.
  - `zxdg_output_v1` (v3): per-output logical metadata object; `destroy` destructor.
  - Key events:
    - `logical_position(x, y)`: output origin in global compositor space.
    - `logical_size(width, height)`: logical dimensions after scale/transform effects (includes fractional scaling and rotation implications).
    - `done` (deprecated since v3): replaced by `wl_output.done` for atomic update boundaries.
    - `name` (since v2, deprecated): replaced by `wl_output.name`.
    - `description` (since v2, deprecated): replaced by `wl_output.description`.
  - Version behavior:
    - For object version >=3, compositor should send `wl_output.done` after xdg properties, enabling atomic state updates.
- **Dependencies**:
  - Requires Wayland core objects/events, especially `wl_output` and its `mode`, `transform`, `scale`, `done`, `name`, `description`.
  - Used alongside higher-level client protocols (`xdg_shell` mentioned as preferred for most regular clients).
- **Integration role**:
  - Bridges compositor output internals and clients that need global-space geometry (explicitly calls out Xwayland-like needs).
  - Supports multi-output desktop layouts (contiguous/overlapping rectangular regions) with explicit logical coordinate model.
- **Risks**:
  - Marked **experimental/unstable**; backward-incompatible changes possible across protocol-versioned names.
  - Deprecation migration complexity: clients/compositors must handle both legacy xdg events and newer `wl_output.*` replacements.
  - Potential client bugs if they mis-handle atomicity (`done` vs `wl_output.done`) or assume physical mode == logical size.
- **Study notes**:
  - Focus on semantic difference between **physical mode** and **logical compositor space**.
  - Track version-gated behavior carefully (`since=2`, `deprecated-since=3`).
  - For protocol consumers, prioritize `wl_output` modern fields where specified, but keep compatibility with deprecated xdg events.

