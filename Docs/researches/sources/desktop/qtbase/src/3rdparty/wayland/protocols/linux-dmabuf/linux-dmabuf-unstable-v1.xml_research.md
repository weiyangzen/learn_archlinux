# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/linux-dmabuf/linux-dmabuf-unstable-v1.xml

Source group: `group-014057-de8aa420f875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/linux-dmabuf/REUSE.toml`
- **Purpose:** REUSE/SPDX metadata for license compliance of bundled Wayland protocol XML files.
- **Important symbols/configuration:** `version = 1`; two `[[annotations]]` blocks mapping `linux-dmabuf-v1.xml` and `linux-dmabuf-unstable-v1.xml` to `SPDX-License-Identifier = "MIT"` and Collabora copyright.
- **Dependencies:** Consumed by REUSE tooling and downstream compliance checks; not runtime code.
- **Integration role:** Ensures Qt’s vendored 3rdparty protocol sources are machine-verifiable for licensing.
- **Risks:** License metadata drift if XML files are updated/replaced without updating annotations.
- **Study notes:** This file is compliance-only; behavior comes from the XML protocol specs.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/linux-dmabuf/linux-dmabuf-unstable-v1.xml`
- **Purpose:** Defines unstable Wayland protocol `linux_dmabuf_unstable_v1` for creating `wl_buffer` objects from Linux DMA-BUFs.
- **Important symbols/configuration:**  
  - `zwp_linux_dmabuf_v1` (version `3`): factory (`create_params`), legacy `format`, and `modifier` event (since v3).  
  - `zwp_linux_buffer_params_v1` (version `3`): one-shot params object with `add`, `create`, `create_immed`, `created`, `failed`.  
  - `error` enum: `already_used`, `plane_idx`, `plane_set`, `incomplete`, `invalid_format`, `invalid_dimensions`, `out_of_bounds`, `invalid_wl_buffer`.  
  - `flags` enum: `y_invert`, `interlaced`, `bottom_first`.
- **Dependencies:** Wayland core types (`wl_buffer`, `wl_surface` concepts), Linux DRM fourcc/modifier model, DMA-BUF fd semantics, compositor import capabilities.
- **Integration role:** Legacy/transition protocol for compositors/clients before stable `linux_dmabuf_v1`; establishes core buffer-import contract.
- **Risks:** Marked experimental/backward-incompatible; `create_immed` failure behavior can be compositor-defined; implicit modifier handling may vary.
- **Study notes:** Key correctness constraints are per-plane completeness/order, matching format-plane requirements, and lifetime/coherency of passed fds.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/linux-dmabuf/linux-dmabuf-v1.xml`
- **Purpose:** Stable Wayland protocol `linux_dmabuf_v1` for DMA-BUF buffer creation and feedback-driven format/modifier/device selection.
- **Important symbols/configuration:**  
  - `zwp_linux_dmabuf_v1` (version `5`): `create_params`; v4 adds `get_default_feedback` and `get_surface_feedback`.  
  - `format` and `modifier` events are deprecated since v4.  
  - `zwp_linux_buffer_params_v1` (version `5`): same core creation flow; `flags` is explicit `bitfield="true"`; stricter `invalid_format` rules in v4/v5 (supported format+modifier and same modifier across planes).  
  - `zwp_linux_dmabuf_feedback_v1` (version `5`): `format_table`, `main_device`, tranche model (`tranche_target_device`, `tranche_formats`, `tranche_flags`, `tranche_done`), `done`.
- **Dependencies:** Wayland protocol stack, Linux DMA-BUF and DRM device/modifier ecosystem, mmap-able fd for format table exchange.
- **Integration role:** Primary modern contract for efficient zero-copy/compositor-optimized allocations in Qt Wayland compositor paths.
- **Risks:** Complex feedback/tranche handling can cause allocator mismatches; compositor/device hotplug and cross-device import failures remain runtime hazards; client must treat feedback updates atomically via `done`.
- **Study notes:** Main architectural shift from unstable spec is moving from global format events to per-surface/default feedback with device-aware preference tranches.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/linux-dmabuf/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest for both stable and unstable linux-dmabuf protocol files.
- **Important symbols/configuration:** Two entries (`wayland-linux-dmabuf-v1`, `wayland-linux-dmabuf-unstable-v1`) with module usage (`qtwaylandcompositor`), upstream URLs, versions (`v1 version 5`, `unstable v1 version 3`), MIT license linkage.
- **Dependencies:** Qt attribution/QDoc/legal packaging pipeline; references `../MIT_LICENSE.txt`.
- **Integration role:** Documents provenance, licensing, and upstream source location for vendored protocol XMLs.
- **Risks:** Stale `DownloadLocation` or version metadata can mislead audits; must stay aligned with actual vendored XML revisions.
- **Study notes:** Useful cross-check source when validating whether vendored protocol versions match expected Wayland protocol releases.

