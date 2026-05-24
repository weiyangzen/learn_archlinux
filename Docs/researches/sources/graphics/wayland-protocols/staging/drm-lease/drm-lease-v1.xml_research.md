# Research: sources/graphics/wayland-protocols/staging/drm-lease/drm-lease-v1.xml

Source group: `group-022196-1e250745b85e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/drm-lease/README`

- **Purpose**: Minimal ownership metadata for the staged Wayland DRM lease protocol; identifies current maintainers and contact handles.
- **Important symbols/configuration**: No protocol symbols or runtime config; only maintainer identities (`Simon Zeni`, `Marius Vlad`, `Xaver Hugl`) and emails/usernames.
- **Dependencies**: None in-file; operationally tied to the adjacent XML protocol spec for actual behavior.
- **Integration role**: Project governance/discovery entry point so contributors know who reviews/owns this staging protocol.
- **Risks**: Sparse content means no implementation guidance; maintainer list can become stale if not updated.
- **Study notes**: Treat this file as administrative context only; technical semantics are entirely in `drm-lease-v1.xml`.

## FILE: `sources/graphics/wayland-protocols/staging/drm-lease/drm-lease-v1.xml`

- **Purpose**: Defines Wayland staging protocol `drm_lease_v1` for compositors (as DRM master) to advertise leasable DRM connectors and grant/revoke leases to clients.
- **Important symbols/configuration**:
  - Interfaces:
    - `wp_drm_lease_device_v1`: per-DRM-node global; emits `drm_fd`, `connector`, `done`, `released`; requests `create_lease_request`, `release`.
    - `wp_drm_lease_connector_v1`: leasable connector object; emits `name`, `description`, `connector_id`, `done`, `withdrawn`; request `destroy`.
    - `wp_drm_lease_request_v1`: collects requested connectors; requests `request_connector`, `submit`; errors `wrong_device`, `duplicate_connector`, `empty_lease`.
    - `wp_drm_lease_v1`: lease lifecycle; emits `lease_fd` and `finished`; request `destroy`.
  - Versioning/stability: all interfaces are version `1`; protocol explicitly marked **testing/staging** with possible backward-compatible additions and major-version breaks for incompatible changes.
  - Lifecycle/event ordering guarantees:
    - Device bind: `drm_fd` before any `connector`.
    - Connector property atomicity: `...` property events grouped by connector `done`.
    - Connector list updates grouped by device `done`.
    - `release`/destructor semantics require clients to keep processing until `released`.
- **Dependencies**:
  - Wayland core object model and error behavior (`wl_registry.global_remove`, `wl_display` protocol errors, object destructors).
  - Linux DRM/KMS concepts and ioctls (`DRM master`, `drmModeGetLease`, `drmModeRevokeLease`, connector IDs, CRTC/plane resources).
  - File descriptor passing over Wayland events (`fd` args).
- **Integration role**:
  - Bridges compositor resource arbitration with client direct KMS usage (e.g., VR/headset or direct-display use cases).
  - Enables dynamic leasing under hotplug/master-loss conditions while preserving compositor authority and revocation control.
  - Acts as protocol contract used by generated client/server bindings from XML in Wayland-protocols workflows.
- **Risks**:
  - **Race/event-order sensitivity**: clients must tolerate connector events arriving until `released`; misuse after destructor requests triggers display errors.
  - **Revocation churn**: `finished` can mean initial denial or later revocation; clients must handle both paths robustly.
  - **Staging instability**: protocol may evolve; tight coupling to v1 details can create upgrade friction.
  - **Resource availability volatility**: hot-unplug and DRM master transitions can invalidate offers/leases frequently.
- **Study notes**:
  - Model this as a state machine per interface (device, connector, request, lease) to avoid lifecycle bugs.
  - Distinguish clearly between:
    - discovery FD (`drm_fd`, non-master, for querying), and
    - active lease FD (`lease_fd`, for leased-object ioctls).
  - Validate error paths early (`wrong_device`, `duplicate_connector`, `empty_lease`) in client test cases.
  - Track that compositor may include additional DRM objects beyond requested connectors in granted leases.

