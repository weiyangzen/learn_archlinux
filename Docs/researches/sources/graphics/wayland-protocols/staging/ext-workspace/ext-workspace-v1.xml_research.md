# Research: sources/graphics/wayland-protocols/staging/ext-workspace/ext-workspace-v1.xml

Source group: `group-022205-3f144fbed959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/ext-workspace/README`

- **Purpose**
  - Minimal metadata file identifying this as the *Workspace protocol* and listing maintainers.
- **Important symbols/configuration**
  - No protocol symbols or configuration values; only maintainer contacts:
    - Ilia Bozhinov
    - Victoria Brekenfeld
- **Dependencies**
  - None declared in this file.
- **Integration role**
  - Acts as ownership/context pointer for the staging protocol directory.
- **Risks**
  - Very sparse documentation; implementers must rely on the XML spec for behavior/details.
- **Study notes**
  - Treat this as provenance/maintenance info, not technical reference.

## FILE: `sources/graphics/wayland-protocols/staging/ext-workspace/ext-workspace-v1.xml`

- **Purpose**
  - Defines Wayland staging protocol `ext_workspace_v1` for listing workspace groups/workspaces and requesting operations (activate, deactivate, assign, create, remove), primarily for taskbars/docks/workspace UIs.
- **Important symbols/configuration**
  - **Interfaces**
    - `ext_workspace_manager_v1`: top-level object; emits `workspace_group`, `workspace`, `done`, `finished`; accepts `commit`, `stop`.
    - `ext_workspace_group_handle_v1`: group bound to outputs; emits `capabilities`, `output_enter/leave`, `workspace_enter/leave`, `removed`; accepts `create_workspace`, `destroy`.
    - `ext_workspace_handle_v1`: individual workspace; emits `id`, `name`, `coordinates`, `state`, `capabilities`, `removed`; accepts `activate`, `deactivate`, `assign`, `remove`, `destroy`.
  - **Bitfields/enums**
    - Group capability: `create_workspace`.
    - Workspace state bits: `active`, `urgent`, `hidden`.
    - Workspace capability bits: `activate`, `deactivate`, `remove`, `assign`.
  - **Protocol semantics**
    - Client-side atomic request batching via manager `commit`.
    - Server-side atomic update boundary via manager `done`.
    - Lifecycle termination via `removed` on handles and `finished` on manager.
- **Dependencies**
  - Wayland core object model/event-request semantics.
  - Explicit `wl_output` dependency in `output_enter/leave`.
  - Cross-interface references between manager/group/workspace handles.
- **Integration role**
  - Provides compositor-to-client workspace topology/state feed plus optional control surface.
  - Enables UI components to adapt behavior to advertised capabilities rather than assuming mutability.
  - Supports multi-output and per-group workspace models, including reassignment and optional N-dimensional coordinates.
- **Risks**
  - **Capability mismatch handling**: unsupported requests are ignored, so clients must gate UI/actions on capability events.
  - **Atomicity mistakes**: missing client `commit` or incorrect handling of server `done` can cause transient inconsistent UI.
  - **Lifecycle hazards**: using inert objects after `removed`/`finished` can trigger protocol errors or invalid-object behavior.
  - **Identity assumptions**: `name` is unstable/non-unique; only optional `id` may be suitable for persistence.
  - **Geometry over-interpretation**: coordinates may be absent, empty, sparse, or non-geometric in intent.
- **Study notes**
  - Build a state machine keyed by object lifecycle (`created` -> updates -> `removed`/`finished`).
  - Distinguish clearly:
    - *Client transaction boundary*: `commit`.
    - *Server update boundary*: `done`.
  - Persist preferences only when `id` exists; treat id-less workspaces as temporary.
  - Handle dynamic rebinding cases (`output_enter` may arrive for already-assigned outputs when new `wl_output` objects are bound).

