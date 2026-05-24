# Research: sources/desktop/gtk/gdk/gdkcontentproviderprivate.h

Source group: `group-010452-21cc8dbd3450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/gdkcolorstate.h`
- **Purpose:** Public API for `GdkColorState`, exposing color-space objects and comparison/conversion metadata hooks.
- **Important symbols/config:** `gdk_color_state_get_*()` singleton accessors (`srgb`, `srgb_linear`, `rec2100_*`, `oklab`, `oklch`); `equal` vs `equivalent` (since 4.20); `create_cicp_params`; `GDK_AVAILABLE_IN_4_16/4_20`.
- **Dependencies:** `gdktypes.h`, GLib type system/refcount patterns.
- **Integration role:** Entry point for callers that need standard color states and compatibility checks without using private internals.
- **Risks/study notes:** API uses manual ref/unref semantics; understand semantic difference between strict equality and CICP-based equivalence before use.

## `sources/desktop/gtk/gdk/gdkcolorstateprivate.h`
- **Purpose:** Internal representation and dispatch model for color states and color conversion.
- **Important symbols/config:** `GdkColorStateClass` vfunc table (`equal`, `get_convert_to/from`, `get_cicp`, etc.); built-in IDs/macros (`GDK_COLOR_STATE_*`); inline conversion pipeline via `gdk_color_state_convert_color`.
- **Dependencies:** `gdkcicpparamsprivate.h`, `gdkdebugprivate.h`, `gdkmemoryformatprivate.h`, `gdkrgba.h`.
- **Integration role:** Core color-management engine used by render path selection, conversion between spaces, and HDR/linear debug overrides.
- **Risks/study notes:** Static singleton states bypass refcount/free; conversion may fall back via `REC2100_LINEAR`; debug flags (`HDR`, `LINEAR`) can force behavior and complicate test expectations.

## `sources/desktop/gtk/gdk/gdkconfig.h.meson`
- **Purpose:** Generated config header template for backend/renderer compile-time feature macros.
- **Important symbols/config:** `#mesondefine` for windowing (`X11`, `WAYLAND`, `WIN32`, etc.) and rendering (`CAIRO`, `GL`, `VULKAN`).
- **Dependencies:** Meson configure step, GLib header contract guards.
- **Integration role:** Central compile-time capability switchboard consumed by platform/backend-specific code.
- **Risks/study notes:** Behavior differs by build options; always correlate runtime behavior with generated `gdkconfig.h` in the actual build dir.

## `sources/desktop/gtk/gdk/gdkconstructorprivate.h`
- **Purpose:** Cross-compiler abstraction for constructor/destructor functions.
- **Important symbols/config:** `G_HAS_CONSTRUCTORS`, `G_DEFINE_CONSTRUCTOR`, `G_DEFINE_DESTRUCTOR`, MSVC-specific section/pragma/linker include machinery.
- **Dependencies:** Compiler feature detection (`GNUC`, `MSC_VER`, `SUNPRO_C`), `atexit`, GLib symbols used to prevent dead-stripping.
- **Integration role:** Enables auto-run init/teardown hooks for subsystems where explicit initialization isn’t practical.
- **Risks/study notes:** Highly toolchain-sensitive; subtle linker/optimization behavior (especially MSVC WPO) is explicitly worked around here.

## `sources/desktop/gtk/gdk/gdkcontentdeserializer.c`
- **Purpose:** Async deserialization framework from MIME stream to typed `GValue`.
- **Important symbols/config:** Global deserializer registry queue; `GdkContentDeserializer` implements `GAsyncResult`; `gdk_content_deserialize_async/finish`; built-ins for textures/pixbuf/strings/files/colors.
- **Dependencies:** GIO streams/tasks/async APIs, `gdk-pixbuf`, `gdktexture`, content formats builder, optional file transfer portal on Unix non-Apple.
- **Integration role:** Inbound side of clipboard/DnD/content transfer negotiation and conversion.
- **Risks/study notes:** Registry lookup is “last registered wins” (override behavior); callback completion is posted via idle; `notify` stored at registration is not visibly released in this file (lifetime/global cleanup should be checked elsewhere).

## `sources/desktop/gtk/gdk/gdkcontentdeserializer.h`
- **Purpose:** Public API contract for deserializer object and registration/async operations.
- **Important symbols/config:** `GdkContentDeserializeFunc`; getters for mime/type/stream/task data; `return_success/error`; union helpers for content format negotiation.
- **Dependencies:** `gdktypes.h`, GIO async primitives.
- **Integration role:** Extension point for custom MIME→type conversions plus public access to operation context.
- **Risks/study notes:** Callers implementing custom deserializers must always resolve operation via `return_success` or `return_error`.

## `sources/desktop/gtk/gdk/gdkcontentformats.c`
- **Purpose:** Immutable content-format model (`GType` + MIME) and builder utilities for negotiation.
- **Important symbols/config:** `gdk_intern_mime_type`, parse/print/string roundtrip, union/match/contain APIs, builder dedup logic, `GdkFileList` boxed wrapper over `GSList<GFile>`.
- **Dependencies:** GLib boxed types, interned strings, GSList/GString; `g_type_from_name`.
- **Integration role:** Shared negotiation primitive used by content providers, serializers, and deserializers.
- **Risks/study notes:** MIME matching depends on interned pointer identity internally; builder preserves precedence by prepend+reverse logic; refcount is plain integer (not atomic), implying expected single-thread ownership discipline.

## `sources/desktop/gtk/gdk/gdkcontentformats.h`
- **Purpose:** Public declarations for content-format and builder APIs.
- **Important symbols/config:** constructors, parser, union/match/contain methods, `is_empty` (since 4.18), `GdkFileList` boxed APIs.
- **Dependencies:** `gdktypes.h`, GLib `GType`/boxed conventions.
- **Integration role:** Main API for clipboard/DnD format advertisement and matching.
- **Risks/study notes:** `gdk_content_formats_new()` assumes caller provides valid unique MIME list; use builder when unsure.

## `sources/desktop/gtk/gdk/gdkcontentformatsprivate.h`
- **Purpose:** Private bridge exposing serializer/deserializer initialization hooks.
- **Important symbols/config:** `gdk_content_init_serializers()`, `gdk_content_init_deserializers()`.
- **Dependencies:** `gdkcontentformats.h`.
- **Integration role:** Ensures built-in conversion registries are initialized by internal startup paths.
- **Risks/study notes:** Minimal file but central for init ordering of content transfer subsystem.

## `sources/desktop/gtk/gdk/gdkcontentprovider.c`
- **Purpose:** Abstract `GdkContentProvider` base class for supplying clipboard/DnD content.
- **Important symbols/config:** vfuncs (`ref_formats`, `write_mime_type_async/finish`, `get_value`, clipboard attach/detach), properties (`formats`, `storable-formats`), `content-changed` signal.
- **Dependencies:** GObject class system, `GTask`, `GdkContentFormats`, `GdkClipboard`.
- **Integration role:** Outbound content abstraction consumed by clipboard and drag machinery.
- **Risks/study notes:** Default vfuncs return `G_IO_ERROR_NOT_SUPPORTED`; subclasses must implement format/value/mime writing coherently.

## `sources/desktop/gtk/gdk/gdkcontentprovider.h`
- **Purpose:** Public API for `GdkContentProvider` base type.
- **Important symbols/config:** class struct with overridable vfuncs; async write + finish; typed value fetch; format queries.
- **Dependencies:** `gdktypes.h`, GIO async types.
- **Integration role:** Contract for provider subclasses and consumers of provider data.
- **Risks/study notes:** Correct async pairing (`*_async` with matching `*_finish`) is required for error propagation.

## `sources/desktop/gtk/gdk/gdkcontentproviderimpl.c`
- **Purpose:** Built-in concrete content providers: single value, union of providers, and raw bytes by MIME.
- **Important symbols/config:** `gdk_content_provider_new_for_value`, `new_typed`, `new_union`, `new_for_bytes`; union chooses first provider supporting requested MIME.
- **Dependencies:** Base provider API, serializer framework, GIO `GTask`, GLib value collection macros.
- **Integration role:** Default implementation path used by app-facing constructors for clipboard/DnD payloads.
- **Risks/study notes:** `new_union` takes ownership semantics from docs (`transfer full`); `new_typed` warns on `G_VALUE_COLLECT_INIT` errors and intentionally may leak malformed collected value state.

## `sources/desktop/gtk/gdk/gdkcontentproviderimpl.h`
- **Purpose:** Public constructor declarations for built-in provider implementations.
- **Important symbols/config:** typed, value, union, and bytes constructors.
- **Dependencies:** `gdktypes.h`.
- **Integration role:** Convenience creation layer over abstract provider class.
- **Risks/study notes:** `new_union` ordering matters for MIME resolution priority.

## `sources/desktop/gtk/gdk/gdkcontentproviderprivate.h`
- **Purpose:** Private API for clipboard attach/detach lifecycle hooks on content providers.
- **Important symbols/config:** `gdk_content_provider_attach_clipboard`, `detach_clipboard`.
- **Dependencies:** `gdkcontentprovider.h`.
- **Integration role:** Used by clipboard internals to notify providers about binding/unbinding.
- **Risks/study notes:** Not public; subclass behavior must remain stable under repeated attach/detach calls.

## `sources/desktop/gtk/gdk/gdkcontentserializer.c`
- **Purpose:** Async serialization framework from typed `GValue` to MIME byte stream.
- **Important symbols/config:** global serializer registry queue; `GdkContentSerializer` as `GAsyncResult`; built-ins for textures/pixbuf, files, strings, colors; `gdk_content_serialize_async/finish`.
- **Dependencies:** GIO streams/tasks, image loader helpers (`gdk_save_png/tiff/jpeg`), `gdk-pixbuf`, texture internals, optional portal registration.
- **Integration role:** Outbound counterpart to deserializer for clipboard/DnD transfer.
- **Risks/study notes:** “Last registered wins” override policy; some paths spawn worker threads (`serialize_texture_in_thread`) and then splice to output stream; registration `notify` lifecycle should be audited similarly to deserializer side.

## `sources/desktop/gtk/gdk/gdkcontentserializer.h`
- **Purpose:** Public serializer API and extension point.
- **Important symbols/config:** `GdkContentSerializeFunc`; operation getters; task-data helpers; registration and async entrypoints; format union helpers.
- **Dependencies:** `gdktypes.h`, GIO async types.
- **Integration role:** Enables custom type→MIME conversion and consumption by content providers.
- **Risks/study notes:** Serializer callback must eventually call `return_success`/`return_error` exactly once.

## `sources/desktop/gtk/gdk/gdkcursor.c`
- **Purpose:** Implementation of immutable cursor objects (named, texture-based, callback-generated) with fallback chaining.
- **Important symbols/config:** properties (`fallback`, `hotspot-x/y`, `name`, `texture`); constructors `new_from_name/texture/callback`; hashing/equality; `gdk_cursor_get_texture_for_size`.
- **Dependencies:** GObject, `GdkTexture`, i18n macros (for docs/messages), callback type from public header.
- **Integration role:** Core cursor abstraction consumed by surfaces/displays when setting pointer appearance.
- **Risks/study notes:** Equality/hash include callback function+data pointer identity; callback cursors can fail by returning `NULL` and rely on fallback chain.

## `sources/desktop/gtk/gdk/gdkcursor.h`
- **Purpose:** Public cursor API declarations and callback contract for dynamic cursor textures.
- **Important symbols/config:** constructor APIs, getters, `GdkCursorGetTextureCallback`, availability annotations (`new_from_callback` since 4.16).
- **Dependencies:** `gdktypes.h`.
- **Integration role:** App-facing cursor creation and inspection interface.
- **Risks/study notes:** Hotspot must be inside texture bounds for texture-based constructor.

## `sources/desktop/gtk/gdk/gdkcursorprivate.h`
- **Purpose:** Private cursor struct/class definitions and internal helpers.
- **Important symbols/config:** internal fields (`callback`, `data`, `destroy`), `gdk_cursor_hash/equal`, `gdk_cursor_get_texture_for_size`.
- **Dependencies:** public cursor header plus GObject type macros.
- **Integration role:** Backend/internal code can inspect full cursor internals and resolve size-specific textures.
- **Risks/study notes:** Private API assumes callers manage callback-produced textures and output dimensions correctly.

## `sources/desktop/gtk/gdk/gdkdebugprivate.h`
- **Purpose:** Internal debug/feature flag definitions and logging/debug-check macros.
- **Important symbols/config:** `GdkDebugFlags`, `GdkFeatures`, global `_gdk_debug_flags`, `GDK_DEBUG_CHECK` and display-scoped variants, `gdk_parse_debug_var`.
- **Dependencies:** GLib stdio wrappers, `gdktypes.h`.
- **Integration role:** Central runtime debug gating used across subsystems (including color-state HDR/linear toggles).
- **Risks/study notes:** Flags affect behavior, not only logging (e.g., some paths branch on debug flags), so tests should pin debug env.

## `sources/desktop/gtk/gdk/gdkdevice.c`
- **Purpose:** Abstract input-device implementation: properties, axis metadata, coordinate translation, grabbing, and keyboard state queries.
- **Important symbols/config:** `GdkAxisInfo`, extensive `GObject` properties, signals (`changed`, `tool-changed`), private helpers `_gdk_device_add_axis`, translation helpers, grab/ungrab plumbing.
- **Dependencies:** `gdkdeviceprivate.h`, display/keymap/tool/seat internals, `math.h`, GObject.
- **Integration role:** Core device layer underpinning pointer/touch/pen/keyboard behavior across backends.
- **Risks/study notes:** Axis translation logic handles many edge cases (resolution zero workaround), but `_gdk_device_translate_axis` does not guard against zero axis width explicitly; grab path relies on backend vfunc correctness plus display serial bookkeeping.

## `sources/desktop/gtk/gdk/gdkdevice.h`
- **Purpose:** Public API for `GdkDevice` and related input-source/time-coordinate types.
- **Important symbols/config:** `GdkInputSource` enum, `GdkTimeCoord`, getters for identity/seat/tool/states/layout info/timestamp.
- **Dependencies:** `gdktypes.h`, `gdkdevicetool.h`, `gdkenums.h`.
- **Integration role:** App-facing device introspection interface used in event/input handling code.
- **Risks/study notes:** Many keyboard-related getters are only meaningful for keyboard sources and otherwise return neutral defaults.

## `sources/desktop/gtk/gdk/gdkdevicepad.c`
- **Purpose:** `GdkDevicePad` interface method dispatch wrappers.
- **Important symbols/config:** `gdk_device_pad_get_n_groups`, `get_group_n_modes`, `get_n_features`, `get_feature_group`; `G_DEFINE_INTERFACE`.
- **Dependencies:** `gdkdevicepadprivate.h` interface vtable, `gdkdeviceprivate.h`.
- **Integration role:** Common abstraction for tablet-pad hardware capability queries.
- **Risks/study notes:** Thin wrappers assume backend implements iface methods; input validation is basic (e.g., nonnegative indices).

## `sources/desktop/gtk/gdk/gdkdevicepad.h`
- **Purpose:** Public declarations for tablet-pad interface and feature enum.
- **Important symbols/config:** `GdkDevicePadFeature` (`BUTTON`, `RING`, `STRIP`) and query APIs.
- **Dependencies:** `gdktypes.h`.
- **Integration role:** Exposes pad grouping/mode/feature metadata to applications and higher-level toolkit layers.
- **Risks/study notes:** Consumers should treat returned group indices defensively (`-1` for invalid/unsupported mappings).

## `sources/desktop/gtk/gdk/gdkdevicepadprivate.h`
- **Purpose:** Private interface definition for backend implementations of `GdkDevicePad`.
- **Important symbols/config:** `GdkDevicePadInterface` vfunc signatures, `GDK_DEVICE_PAD_GET_IFACE`.
- **Dependencies:** public `gdkdevicepad.h`.
- **Integration role:** Backend contract for implementing pad feature/group/mode reporting.
- **Risks/study notes:** ABI-sensitive private vtable; backend and core must stay aligned on semantics of group and feature indices.

