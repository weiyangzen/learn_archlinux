# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/gst_api_version.in

Source group: `group-024220-c13dd917da59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/gst_api_version.in`
- **Purpose:** Template input used by Meson `configure_file()` to generate `gst_api_version.md`.
- **Important symbols/configuration:** `@GST_API_VERSION@` token; replaced from Meson `docconf.set('GST_API_VERSION', api_version)`.
- **Dependencies:** Meson configure step; `api_version` variable from parent build context.
- **Integration role:** Bridges build-time version metadata into docs content, keeping generated docs aligned with the built API version.
- **Risks:** If `api_version` is missing or inconsistent upstream, generated version docs become wrong or fail generation.
- **Study notes:** Very small but critical for version stamping and reproducible doc output.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/index.md`
- **Purpose:** Root Markdown entry for the “GStreamer Bad Plugins” API docs.
- **Important symbols/configuration:** Front matter `short-description: GStreamer Bad Plugins API reference.` and top-level heading.
- **Dependencies:** Consumed by Hotdoc/sitemap flow (indirectly via docs build configuration).
- **Integration role:** Landing page metadata/content for generated documentation site.
- **Risks:** Sparse content; if not enriched elsewhere, root page may be minimal/usability-poor.
- **Study notes:** Acts as canonical docs entrypoint; check generated output for whether additional sections are injected from Hotdoc JSON pages.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/meson.build`
- **Purpose:** Full docs-build orchestration for `gst-plugins-bad`, including cache generation and Hotdoc config generation for plugin and library API docs.
- **Important symbols/configuration:**
  - Guard rails: cross-build/static-build/no-GIR all block docs (with hard error if `-Ddoc=enabled`).
  - `plugins_cache_generator`: sourced from internal GStreamer subproject or external `find_program('gst-plugins-doc-cache-generator')`.
  - `plugins_cache`: source cache JSON path; `bad-plugins-doc-cache` custom target refreshes cache from built plugins.
  - `excludes`: large header/source filter list to omit private/internal/problematic files from doc scanning.
  - Generated JSON inputs: `libs_doc_sources.json`, `libs_doc_c_sources.json`, `libs_doc_gi_sources.json`, `doc_sources.json`, `doc_plugin_libs.json`.
  - GIR integration map (`libs_doc_gi_conf`) and `libs_doc_depends` for many components (`mpegts`, `webrtc`, `dxva`, `analytics`, optional `cuda`, conditional `va`, conditional Vulkan variants).
  - `libs_hotdoc_configs` and `plugin_hotdoc_configs` custom targets call cache generator in `hotdoc-lib-config` / `hotdoc-config` modes.
  - Uses `--c_flags -DGST_USE_UNSTABLE_API`, signaling docs include unstable APIs.
- **Dependencies:**
  - Meson options/vars: `doc`, `build_gir`, `static_build`, `plugins`, `api_version`, GIR targets, dep probes (`gstva_dep`, `gstvulkan_dep`).
  - Tools: `gst-plugins-doc-cache-generator`, Hotdoc-compatible configuration flow.
  - Build outputs from plugin/library targets and GIR files.
- **Integration role:** Central junction between built artifacts and documentation generation; transforms build graph metadata into machine-readable Hotdoc config JSON.
- **Risks:**
  - Docs are tightly coupled to GIR availability and plugin-inspector tool presence; missing tools silently degrade (`warning`) except explicit `doc=enabled` failures in some branches.
  - Conditional fallback to source GIR (`GstVa-1.0.gir`) may mismatch local build outputs.
  - Exclusion list maintenance risk: stale/incorrect filters can hide APIs or break parsing.
  - Uses unstable API flag; external consumers may mistake unstable surfaces as stable if docs presentation is unclear.
- **Study notes:**
  - Key path to understand: plugin discovery -> cache JSON -> hotdoc-config JSON -> rendered pages.
  - Validate behavior under each guard mode (`cross`, `static`, `no GIR`, `doc disabled`) to understand expected CI matrix.
  - `build_always_stale: true` on cache target implies regeneration each build; useful but can affect incremental build cost.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/docs/sitemap.txt`
- **Purpose:** Documentation site map/root structure for Hotdoc.
- **Important symbols/configuration:** Root `index.md` with two child generated JSON docs:
  - `gst-plugins-bad-plugins-doc.json`
  - `gst-plugins-bad-libs-doc.json`
- **Dependencies:** These JSON files must be produced by prior Hotdoc config/render stages.
- **Integration role:** Defines top-level navigation hierarchy combining plugin docs and library docs under one index.
- **Risks:** If generated JSON filenames diverge from expected outputs, nav/build will break or lose sections.
- **Study notes:** Keep this file synchronized with output naming conventions from docs generation scripts/tools.

