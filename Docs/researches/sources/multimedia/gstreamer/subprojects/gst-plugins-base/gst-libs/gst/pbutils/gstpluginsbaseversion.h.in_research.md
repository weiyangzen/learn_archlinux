# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstpluginsbaseversion.h.in

Source group: `group-024767-9bf17443e126`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstdiscoverer.c`
- **Purpose:** Core implementation of `GstDiscoverer`, which inspects media URIs and produces `GstDiscovererInfo` in synchronous (`discover_uri`) and asynchronous (`discover_uri_async` + `start`) modes.
- **Important symbols/config:**
  - `GstDiscovererPrivate` holds lifecycle/state (`pending_uris`, `processing`, `running`, `timeout`, `use_cache`, bus/context handles, stream scratch data).
  - Signals: `finished`, `starting`, `discovered`, `source-setup`, `load-serialized-info`.
  - Properties: `timeout` (default 15s), `use-cache` (default false).
  - Cache path logic uses `$XDG_CACHE_HOME/gstreamer-<api>/discoverer/...` keyed by file path+size+mtime SHA1.
- **Dependencies:** GStreamer core (`pipeline`, `uridecodebin`, `bus`, caps/tags/toc/query APIs), `gst/audio`, `gst/video`, GLib main loop/sources/locks/variants, and `copy_and_clean_caps()` from `missing-plugins.c` (via `pbutils-private.h`).
- **Integration role:** Converts runtime bus/pad events into typed discoverer objects (`AudioInfo`, `VideoInfo`, `SubtitleInfo`, `ContainerInfo`), merges stream/global tags, tracks missing-plugin details, and supports serialization/deserialization via `GVariant` for cache reuse.
- **Risks/hotspots:**
  - Concurrency/lifecycle complexity (`DISCO_LOCK`, async timeout source, bus callbacks, cleanup ordering).
  - Ownership-sensitive paths (pad probes, tags/toc refs, `current_info` handoff, variant unrefs).
  - Cache validity depends on local file stat only; non-`file://` URIs bypass cache.
  - Serialization format is schema-sensitive; evolution must preserve compatibility or gate versions.
- **Study notes:** Trace control flow: `start_discovering()` → `_setup_locked()` → bus `handle_message()` → `discoverer_collect()` → `discoverer_cleanup()`. Also inspect stream topology parsing (`parse_stream_topology`) and subtype inference heuristics (`child_is_same_stream`, `child_is_raw_stream`, image detection).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstdiscoverer.h`
- **Purpose:** Public API for discovery results/types and `GstDiscoverer` runtime API.
- **Important symbols/config:**
  - Stream type classes: `GstDiscovererStreamInfo`, `ContainerInfo`, `AudioInfo`, `VideoInfo`, `SubtitleInfo`.
  - Result enum: `GST_DISCOVERER_OK/URI_INVALID/ERROR/TIMEOUT/BUSY/MISSING_PLUGINS`.
  - Serialization flags enum: `BASIC/CAPS/TAGS/MISC/ALL`.
  - Core entry points: `gst_discoverer_new`, start/stop, sync/async discover calls, info getters, variant round-trip.
  - Class vfunc `load_serialize_info` (since 1.24) enables pluggable info loading.
- **Dependencies:** GObject type system, Gst core, `pbutils-prelude` visibility macros.
- **Integration role:** Stable ABI contract for applications and language bindings; exposes object model that `gstdiscoverer.c` fills.
- **Risks/hotspots:** API carries deprecated getters (`*_get_misc`, `info_get_tags`); consumers mixing old/new APIs may miss newer fields like missing-element detail arrays or stream-id helpers.
- **Study notes:** Pair header API with private struct layouts in `pbutils-private.h` to understand what getters map to.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstpluginsbaseversion.c`
- **Purpose:** Runtime version reporting utilities for pbutils/base-plugins library.
- **Important symbols/config:** `gst_plugins_base_version()` outputs major/minor/micro/nano; `gst_plugins_base_version_string()` formats human-readable build identity (`(GIT)` / `(prerelease)` handling by nano).
- **Dependencies:** Generated macros from `gstpluginsbaseversion.h`.
- **Integration role:** Lets apps validate runtime lib version versus compile-time assumptions.
- **Risks/hotspots:** No logic risk; correctness depends on configured macro values at build time.
- **Study notes:** Compare with header template to understand macro origins.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstpluginsbaseversion.h.in`
- **Purpose:** Template for generated version header with compile-time constants and version-check macro.
- **Important symbols/config:**
  - `GST_PLUGINS_BASE_VERSION_{MAJOR,MINOR,MICRO,NANO}` from Meson substitutions.
  - `GST_CHECK_PLUGINS_BASE_VERSION(major,minor,micro)` includes prerelease forward-compat condition (`MICRO + 1` with `NANO > 0`).
- **Dependencies:** Filled by Meson `configure_file()`.
- **Integration role:** Compile-time guardrails for feature gating in downstream code.
- **Risks/hotspots:** Macro semantics around prereleases can be subtle; consumers must understand `NANO` meaning.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/install-plugins.c`
- **Purpose:** Implements external helper-based missing-plugin installation orchestration (sync and async).
- **Important symbols/config:**
  - Global `install_in_progress` gate prevents concurrent install requests within process.
  - `GstInstallPluginsContext` fields map to helper CLI args (`--interaction`, `--desktop-id`, `--startup-notification-id`, `--transient-for`).
  - Helper path from `GST_INSTALL_PLUGINS_HELPER` env override or compile-time `GST_INSTALL_PLUGINS_HELPER`.
  - Spawning via `g_spawn_async`/`g_spawn_sync`; async completion via `g_child_watch_add`.
  - Exit code mapping by `gst_install_plugins_return_from_status()`.
- **Dependencies:** GLib spawn/process APIs, platform exit macros, GStreamer debug logging.
- **Integration role:** Bridge between app-level missing-plugin discovery and distro/OS installer tooling.
- **Risks/hotspots:**
  - `install_in_progress` is process-global and unsynchronized; potential race if called from multiple threads.
  - Trust boundary: executes external helper path; environment override useful but security-sensitive.
  - Async callback requires main loop to dispatch child-watch.
- **Study notes:** Read together with `missing-plugins.c`; detail strings produced there are the payload consumed here.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/install-plugins.h`
- **Purpose:** Public API for plugin installation flow and context configuration.
- **Important symbols/config:**
  - `GstInstallPluginsReturn` enum includes installer outcomes and startup failures (`HELPER_MISSING`, `INSTALL_IN_PROGRESS`, etc.).
  - Opaque `GstInstallPluginsContext` lifecycle + setters.
  - Async callback type `GstInstallPluginsResultFunc`.
- **Dependencies:** GObject/GStreamer base headers, pbutils API export macros.
- **Integration role:** Defines application-facing contract for invoking installer helpers after missing-plugin detection.
- **Risks/hotspots:** Caller must handle dual-phase status model (`STARTED_OK` now, final status later) and main-loop requirements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/meson.build`
- **Purpose:** Build orchestration for `gstpbutils` library.
- **Important symbols/config:**
  - `pbutils_sources` / `pbutils_headers` composition.
  - Generates `gstpluginsbaseversion.h` from `.h.in`.
  - Generates enum types via `gnome.mkenums_simple`.
  - Builds shared library `gstpbutils-<api_version>` with deps: `video`, `audio`, `tag`.
  - Produces pkg-config package `gstreamer-pbutils-1.0`; optional GIR generation.
- **Dependencies:** Meson core + GNOME module, upstream variables (`gst_version_*`, `gst_plugins_base_args`, etc.).
- **Integration role:** Connects source set to installed headers, ABI versioning, introspection artifacts, and dependency override.
- **Risks/hotspots:** Generated sources (`version.h`, enumtypes, GIR) are ABI/symbol-surface critical; misconfigured install dirs or args can break downstream consumers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/missing-plugins.c`
- **Purpose:** Creates/parses “missing-plugin” bus messages and installer detail strings.
- **Important symbols/config:**
  - Message constructors: missing URI source/sink, element, decoder, encoder.
  - `copy_and_clean_caps()` removes non-essential caps fields before matching/install-detail generation.
  - Parsers: `gst_missing_plugin_message_get_description()`, `_get_installer_detail()`, `gst_is_missing_plugin_message()`.
  - New stream scoping API: `gst_missing_plugin_message_set/get_stream_id()` (since 1.26).
  - Detail-string format starts with marker `gstreamer|<api>|<app>|<desc>|<type>-<detail>`.
- **Dependencies:** pbutils description helpers (`gst_pb_utils_get_*_description`), GLib i18n, GStreamer message/caps APIs.
- **Integration role:** Producer/consumer contract between playback elements/apps and install-plugins subsystem.
- **Risks/hotspots:**
  - String format is effectively protocol; downstream installers must parse robustly and ignore unknown future fields.
  - Over-cleaning caps can reduce precision; under-cleaning can hurt matchability.
  - Locale-dependent description text is user-facing and also embedded in detail strings (with `|` sanitized).
- **Study notes:** Compare message-based and direct “installer_detail_new” APIs; they intentionally generate equivalent opaque request payloads.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/missing-plugins.h`
- **Purpose:** Public declarations for missing-plugin message creation/parsing and installer-detail helpers.
- **Important symbols/config:** Constructor APIs for each missing type, message checker, stream-id set/get, and direct detail builders.
- **Dependencies:** GStreamer core and pbutils prelude.
- **Integration role:** Front-door API used by both plugin authors (message creation) and applications (handling/install triggering).
- **Risks/hotspots:** Requires strict preconditions (fixed, non-empty caps for encoder/decoder helpers); violations return `NULL`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/pbutils-prelude.h`
- **Purpose:** Export/deprecation macro prelude for pbutils symbols.
- **Important symbols/config:**
  - `GST_PBUTILS_API` resolves to import/export based on `BUILDING_GST_PBUTILS`.
  - `GST_PBUTILS_DEPRECATED` / `_FOR()` adapt to `GST_DISABLE_DEPRECATED`.
- **Dependencies:** `gst/gst.h` visibility macros.
- **Integration role:** Central ABI visibility policy for all pbutils headers.
- **Risks/hotspots:** Mis-set build define can invert symbol visibility and break linking on shared-lib builds.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/pbutils-private.h`
- **Purpose:** Internal struct layout and private cross-module declarations.
- **Important symbols/config:**
  - Concrete fields for discoverer info objects (`caps`, `tags`, `toc`, chain links, stream metadata).
  - `GstDiscovererInfo` internals include `missing_elements_details` array and stream graph roots/lists.
  - Internal functions: `copy_and_clean_caps`, `gst_pb_utils_init_locale_text_domain`.
- **Dependencies:** `gstdiscoverer.h` public types; used by multiple `.c` files in pbutils.
- **Integration role:** Internal ABI between pbutils translation units; not for external consumers.
- **Risks/hotspots:** Private struct drift must stay consistent with getter/setter behavior and serialization code in `gstdiscoverer.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/pbutils.c`
- **Purpose:** Library initialization and locale text-domain setup for pbutils.
- **Important symbols/config:**
  - `gst_pb_utils_init()` idempotent (non-thread-safe by comment), sets NLS text domain once.
  - `gst_pb_utils_init_locale_text_domain()` uses `GOnce`.
- **Dependencies:** GLib i18n (`bindtextdomain`), pbutils-private linkage.
- **Integration role:** Shared bootstrap expected before using pbutils APIs in apps/plugins.
- **Risks/hotspots:** `gst_pb_utils_init()` uses plain static `inited` without locking; documented non-thread-safe behavior should be respected.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/pbutils.h`
- **Purpose:** Umbrella public header for pbutils module.
- **Important symbols/config:** Re-exports version, descriptions, missing/install plugins, codec utils, discoverer, encoding profile/target, audiovisualizer, and `gst_pb_utils_init()`.
- **Dependencies:** Aggregates the entire pbutils API surface.
- **Integration role:** Single include for consumers; defines module boundary and discoverability.
- **Risks/hotspots:** Broad include graph can increase compile coupling; projects may prefer narrower includes for build performance and API hygiene.

