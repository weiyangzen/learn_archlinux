# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstdiscoverer-types.c

Source group: `group-024766-0f66a97e938f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/encoding-profile.c`

- **Purpose**: Implements the core `GstEncodingProfile` type hierarchy (`container`, `video`, `audio`), profile creation/copy/equality, serialization/deserialization, extension inference, and auto-generation from `GstDiscovererInfo`.
- **Important symbols/config**:
  - Core structs: `_GstEncodingProfile`, `_GstEncodingContainerProfile`, `_GstEncodingVideoProfile`, `_GstEncodingAudioProfile`.
  - Key APIs: `gst_encoding_profile_from_string()`, `gst_encoding_profile_to_string()`, `gst_encoding_profile_get_input_caps()`, `gst_encoding_profile_get_file_extension()`, `gst_encoding_profile_from_discoverer()`, `gst_encoding_profile_copy()`.
  - Runtime properties: `restriction-caps`, `element-properties`; fields like `presence`, `single_segment`, `allow_dynamic_output`, `enabled`, `preset(_name)`.
  - Parser supports `caps`, factory names, `restriction->format`, `+preset`, and `|property=value`.
- **Dependencies**:
  - GObject/GLib type system, `GstCaps`, `GstStructure`, element factory discovery/filtering.
  - `encoding-target` APIs for target/profile lookup.
  - Discoverer types for `from_discoverer`.
  - Internal pbutils helpers: `pb_utils_get_file_extension_from_caps()`, `pb_utils_is_tag()`.
- **Integration role**:
  - This is the profile contract consumed by `encodebin` and by target registry loading.
  - String format is a key interoperability layer (CLI args, object-arg transforms, persisted target files).
- **Risks / caveats**:
  - `serialize_profile()` is **lossy** vs full in-memory model (omits newer fields like element-properties, preset factory name, video pass/variable-framerate, enabled flag).
  - `_compare_container_encoding_profiles()` appears logically weak: it checks each profile against the same container (`ca`) instead of `cb`, so equality may degrade to mostly list-length for container children.
  - `gst_encoding_profile_finalize()` does not free `element_properties` (potential leak).
  - Parsing is permissive and stringly-typed; malformed profile strings can fail late and emit warnings/errors.
- **Study notes**:
  - Read this together with `encoding-target.c` to understand what profile data survives persistence.
  - For parser behavior, focus on `create_encoding_stream_profile()` and `parse_encoding_profile()` decision flow (caps-first, then factory fallback).
  - For runtime behavior, inspect how `restriction` combines with `format` in `gst_encoding_profile_get_input_caps()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/encoding-profile.h`

- **Purpose**: Public API surface for encoding profiles and subclasses.
- **Important symbols/config**:
  - Public types/macros: `GST_TYPE_ENCODING_PROFILE`, `..._CONTAINER_PROFILE`, `..._VIDEO_PROFILE`, `..._AUDIO_PROFILE`.
  - Constructors and mutators for format/preset/restriction/presence/enabled/single-segment/dynamic-output.
  - Conversion APIs: `gst_encoding_profile_from_string()` / `gst_encoding_profile_to_string()`.
  - Discoverer bridge: `gst_encoding_profile_from_discoverer()`.
- **Dependencies**:
  - Includes `gstdiscoverer.h` and pbutils enum types; tightly coupled to discoverer and pbutils ABI.
- **Integration role**:
  - Stable API boundary for applications/plugins to define encoding intents without hardcoding pipeline elements.
- **Risks / caveats**:
  - API exposes many transfer/ref semantics; misuse can easily cause leaks/unrefs.
  - Legacy naming oddity in docs/macros is minimal here, but behavior details depend heavily on `.c` implementation limitations.
- **Study notes**:
  - Use this as signature/index file; cross-check semantics in `.c` for edge behavior (especially string format and equality).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/encoding-target.c`

- **Purpose**: Implements `GstEncodingTarget` registry: create/add/get profiles, load/save `.gep` keyfiles, scan directories/categories, merge user/system/env targets.
- **Important symbols/config**:
  - File constants: header `"GStreamer Encoding Target"`, directory `encoding-profiles`, suffix `.gep`.
  - Key APIs: `gst_encoding_target_load()`, `..._load_from_file()`, `..._save()`, `..._save_to_file()`, `gst_encoding_list_available_categories()`, `gst_encoding_list_all_targets()`.
  - Internal parsing/serialization: `parse_encoding_profile()`, `serialize_encoding_profile()`, keyfile group conventions `profile-*` / `streamprofile-*`.
  - Name validation: lowercase-first + lowercase/digit/hyphen (with `;` allowed for aliases).
- **Dependencies**:
  - GLib `GKeyFile`, filesystem utilities (`GDir`, `g_file_test`, `g_mkdir_with_parents`), locale/i18n hooks.
  - Depends on `encoding-profile` constructors/accessors.
- **Integration role**:
  - Persistence and discovery layer over raw profiles; allows reusable target bundles by category/use-case.
  - Used by `gst_encoding_profile_find()` and profile string shortcuts (`target/profile/category`).
- **Risks / caveats**:
  - Serialization schema lags profile feature growth (newer profile fields may not round-trip via `.gep`).
  - In `parse_keyfile()`, if `gst_encoding_target_new()` fails, downstream add operations can become unsafe (missing null-guard).
  - In `gst_encoding_target_save_to_file()`, error paths depend on local variable lifecycle; maintenance-sensitive.
  - Merge policy is shallow (same name/category short-circuits instead of deep profile merge).
- **Study notes**:
  - Track load precedence carefully: `GST_ENCODING_TARGET_PATH` -> user data dir -> system data dir -> alias scan.
  - Useful debugging anchors: `validate_name()`, `get_matching_filenames()`, `merge_targets()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/encoding-target.h`

- **Purpose**: Public API and category constants for encoding target registry.
- **Important symbols/config**:
  - Category constants: `device`, `online-service`, `storage-editing`, `capture`, `file-extension`.
  - Target lifecycle APIs: create/add/load/save/enumerate and profile retrieval.
- **Dependencies**:
  - Depends directly on `encoding-profile.h`; this header is the higher-level wrapper over profile objects.
- **Integration role**:
  - External entrypoint for applications to manage reusable encoding presets by domain.
- **Risks / caveats**:
  - Validation and persistence semantics are implementation-defined in `.c`; header alone can suggest stricter behavior than real parser allows.
- **Study notes**:
  - Treat this as the registry contract; cross-reference `.c` for path resolution and collision/merge behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstaudiovisualizer.c`

- **Purpose**: Abstract base element for audio visualizers; converts audio stream chunks into video frames, handles negotiation/allocation/QoS, and applies optional frame-to-frame shading transforms.
- **Important symbols/config**:
  - Type: `GstAudioVisualizer` (abstract `GstElement`), private state includes adapter, pool, negotiated A/V info, QoS state, shader config.
  - Core flow: sink `chain` (`gst_audio_visualizer_chain`) accumulates audio via `GstAdapter`, emits video frames at negotiated FPS.
  - Vfuncs used by subclasses: `setup`, `render`, `decide_allocation`.
  - Shader enum dispatch: `gst_audio_visualizer_change_shader()` maps to shader functions (`fade`, directional moves, in/out variants).
  - Properties: `shader` and `shade-amount`.
- **Dependencies**:
  - GStreamer core, audio/video libs, `GstAdapter`, `GstVideoBufferPool`, allocation queries, segment/QoS events.
- **Integration role**:
  - Shared infrastructure for visualizer plugins so subclasses focus on drawing logic (`render`) instead of caps/QoS/bufferpool plumbing.
- **Risks / caveats**:
  - Shader path assumes 32bpp/xRGB-like layout (`GST_VIDEO_INFO_COMP_PSTRIDE(...)=4` check guards application).
  - Concurrency is mixed (`config_lock` + object lock); subclass property/runtime interactions need care to avoid racey assumptions.
  - Uses internal-looking `config_lock.p` check in `dispose`, which is fragile style.
  - Type bookkeeping has legacy quirks (`parent_class` typed as `GstBaseTransformClass*` while class derives `GstElement`).
- **Study notes**:
  - Start with `gst_audio_visualizer_chain()` for timing and QoS logic.
  - Then follow `*_setcaps`, `*_src_negotiate`, and bufferpool allocation to understand lifecycle.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstaudiovisualizer.h`

- **Purpose**: Public base-class definition for audio visualizer elements.
- **Important symbols/config**:
  - Types/macros for instance/class checks and shader enum.
  - Public struct exposes `req_spf`, `vinfo`, `ainfo`; private pointer for internals.
  - Subclass vfunc contract: `setup`, `render`, `decide_allocation`.
- **Dependencies**:
  - Requires gst core/base/audio/video headers; intended for plugin subclass authors.
- **Integration role**:
  - ABI contract that lets multiple visualizer elements share common streaming behavior from the `.c` base class.
- **Risks / caveats**:
  - Legacy macro naming (`GST_IS_SYNAESTHESIA*`) is semantically confusing but kept for compatibility.
- **Study notes**:
  - Read with `.c` to see exact expectations around `req_spf` and `render` timing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/pbutils/gstdiscoverer-types.c`

- **Purpose**: Implements discoverer metadata object model (`GstDiscovererInfo` and stream info subclasses), deep-copy logic, and accessor APIs.
- **Important symbols/config**:
  - GObject types: `GstDiscovererStreamInfo`, `...ContainerInfo`, `...AudioInfo`, `...VideoInfo`, `...SubtitleInfo`, `GstDiscovererInfo`.
  - Copy engine: `gst_discoverer_info_copy()` + internal recursive copy helpers with `stream_map` to rebuild `stream_list` pointer correspondence.
  - Accessors for caps/tags/toc/IDs/stream numbers plus typed getters via accessor macros.
  - Stream filtering helpers: `gst_discoverer_info_get_*_streams()`.
- **Dependencies**:
  - GObject, GstCaps, GstTagList, GstToc, and pbutils-private definitions.
- **Integration role**:
  - Core data carrier for discovery results; consumed by features like `gst_encoding_profile_from_discoverer()`.
- **Risks / caveats**:
  - Deep recursive copy/tree traversal may be stack-sensitive on pathological nesting.
  - API mix of borrowed vs ref-returned values requires strict caller discipline.
  - Deprecated fields/accessors still present; consumers may accidentally rely on old paths.
- **Study notes**:
  - Key conceptual split: `stream_info` tree (topology) vs `stream_list` flat list (all streams).
  - Copy correctness hinges on `stream_map`; this is the critical part to verify during modifications.

