# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/vulkan-wayland/sitemap.txt

Source group: `group-024241-b1976ef6a4b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/vulkan-wayland/index.md`

- **Purpose**: Top-level docs landing page for the GStreamer Vulkan Wayland library.
- **Important symbols/configuration**:
  - Mentions pkg-config-style linkage via `gstreamer-vulkan-wayland-{{ gst_api_version.md }}`.
  - Uses a template variable (`{{ gst_api_version.md }}`), indicating versioned doc/build-time substitution.
  - Explicit stability marker: API is **unstable**.
- **Dependencies**:
  - Implies dependence on GStreamer Vulkan Wayland development package metadata (cflags/libs lookup).
  - No direct code symbols or API entries are listed in this file.
- **Integration role**:
  - Acts as the doc entry point guiding consumers on how to link the library.
  - Likely paired with generated API index content (see `sitemap.txt`).
- **Risks**:
  - Unstable API warning means downstream ABI/API break risk across versions.
  - If template substitution is misconfigured, library name/version string in docs could be wrong.
- **Study notes**:
  - Follow-up should inspect generated `gi-index` output and pkg-config files to confirm exact package name/version behavior.
  - Treat any usage guidance here as version-sensitive.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/libs/vulkan-wayland/sitemap.txt`

- **Purpose**: Minimal sitemap/manifest for this doc section.
- **Important symbols/configuration**:
  - Single entry: `gi-index`.
- **Dependencies**:
  - Depends on existence of a `gi-index` documentation page/artifact.
- **Integration role**:
  - Controls discoverability/navigation for the Vulkan Wayland docs set by exposing the GI index page.
- **Risks**:
  - Sparse sitemap may hide other pages if not listed elsewhere.
  - Broken/missing `gi-index` would make this section effectively empty.
- **Study notes**:
  - Verify what `gi-index` resolves to in built docs and whether additional pages should be indexed.

