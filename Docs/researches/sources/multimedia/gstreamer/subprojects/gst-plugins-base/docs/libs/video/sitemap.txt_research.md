# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/docs/libs/video/sitemap.txt

Source group: `group-024716-6550fd0e1a2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/docs/libs/video/index.md`

- **Purpose**: Entry page for the GStreamer Base Plugins Video library docs; gives the canonical link/build flags needed to consume the video helper library.
- **Important symbols/configuration**:
  - Uses pkg-config file: `gstreamer-plugins-base-{{ gst_api_version.md }}.pc`
  - Explicit linker addition: `-lgstvideo-{{ gst_api_version.md }}`
  - `{{ gst_api_version.md }}` indicates doc-time/version templating for ABI/versioned library names.
- **Dependencies**:
  - Build-time dependency on pkg-config metadata from `gstreamer-plugins-base`.
  - Link-time dependency on versioned `gstvideo` library artifact.
- **Integration role**:
  - Acts as a minimal “how to link” contract for downstream apps/libraries using GstVideo APIs.
  - Ensures consumers align with the same API version naming conventions as the rest of GStreamer.
- **Risks/footguns**:
  - If template substitution fails or version mismatches, consumers may link wrong SONAME or fail to find `.pc`/library files.
  - Manual `-lgstvideo-*` addition suggests potential duplication/conflict if consumers also rely on pkg-config `--libs` output without checking contents.
- **Study notes**:
  - Verify whether the `.pc` already exports `-lgstvideo-*`; if yes, document whether manual addition is still required.
  - Trace how `gst_api_version.md` is generated/substituted in the docs pipeline to avoid stale instructions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/docs/libs/video/sitemap.txt`

- **Purpose**: Documentation sitemap stub for the video library docs section.
- **Important symbols/configuration**:
  - Single entry: `gi-index` (likely points to generated GObject-Introspection API index page).
- **Dependencies**:
  - Depends on a docs generator/site builder that resolves sitemap keys like `gi-index`.
- **Integration role**:
  - Controls discoverability/navigation for this docs subsection; currently routes readers to introspection-driven API docs.
- **Risks/footguns**:
  - Extremely sparse sitemap may reduce navigation context (no conceptual/tutorial pages listed).
  - If `gi-index` target is missing or renamed, this section becomes a dead-end.
- **Study notes**:
  - Check generator config for `gi-index` resolution and output path.
  - Compare with sibling library sitemaps to see whether additional pages are expected but absent.

