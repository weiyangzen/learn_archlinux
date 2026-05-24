# Research: sources/graphics/wayland-protocols/staging/color-representation/color-representation-v1.xml

Source group: `group-022192-763546021a04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/staging/color-representation/README`
- **Purpose**: Minimal descriptor for the `color-representation` staging protocol and maintainer contacts.
- **Important symbols/configuration**: No protocol symbols; only maintainer metadata.
- **Dependencies**: None in-file.
- **Integration role**: Entry-point metadata for humans/reviewers; points ownership for protocol evolution.
- **Risks**: Sparse content; no behavioral guidance here, so implementation details must be taken from XML/notes.
- **Study notes**: Treat this as ownership/context only, not normative spec text.

## `sources/graphics/wayland-protocols/staging/color-representation/color-representation-v1.xml`
- **Purpose**: Defines a Wayland protocol extension to describe how buffer channels should be interpreted (alpha mode, matrix coefficients + range, chroma location), mainly for YCbCr→RGB reconstruction semantics.
- **Important symbols/configuration**:
  - `wp_color_representation_manager_v1` (singleton global):
    - Requests: `destroy`, `get_surface`.
    - Events: `supported_alpha_mode`, `supported_coefficients_and_ranges`, `done`.
    - Error: `surface_exists` (one extension object per `wl_surface`).
  - `wp_color_representation_surface_v1`:
    - Requests: `destroy`, `set_alpha_mode`, `set_coefficients_and_range`, `set_chroma_location`.
    - Errors: `alpha_mode`, `coefficients`, `pixel_format`, `inert`, `chroma_location`.
    - Enums:
      - `alpha_mode`: `premultiplied_electrical`, `premultiplied_optical`, `straight`.
      - `coefficients`: `identity`, `bt709`, `fcc`, `bt601`, `smpte240`, `bt2020`, `bt2020_cl`, `ictcp`.
      - `range`: `full`, `limited`.
      - `chroma_location`: `type_0`..`type_5` (mapped to H.273; Vulkan mapping notes included for several values).
- **Dependencies**:
  - Core Wayland object lifecycle and state model (`wl_surface`, `wl_surface.commit`, double-buffering semantics).
  - ITU-T H.273 code points for coefficients/chroma conventions.
  - External protocols for full colorimetry (transfer characteristics/primaries are explicitly out of scope).
- **Integration role**:
  - Client advertises per-surface metadata through extension state.
  - Compositor advertises supported combinations upfront via manager events.
  - Validation happens at commit time against actual pixel format/content compatibility.
- **Risks**:
  - Defaults are implementation-defined when metadata is unset (except alpha default behavior), causing cross-compositor variance.
  - Compatibility errors are deferred to `commit`, so failures may appear late.
  - Object becomes inert after associated `wl_surface` destruction; further requests error.
  - Protocol is in `staging`, so wire/API details may still evolve.
- **Study notes**:
  - “Supported” is negotiated by compositor event enumeration, not by free-form enum use.
  - `coefficients+range` is a paired validity unit; compositor may support only specific pairs.
  - `chroma_location` must match 4:2:0 usage constraints at commit time.

## `sources/graphics/wayland-protocols/staging/color-representation/notes.rst`
- **Purpose**: Non-XML explanatory rationale for H.273 alignment and pixel-format/code-point compatibility logic.
- **Important symbols/configuration**:
  - Focuses on H.273 `MatrixCoefficients`, `VideoFullRangeFlag`, and `Chroma420SampleLocType`.
  - Explains compatibility via applicable equation chains (examples for code points 0 and 1).
- **Dependencies**:
  - Rec ITU-T H.273 as normative math/code-point source.
  - Mentions need for other Wayland extensions to communicate transfer characteristics and primaries when required.
- **Integration role**:
  - Clarifies how compositor/client should reason about which metadata values are legal for a given buffer format.
  - Supports policy for what compositors should/shouldn’t advertise.
- **Risks**:
  - Equation-number references are version-specific to H.273 (07/21) and may shift in later revisions.
  - Some coefficients depend on transfer/primaries context not carried by this protocol; advertising them without companion protocols is unsafe.
  - Using chroma-location metadata with non-4:2:0 formats causes protocol error unless metadata is unset (by destroying the surface extension object).
- **Study notes**:
  - Protocol models encode/decode pipeline intent, not full end-to-end color management.
  - Key practical rule: support advertisement must be conservative and context-aware, not just enum-availability-driven.

