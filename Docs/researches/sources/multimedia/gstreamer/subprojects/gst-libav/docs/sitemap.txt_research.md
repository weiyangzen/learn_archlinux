# Research: sources/multimedia/gstreamer/subprojects/gst-libav/docs/sitemap.txt

Source group: `group-024205-9bb1114ad136`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-libav/docs/index.md`
- **Purpose:** Minimal Hotdoc/GStreamer docs entrypoint for `gst-libav`; sets front-matter short description and top-level title (`FFMPEG plugin`).
- **Important symbols/configuration:** YAML front matter key `short-description: GStreamer plugins from gst-ffmpeg`; body heading `# FFMPEG plugin`.
- **Dependencies:** Consumed by documentation tooling (referenced later in `docs/meson.build` as both `--index` and `--gst_index`).
- **Integration role:** Acts as the root page in generated docs sitemap/navigation.
- **Risks:** Very sparse content; if not expanded elsewhere, generated docs may be structurally valid but low-information.
- **Study notes:** Confirm whether plugin API pages are auto-generated from cache/config, with this file only serving as landing shell.

## `sources/multimedia/gstreamer/subprojects/gst-libav/docs/meson.build`
- **Purpose:** Controls whether/how documentation is built for `gst-libav`, including plugin cache generation and Hotdoc config generation.
- **Important symbols/configuration:**
  - `build_hotdoc = false` by default; toggled to `true` only when docs are enabled and supported.
  - Early exits for unsupported modes:
    - `meson.is_cross_build()` + `doc` enabled => hard `error`.
    - `static_build` + `doc` enabled => hard `error`.
    - Otherwise emits `message(...)` and `subdir_done()`.
  - `plugins_cache_generator` resolution:
    - Internal GStreamer: `subproject('gstreamer').get_variable('plugins_cache_generator')`.
    - External GStreamer: `find_program('gst-plugins-doc-cache-generator', dirs: [...], required: false)`.
  - Cache target `libav-plugins-doc-cache` writes `gst_plugins_cache.json` from `plugins`.
  - If generator missing: `warning(...)` (cache not updated).
  - `get_option('doc').disabled()` => `subdir_done()`.
  - Generates `doc_sources.json` from `plugin_sources` and `doc_plugin_libs.json` from transformed `plugins` names/paths.
  - Custom target `build-hotdoc-configs` invokes generator with `hotdoc-config` and inputs (`sitemap.txt`, `index.md`, cache/source/lib mappings), output `hotdoc-configs.json`.
- **Dependencies:** Meson options/state (`doc`, `static_build`, `api_version`), `gst_dep`, `plugins`, `plugin_sources`, `gst-plugins-doc-cache-generator`, and GStreamer subproject variables when internal.
- **Integration role:** Bridge layer from built plugin artifacts/metadata to documentation system inputs; enforces build-mode constraints and assembles doc config artifacts.
- **Risks:**
  - Doc generation silently degrades when generator missing (warning only).
  - Cross/static constraints can fail CI if `doc` is enabled unexpectedly.
  - Correctness depends on externally provided vars (`plugins`, `plugin_sources`, `gst_dep`), not declared in this file.
- **Study notes:** Trace where `plugins`/`plugin_sources` are defined and where `hotdoc-configs.json` is consumed to complete the doc pipeline picture.

## `sources/multimedia/gstreamer/subprojects/gst-libav/docs/sitemap.txt`
- **Purpose:** Defines docs sitemap root entry.
- **Important symbols/configuration:** Single token `gst-index`.
- **Dependencies:** Passed into doc config generation via `--sitemap` in `docs/meson.build`.
- **Integration role:** Minimal navigation seed for generated Hotdoc/GStreamer docs.
- **Risks:** Single-entry sitemap implies limited explicit navigation unless tooling augments it from cache/generated pages.
- **Study notes:** Check generated output to verify whether additional pages are auto-included despite minimal sitemap content.

