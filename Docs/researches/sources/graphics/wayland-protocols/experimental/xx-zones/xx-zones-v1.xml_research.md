# Research: sources/graphics/wayland-protocols/experimental/xx-zones/xx-zones-v1.xml

Source group: `group-022183-1cc7c07228ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/experimental/xx-zones/README`

- **Purpose**: Minimal top-level marker for the experimental “Zones protocol” plus maintainer metadata.
- **Important symbols/configuration**: No protocol mechanics here; only maintainer identity (`Matthias Klumpp`).
- **Dependencies**: None directly; acts as companion metadata for the XML protocol spec.
- **Integration role**: Entry-point human reference for this protocol directory.
- **Risks**: README is intentionally sparse, so implementers must rely on the XML for normative behavior.
- **Study notes**: Treat this file as ownership/context only; all semantics are in `xx-zones-v1.xml`.

## FILE: `sources/graphics/wayland-protocols/experimental/xx-zones/xx-zones-v1.xml`

- **Purpose**: Defines experimental Wayland protocol `xx_zones_v1` for client-specific “zones” enabling explicit toplevel placement in a compositor-managed coordinate space.
- **Protocol stability**: Explicitly marked testing/experimental; backward-compatible changes may come with version bumps, incompatible changes require new major extension.
- **Core objects/symbols**:
- `xx_zone_manager_v1`: factory/entry object; creates `xx_zone_item_v1`, `xx_zone_v1`, and joins zones by handle.
- `xx_zone_item_v1`: wrapper around an `xdg_toplevel`; supports preferred position requests and reports actual position/frame extents/lifecycle.
- `xx_zone_v1`: zone object with size/handle/done lifecycle, membership management (`add_item`, `remove_item`), and membership events.
- `xx_zone_v1.error.invalid`: raised when adding to an invalid zone.
- **Key behavioral contracts**:
- Zone creation emits initial `size` + `handle` + `done`.
- Invalid zone is represented by negative size; invalid zones must not be used for arrangement.
- Zero width/height means infinite zone dimension.
- Positioning is preference-based: compositor may sanitize/clamp/reject based on policy.
- `set_position` must result in `position` or `position_failed`.
- Item lifecycle/inertness is explicit: underlying surface destroy triggers `closed`; later requests must be ignored.
- **Dependencies**:
- Wayland core object model and event/request semantics.
- `wl_output` for preferred output selection.
- `xdg_toplevel` as the wrapped window primitive.
- `wl_surface.commit` double-buffered state application for `set_position`, `add_item`, `remove_item`.
- **Integration role**:
- Extends xdg-shell workflows with shared coordinate-space placement across one or multiple cooperating clients (via exported zone handles).
- Gives compositors policy authority while still exposing enough state/events for client-side layout logic.
- **Risks and implementation pitfalls**:
- Event ordering requirements are strict (`frame_extents` then `position`, initial zone event sequence, `item_left` before `closed` in relevant cases).
- Double-buffered semantics can cause client confusion if commits are not synchronized with request intent.
- Policy freedom may cause cross-compositor behavior divergence; clients must handle denied/sanitized placement robustly.
- Handle-sharing across clients introduces coordination/security/predictability concerns if compositor policy is unclear.
- Invalid/infinite zone edge cases (negative/zero dimensions) need careful client guards.
- **Study notes**:
- Build a state machine per object (`zone_manager`, `zone`, `zone_item`) including inert transitions.
- Track all “must” statements for conformance tests, especially ordering and fallback behavior.
- Test matrix should include: invalid zone creation, cross-zone item moves, blocked association, no-zone `set_position`, user-driven movement updates, output changes resizing zones, and handle rejoin failure path (new handle emission).

