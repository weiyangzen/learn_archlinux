# Research: sources/graphics/wayland-protocols/staging/ext-data-control/ext-data-control-v1.xml

Source group: `group-022198-fe451334b33a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland-protocols/staging/ext-data-control/README`
- **Purpose**: Minimal protocol landing note naming this as the `data-control` protocol area.
- **Important symbols/configuration**: Only maintainer metadata is present: `Neal Gompa <neal@gompa.dev> (@Conan_Kudo)`.
- **Dependencies**: No technical dependencies documented here.
- **Integration role**: Acts as ownership/maintenance pointer for the staging protocol directory.
- **Risks**: Sparse documentation; implementers must rely on XML spec for behavior and lifecycle rules.
- **Study notes**: Treat as a maintainer index, not as normative protocol documentation.

### `sources/graphics/wayland-protocols/staging/ext-data-control/ext-data-control-v1.xml`
- **Purpose**: Defines Wayland staging protocol `ext_data_control_v1` for privileged clients to control seat clipboard state, including regular selection and primary selection, and clipboard-manager-like behavior.
- **Important symbols/configuration**:
  - Global interface: `ext_data_control_manager_v1` (`create_data_source`, `get_data_device`, `destroy`).
  - Per-seat control: `ext_data_control_device_v1` with setters (`set_selection`, `set_primary_selection`), lifecycle (`destroy`, `finished`), and state events (`data_offer`, `selection`, `primary_selection`).
  - Source side: `ext_data_control_source_v1` (`offer`, `send`, `cancelled`, `destroy`), error `invalid_offer`.
  - Offer/receiver side: `ext_data_control_offer_v1` (`offer` event, `receive`, `destroy`).
  - Error contract: `ext_data_control_device_v1.error.used_source` forbids reusing a source object across multiple set requests.
  - Versioning/stability note: staging/testing protocol; compatible changes may land with version bumps, incompatible changes require new major extension.
- **Dependencies**:
  - Wayland core object model and request/event semantics.
  - `wl_seat` binding for per-seat device acquisition.
  - Unix FD passing for data transfer (`fd` args in `send`/`receive`).
  - MIME type strings as transfer format descriptors.
- **Integration role**:
  - Compositor exposes manager; privileged client binds and manages clipboard/primary selection per seat.
  - Protocol mediates source-offer lifecycle and direct data transfer between source and receiver via pipes/FDs.
  - Complements compositor selection handling by allowing external clipboard managers/controllers.
- **Risks**:
  - **Lifecycle misuse**: reusing sources or calling `offer` after setting selection triggers protocol errors.
  - **Resource leaks**: clients must destroy obsolete offers/sources and close FDs correctly.
  - **Race/state handling**: clients must process event ordering (`data_offer` + `offer` events before `selection`/`primary_selection`) correctly.
  - **Capability variance**: `set_primary_selection` may be ignored if compositor lacks primary-selection support.
  - **Staging instability**: API may evolve; consumers need version-aware handling.
- **Study notes**:
  - Track object state transitions explicitly: source creation → MIME offers → set selection → `send`/`cancelled`.
  - Validate event-order assumptions in client code tests.
  - Ensure “inert after seat destroy” and `finished` handling are treated as hard teardown signals.
  - Prioritize negative-path tests for `used_source` and `invalid_offer` errors.

