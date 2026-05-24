# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/utils/opengl_versions.h

Source group: `group-024758-47145498272f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/utils/gles_versions.h`

- **Purpose**: Defines a static lookup list of known OpenGL ES versions (`gles2_versions`) for GLES 2/3 family capability/version handling.
- **Important symbols/configuration**:
  - `gles2_versions[]`: anonymous `struct { int major, minor; }` array.
  - Ordered high-to-low: `3.2`, `3.1`, `3.0`, `2.0`.
  - Sentinel terminator `{0, 0}` marks end-of-list.
  - Include guard: `_GLES_VERSIONS_H_`.
- **Dependencies**:
  - No includes or external macros required in this file.
  - Assumes consumers iterate until sentinel rather than using array length metadata.
- **Integration role**:
  - Likely used by GL context/version negotiation helpers in `gst/gl/utils` to match runtime-reported GLES versions against supported known versions.
  - Ordering suggests preference for highest compatible version first.
- **Risks**:
  - Hardcoded table can go stale as newer GLES revisions appear.
  - Anonymous struct type duplicated per header can complicate sharing/typing if cross-header generic APIs are desired.
  - Sentinel-based iteration is error-prone if callers forget `{0,0}` stop condition.
- **Study notes**:
  - Confirm call sites that consume `gles2_versions` and whether they rely on descending order.
  - Check whether GLES 3.2 is highest intentionally for targeted GStreamer branch lifecycle.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/utils/opengl_versions.h`

- **Purpose**: Declares canonical known desktop OpenGL version list (`opengl_versions`) for runtime matching/selection logic.
- **Important symbols/configuration**:
  - `opengl_versions[]`: anonymous `struct { int major, minor; }` array.
  - Descending sequence from `4.5` down to `1.0`, grouped by major versions.
  - Sentinel terminator `{0, 0}`.
  - Include guard: `_OPENGL_VERSIONS_H_`.
- **Dependencies**:
  - Self-contained header with no direct includes.
  - Consumer code must implement sentinel-based traversal and comparison logic.
- **Integration role**:
  - Acts as a compatibility/reference matrix for GL utility code when mapping context version strings/numbers to known feature baselines.
  - Likely paired with extension/profile checks elsewhere in GStreamer GL stack.
- **Risks**:
  - Table ends at `4.5`; environments exposing newer core versions may be treated as “unknown” unless logic handles `>=` gracefully.
  - Manual maintenance burden across branches.
  - Static duplicated data in headers can increase compile-unit duplication (minor but real).
- **Study notes**:
  - Inspect where `opengl_versions` is iterated to verify behavior for versions above listed max.
  - Verify whether feature gating is version-table-driven or extension-driven to assess impact of stale entries.

