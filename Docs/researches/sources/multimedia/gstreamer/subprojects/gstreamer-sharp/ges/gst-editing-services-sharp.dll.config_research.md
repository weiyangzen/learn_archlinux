# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/gst-editing-services-sharp.dll.config

Source group: `group-025162-34ab95c7a7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/gst-editing-services-api.raw`

- **Purpose**: GIR-like raw API description for the GES namespace (`ges-1.0`) used to generate C# bindings in `gstreamer-sharp`.
- **Important symbols/config**:
  - Core editing model types: `Timeline`, `Layer`, `Clip`, `Track`, `TrackElement`, `Pipeline`, `Project`, `Asset`.
  - Binding-critical enums/flags: `EditMode`, `Edge`, `TrackType`, `PipelineFlags`, `VideoStandardTransitionType`, `MetaFlag`.
  - Interfaces that shape object behavior: `GESExtractable` and `GESMetaContainer`.
  - Many virtual methods/signals exposed for subclassing/event flow (editing ops, load/save, metadata notifications, snapping/group events).
  - Versioned API surface (`version="1.18"`, `1.20`, `1.24`, `1.28`) and deprecations are explicitly encoded.
- **Dependencies**:
  - Heavy GLib/GObject (`GType`, `GObject`, `GError`, `GList`, `GParamSpec`, `GValue`), Gio (`GAsyncInitable`, `GInitable`, async callbacks), and GStreamer (`GstElement`, `GstBin`, `GstPipeline`, `GstCaps`, `GstDiscoverer*`, `GstEncodingProfile`).
- **Integration role**:
  - Primary input to the generator that emits managed wrappers and interop signatures.
  - Acts as ABI contract between native GES and managed C# layer.
- **Risks**:
  - Numerous `missing glib:type-name` warnings and complex pointer/out ownership annotations can cause marshaling mistakes.
  - API contains deprecated methods/classes and duplicated enum aliases; generators/users can accidentally bind or use stale paths.
  - Some oddly encoded/property names (e.g., newline artifacts in property names) suggest metadata cleanup is required downstream.
- **Study notes**:
  - Focus first on lifecycle chain: `Asset -> Extractable -> TimelineElement -> TrackElement/Clip -> Timeline/Pipeline`.
  - Track ownership semantics (`owned="true"`, `pass_as="out"`, async callbacks) before touching generated interop.
  - Use version/deprecation tags to separate “current API” from compatibility surface.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/gst-editing-services-sharp.dll.config`

- **Purpose**: Mono runtime `dllmap` for cross-platform native library resolution.
- **Important symbols/config**:
  - Maps Windows-style import `ges-1.0-0.dll` to:
    - Linux: `libges-1.0.so`
    - macOS: `libges-1.0.dylib`
- **Dependencies**:
  - Mono/.NET P/Invoke loader behavior plus platform-provided GES shared libraries.
- **Integration role**:
  - Ensures managed `gst-editing-services-sharp` assembly can load native GES on non-Windows systems.
- **Risks**:
  - No Windows mapping section here; assumes native Windows name already matches.
  - Breaks if distro/library SONAME differs from `libges-1.0.so`.
- **Study notes**:
  - Verify deployment packages actually ship matching native filenames/symlinks on target OS.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/gst-editing-services.metadata`

- **Purpose**: Post-process rules for raw API before/while generating C# bindings (remove bad nodes, patch types/parents, hide problematic APIs, add ABI unions).
- **Important symbols/config**:
  - Removes problematic/unwanted nodes (`GESSmartAdder`, `GESPitiviFormatter`, specific `ges_uri_clip_*is_image` methods).
  - Parent normalization hacks for generator inconsistencies (`GObject.InitiallyUnowned` -> `GInitiallyUnowned`).
  - Hides APIs/fields (`ges_init_check`, some internal fields, `ges_base_effect_set_time_translation_funcs`).
  - Adds explicit ABI union padding blocks for class structs (`GESVideoSourceClass`, `GESTrackElementClass`, `GESClipClass`).
  - Marks reserved fields as padding globally.
- **Dependencies**:
  - Depends on generator understanding of metadata XPath mutations and custom attributes.
- **Integration role**:
  - Critical correctness layer compensating for raw introspection/generator mismatches.
  - Preserves ABI layout expectations in generated managed structs/classes.
- **Risks**:
  - XPath rules are fragile against upstream API XML changes (renames/restructure can silently stop applying).
  - Hiding/removing nodes can create divergence from native API docs if not documented.
- **Study notes**:
  - Treat this as “binding bugfix ledger”; any generator/runtime issue should be checked here first.
  - Revalidate these patches whenever upstream GES major/minor API snapshots change.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/meson.build`

- **Purpose**: Meson build definition for generating and compiling `gst-editing-services-sharp` and optional ABI comparison tests.
- **Important symbols/config**:
  - Defines raw API/metadata inputs, enters `generated` subdir, builds shared C# library with `-unsafe` and warning suppressions.
  - Links against `gst_sharp`; declares `ges_sharp_dep` aggregating glib/gio/gst managed deps.
  - Copies `.dll.config` into build outputs.
  - Optional tests: builds C ABI dumper and C# ABI dumper, then `diff`s outputs (`test(pkg + 'abi', ...)`), only when C language available, tests enabled, and compiler is Mono.
- **Dependencies**:
  - Meson, C# compiler (`csc`), Mono-specific behavior for ABI tests, native `gst_deps`/`ges_dep`, managed sharp deps.
- **Integration role**:
  - Central orchestration point connecting generation artifacts to final managed assembly and ABI regression gate.
- **Risks**:
  - ABI test is conditional and often skipped (`Not running tests ...`), so compatibility regressions may slip through in non-Mono/disabled-test environments.
  - Warning suppressions can hide actionable binding quality issues.
- **Study notes**:
  - For reliability, run with tests enabled and Mono where possible; ABI diff is the strongest guard in this file.
  - Confirm `generated` outputs are deterministic across toolchain versions.

