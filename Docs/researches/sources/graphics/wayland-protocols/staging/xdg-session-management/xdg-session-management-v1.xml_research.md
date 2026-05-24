# Research: sources/graphics/wayland-protocols/staging/xdg-session-management/xdg-session-management-v1.xml

Source group: `group-022215-41183286ea9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/xdg-session-management/README`

**Purpose**
- Minimal metadata for the staging protocol: names it as `xdg session management protocol` and lists maintainers.

**Important symbols/configuration**
- No protocol symbols or config in this file.
- Maintainers listed: Jonas Ådahl, Mike Blumenkrantz.

**Dependencies**
- None declared here.

**Integration role**
- Acts as ownership/contact pointer for the adjacent XML protocol spec.

**Risks**
- Very sparse; no usage guidance or versioning notes in README itself, so implementers must rely on the XML spec.

**Study notes**
- Treat this as administrative context only; technical behavior is entirely in `xdg-session-management-v1.xml`.


## FILE: `sources/graphics/wayland-protocols/staging/xdg-session-management/xdg-session-management-v1.xml`

**Purpose**
- Defines Wayland staging protocol `xdg_session_management_v1` for persisting/restoring app toplevel window-management state across app/compositor restarts.
- Supports creating new sessions, restoring existing sessions, and per-toplevel tracking via stable names.

**Important symbols/configuration**
- Interfaces:
- `xdg_session_manager_v1`: entrypoint; `get_session(reason, session_id)` and `destroy`.
- `xdg_session_v1`: lifecycle and membership; `destroy`, `remove`, `add_toplevel`, `restore_toplevel`, `remove_toplevel`; events `created`, `restored`, `replaced`.
- `xdg_toplevel_session_v1`: per-window handle; `destroy`, `rename`; event `restored`.
- Enums:
- Manager errors: `in_use`, `invalid_session_id`, `invalid_reason`.
- Session errors: `name_in_use`, `already_mapped`, `invalid_name`, `already_added`.
- Restore reasons: `launch`, `recover`, `session_restore`.
- Behavioral constraints:
- `session_id` and toplevel `name` must be UTF-8 and effectively bounded by Wayland message size (~4KB).
- `restore_toplevel` must happen before first commit on the underlying `wl_surface` or `already_mapped`.
- Session/toplevel objects can become inert after `replaced` or session destruction/removal.

**Dependencies**
- Depends on `xdg_toplevel` (from xdg-shell ecosystem) and commit/configure sequencing on associated `wl_surface`.
- Uses Wayland object model semantics: `new_id`, destructor requests, protocol errors, event-driven state transitions.

**Integration role**
- Sits between client app lifecycle and compositor persistence policy.
- Gives compositor freedom on storage depth/retention while giving clients a tokenized session ID + named toplevel mapping contract.
- Explicitly a **staging** protocol: compatibility can still evolve with interface versioning.

**Risks**
- State restoration is best-effort/partial; clients must handle missing sessions and partial toplevel recovery.
- Session takeover semantics: another client can replace active management; existing objects then become inert (`replaced`).
- Strict ordering and uniqueness rules can trigger hard protocol errors if client bookkeeping is weak.
- Cache eviction/lifetime are compositor-defined, so behavior varies across compositors.

**Study notes**
- Track the object graph and inert-state transitions carefully: manager -> session -> toplevel-session.
- Build a request/event timeline for both paths:
- New session path (`created`) vs restored path (`restored`).
- `add_toplevel` path (never emits toplevel `restored`) vs `restore_toplevel` path (may emit it).
- For implementation review, focus tests on protocol-error edges: duplicate names, duplicate toplevel add, invalid UTF-8, late restore after map, and replacement by another client.

