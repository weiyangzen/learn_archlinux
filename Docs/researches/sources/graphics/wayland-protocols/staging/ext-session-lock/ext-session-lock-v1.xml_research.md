# Research: sources/graphics/wayland-protocols/staging/ext-session-lock/ext-session-lock-v1.xml

Source group: `group-022203-8566d724b4b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/staging/ext-session-lock/README`

- **Purpose**: Minimal index/ownership marker for the staging protocol extension.
- **Important symbols/configuration**: Declares protocol name (“ext session lock protocol”) and maintainer contact (`Isaac Freund`).
- **Dependencies**: None in-file; points readers to the XML spec for behavior.
- **Integration role**: Entry metadata in `wayland-protocols/staging`; signals this is maintained but still in testing/staging lifecycle.
- **Risks**: README has no behavioral guarantees, so implementers must not rely on it for semantics.
- **Study notes**: Treat this file as provenance only; all protocol/state rules are in `ext-session-lock-v1.xml`.

## `sources/graphics/wayland-protocols/staging/ext-session-lock/ext-session-lock-v1.xml`

- **Purpose**: Defines `ext_session_lock_v1` for secure session locking where a privileged client renders lock UI and controls unlock timing.
- **Important symbols/configuration**:
- `ext_session_lock_manager_v1`: entry point; `lock` creates `ext_session_lock_v1`; `destroy` only drops manager object.
- `ext_session_lock_v1`: lock lifecycle object with `locked` / `finished` events; `get_lock_surface`; `destroy`; `unlock_and_destroy`.
- `ext_session_lock_surface_v1`: per-output lock surface role with `configure`/`ack_configure` handshake and strict size matching.
- Error enums enforce state correctness:
- Lock object errors: `invalid_destroy`, `invalid_unlock`, `role`, `duplicate_output`, `already_constructed`.
- Surface errors: `commit_before_first_ack`, `null_buffer`, `dimensions_mismatch`, `invalid_serial`.
- **Dependencies**:
- Core Wayland objects: `wl_surface`, `wl_output`, plus `wl_display.sync` guidance for reliable unlock delivery before client exit.
- Wayland async/event ordering semantics are central (configure serial consumption, commit ordering).
- **Integration role**:
- Sits in `staging/`, version `1`, with explicit unstable-policy language (compatible additions via version bump; incompatible changes require new major extension).
- Security-critical compositor/client contract:
- Compositor must hide normal content before sending `locked`.
- Client should immediately create lock surfaces for all outputs.
- Client performs authentication; compositor policy decides who may bind/use protocol and recovery behavior.
- **Risks**:
- Permanent lock risk if lock client dies while locked (explicitly allowed by protocol).
- Race-condition risk around suspend/unlock timing if `locked` semantics are implemented incorrectly.
- Protocol-error termination risks from wrong lifecycle calls (`destroy` vs `unlock_and_destroy`) or invalid configure/commit flow.
- UX/security gaps are compositor-policy-dependent (focus handling, fallback rendering, recovery path).
- **Study notes**:
- Model it as a strict state machine:
- `lock` -> (`locked` or `finished`), then only valid destructor path per state.
- Surface path: bind -> first `configure` -> `ack_configure` -> non-null commit at exact configured size.
- Test cases should include:
- multi-output surface creation/removal,
- duplicate output protection,
- late/invalid ack serials,
- client exit right after unlock with/without `wl_display.sync`,
- compositor fallback when lock surface destroyed on active output.

