# Research: sources/graphics/wayland-protocols/staging/ext-foreign-toplevel-list/ext-foreign-toplevel-list-v1.xml

Source group: `group-022199-5df66163f8fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland-protocols/staging/ext-foreign-toplevel-list/README`
**Purpose**
- Minimal protocol README stub naming the protocol (`Foreign toplevel list protocol`) and maintainer contact.

**Important symbols/configuration**
- No technical symbols or wire details here.
- Maintainer metadata:
  - `i509VCB <mail@i509.me> (@i509VCB)`

**Dependencies**
- Implicitly depends on the XML protocol spec in the same directory for actual behavior.

**Integration role**
- Repository index/ownership pointer for this staging protocol.
- Useful for maintainership, patch routing, and provenance, not implementation.

**Risks**
- Very sparse; no usage guidance, versioning notes, or security expectations in this file itself.
- Readers must consult the XML to avoid wrong assumptions.

**Study notes**
- Treat this as metadata only; all normative behavior is in `ext-foreign-toplevel-list-v1.xml`.


### `sources/graphics/wayland-protocols/staging/ext-foreign-toplevel-list/ext-foreign-toplevel-list-v1.xml`
**Purpose**
- Defines a **staging Wayland protocol** to enumerate mapped toplevel windows (including possible foreign/XWayland windows) via object handles.
- Intentionally minimal: discovery + basic metadata (`identifier`, `title`, `app_id`), with richer functionality expected in extension protocols.

**Important symbols/configuration**
- Protocol/global: `ext_foreign_toplevel_list_v1` (version `1`)
  - Events:
    - `toplevel(new_id ext_foreign_toplevel_handle_v1)`: announces each mapped toplevel.
    - `finished`: compositor will send no more `toplevel` events.
  - Requests:
    - `stop`: async stop; client must wait for `finished`.
    - `destroy` (destructor): destroy manager object (recommended after stop/finished flow).
- Handle object: `ext_foreign_toplevel_handle_v1` (version `1`)
  - Request:
    - `destroy` (destructor): release handle; discouraged unless cleanup/closed/not needed.
  - Events:
    - `identifier(string)`: stable per mapped toplevel lifetime; only on creation; <=32 printable ASCII, non-empty, non-reused.
    - `title(string)`, `app_id(string)`: property updates.
    - `done`: atomic boundary for applying pending state.
    - `closed`: terminal event; only destructor requests remain valid.
- Stability status:
  - Marked **testing/staging**; backward-compatible additions may bump interface version; incompatible changes require new major extension.

**Dependencies**
- Wayland object/event/request model and async semantics.
- Conceptual dependency on `xdg_toplevel`-like roles (and optionally XWayland surfaces).
- Designed to be extended by other protocols attaching behavior to `ext_foreign_toplevel_handle_v1`.

**Integration role**
- Base discovery layer for privileged/system tools (task switchers, automation, capture/control extensions) that need to reference windows across client boundaries.
- Provides stable per-mapping identifiers to correlate handles across processes/instances.

**Risks**
- Security/policy exposure: compositor decides whether all clients or only special clients can access; broad exposure leaks window metadata.
- Lifecycle race pitfalls:
  - `stop` is async; events may still arrive before `finished`.
  - Misordered teardown can leak objects or break extension protocols.
- Identifier handling:
  - Must not be reused after unmap; violations create cross-process ambiguity/races.
- Client correctness:
  - Applying `title/app_id` before `done` breaks atomicity guarantees.
  - Sending non-destructor requests after `closed` is invalid (must be ignored by server).

**Study notes**
- Client implementation pattern:
  1. Bind `ext_foreign_toplevel_list_v1`.
  2. Consume initial `toplevel` + handle property events.
  3. Apply updates only on handle `done`.
  4. On shutdown: `stop` -> wait `finished` -> destroy handles -> destroy list object.
- Extension design should honor handle lifetime and require extension destructors before handle destruction.
- Since this is staging, track protocol revisions before relying on long-term ABI/API behavior.

