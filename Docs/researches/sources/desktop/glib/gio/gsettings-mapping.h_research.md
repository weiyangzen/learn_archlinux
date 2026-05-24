# Research: sources/desktop/glib/gio/gsettings-mapping.h

Source group: `group-009772-fb95ddb083ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/gresource.c`
- **Purpose:** Core `GResource` runtime: load compiled resource bundles (GVDB format), lookup/open/enumerate entries, global registration, static-resource lazy init, and filesystem overlay support via `G_RESOURCE_OVERLAYS`.
- **Important symbols/config:** `GResource` (boxed type, refcounted), `g_resource_*` per-resource APIs, `g_resources_*` process-global APIs, `G_RESOURCE_ERROR` quark, `G_RESOURCE_FLAGS_COMPRESSED`, `GStaticResource` lazy list, `GRWLock resources_lock`.
- **Dependencies:** `gvdb-reader` for bundle table access; `GVariant` payload parsing; `GMemoryInputStream` + `GZlibDecompressor`/`GConverterInputStream` for stream decode; GLib atomics/locks; filesystem APIs for overlays.
- **Integration role:** Backend for `resource:///` access and generated `glib-compile-resources` code (`g_static_resource_init/fini/get_resource`), used across GTK/GIO consumers that load UI/CSS/icons/etc from binary resources.
- **Risks:** Overlay parsing is strict but environment-driven; invalid segments only log and ignore. Overlay bypass is disabled for setuid (good), but normal processes can shadow resources unexpectedly. Decompression failure maps to internal error. Lifetime pitfalls if clients keep raw pointers past library unload.
- **Study notes:** `do_lookup()` is hot-path optimized and trims trailing `/`; non-compressed entries store a trailing NUL not counted in returned size; lazy static registration avoids malloc/lock-heavy work in constructors.

## FILE: `sources/desktop/glib/gio/gresource.dtd`
- **Purpose:** DTD for resource manifest XML consumed by `glib-compile-resources`.
- **Important symbols/config:** Root `<gresources>` with `<gresource prefix=...>` and `<file>` entries; file attrs: `alias`, `compressed`, `preprocess`.
- **Dependencies:** XML validator/parser in build tooling.
- **Integration role:** Compile-time schema contract for resource bundle generation.
- **Risks:** `preprocess` values are fixed enum (`xml-stripblanks|to-pixdata|json-stripblanks`), so newer preprocessors require DTD update.
- **Study notes:** `prefix` is `#IMPLIED` in DTD, so semantic validation (e.g., desired namespace layout) is largely tool-side.

## FILE: `sources/desktop/glib/gio/gresource.h`
- **Purpose:** Public API declarations for `GResource`, global registry APIs, and `GStaticResource` hooks used by generated code.
- **Important symbols/config:** `G_TYPE_RESOURCE`, `G_RESOURCE_ERROR`, API availability macros (`GIO_AVAILABLE_IN_2_32`, `..._2_84`), `g_resource_has_children()` and `g_resources_has_children()`.
- **Dependencies:** `gio/giotypes.h`, GLib type system, GIO stream/bytes/error types.
- **Integration role:** Stable ABI surface used by apps/libs and generated resource C code.
- **Risks:** `GStaticResource` struct is exposed but marked private-in-practice; external misuse can break lazy registration invariants.
- **Study notes:** Include guard enforces inclusion through `<gio/gio.h>` unless compiling GIO itself.

## FILE: `sources/desktop/glib/gio/gresourcefile.c`
- **Purpose:** Implements `resource://` as a `GFile` backend (`GResourceFile`), including query/info/enumeration/read and a `GFileInputStream` wrapper.
- **Important symbols/config:** `_g_resource_file_new()`, URI/path canonicalization (`canonicalize_filename`), `GFileIface` ops, `GResourceFileEnumerator`, `GResourceFileInputStream`, dummy `GFileMonitor`.
- **Dependencies:** `g_resources_*` APIs for data access; `GFileInfo`/attribute matcher internals; `g_content_type_guess()`; `GSeekable` forwarding for stream operations.
- **Integration role:** Bridges generic GIO file APIs to in-memory resource namespace, enabling consumers to treat `resource:///...` like files.
- **Risks:** No real filesystem semantics (non-native, read-only, monitor is non-functional stub). Content-type probing may force full resource load (notably for compressed resources). Canonicalization logic is custom and worth fuzzing for odd paths.
- **Study notes:** Directory detection prefers `g_resources_has_children()`; errors are translated from `G_RESOURCE_ERROR_*` to `G_IO_ERROR_*` for file API consistency.

## FILE: `sources/desktop/glib/gio/gresourcefile.h`
- **Purpose:** Internal header for resource-file backend type and constructor.
- **Important symbols/config:** `_g_resource_file_get_type()`, `_g_resource_file_new(const char *uri)`, type macros for `GResourceFile`.
- **Dependencies:** `gio/giotypes.h` and GObject type machinery.
- **Integration role:** Private linkage between URI dispatcher and backend implementation.
- **Risks:** Private API (`_g_*`) should not be used externally; ABI not guaranteed.
- **Study notes:** Minimal surface indicates most behavior is intentionally hidden in `.c`.

## FILE: `sources/desktop/glib/gio/gsandbox.c`
- **Purpose:** Detects whether process runs in known sandbox types (Flatpak or Snap).
- **Important symbols/config:** `glib_get_sandbox_type()`, `is_flatpak()` checks `/.flatpak-info`, `is_snap()` checks `$SNAP/meta/snap.yaml` and `confinement:` key; ignores `classic` snaps.
- **Dependencies:** GLib file/env helpers (`g_file_test`, `g_file_get_contents`, `g_getenv`, `g_build_filename`).
- **Integration role:** Central runtime probe for portal/sandbox-aware behavior elsewhere in GIO/GLib stack.
- **Risks:** Heuristic detection can miss future sandbox variants; blocking file I/O at first call; Snap YAML parse is line-prefix based and assumes straightforward formatting.
- **Study notes:** `G_PORTAL_SUPPORT_TEST` branch rewires Flatpak probe to runtime dir for testing.

## FILE: `sources/desktop/glib/gio/gsandbox.h`
- **Purpose:** Declares sandbox enum and detection API.
- **Important symbols/config:** `GSandboxType` (`UNKNOWN`, `FLATPAK`, `SNAP`), `glib_get_sandbox_type()`.
- **Dependencies:** `<gio.h>`.
- **Integration role:** Shared contract for callers needing sandbox classification.
- **Risks:** `UNKNOWN` conflates “not sandboxed” and “sandbox type unsupported”.
- **Study notes:** Comments explicitly state extensibility of enum semantics over time.

## FILE: `sources/desktop/glib/gio/gschema.dtd`
- **Purpose:** DTD for GSettings schema XML (`*.gschema.xml`).
- **Important symbols/config:** `schemalist/schema/key/child/override`, enum/flags/value definitions, key constraints (`type|enum|flags` exclusivity), range/choices/aliases/default localization attrs.
- **Dependencies:** Schema compiler/validator (`glib-compile-schemas`) and XML tooling.
- **Integration role:** Formal grammar for GSettings metadata consumed at build/install time.
- **Risks:** DTD comments capture semantic constraints that plain DTD cannot fully enforce; true validation still requires compiler logic.
- **Study notes:** Supports schema inheritance (`extends`) and relocatable/collection patterns (`path`, `list-of`).

## FILE: `sources/desktop/glib/gio/gschema.its`
- **Purpose:** ITS rules defining what parts of GSettings schema XML are translatable and how gettext should extract them.
- **Important symbols/config:** Translate `summary`, `description`, and `default[@l10n]`; map `default[@context]` to `msgctxt`; trim spaces in default; disable escaping for extracted strings.
- **Dependencies:** Gettext ITS extraction pipeline.
- **Integration role:** Ensures schema-localized strings are correctly harvested into PO catalogs.
- **Risks:** Misconfigured rules can silently drop translatable strings or produce wrong contexts.
- **Study notes:** Explicitly marks root `schemalist` non-translatable.

## FILE: `sources/desktop/glib/gio/gschema.loc`
- **Purpose:** ITS locating rules binding `*.gschema.xml` to `gschema.its`.
- **Important symbols/config:** `locatingRule name="GSettings" pattern="*.gschema.xml"` with `documentRule localName="schemalist" target="gschema.its"`.
- **Dependencies:** Gettext/ITS locator support.
- **Integration role:** Entry point that activates the translation rules for schema files.
- **Risks:** Filename/localName mismatches prevent rule application.
- **Study notes:** Very small but critical glue for i18n extraction workflow.

## FILE: `sources/desktop/glib/gio/gseekable.c`
- **Purpose:** Implements `GSeekable` interface wrapper functions and docs.
- **Important symbols/config:** `G_DEFINE_INTERFACE(GSeekable, ...)`; dispatchers: `g_seekable_tell/can_seek/seek/can_truncate/truncate`.
- **Dependencies:** Interface vfuncs provided by concrete stream classes; `GCancellable`/`GError` conventions.
- **Integration role:** Shared abstraction for seek/truncate-capable input/output streams.
- **Risks:** Wrapper assumes vfunc presence from implementers; bad implementers can violate semantics (negative offsets, fixed-size behavior).
- **Study notes:** Behavior model is documented against POSIX `lseek()` for fixed vs resizable streams.

## FILE: `sources/desktop/glib/gio/gseekable.h`
- **Purpose:** Public interface definition for seekable streams.
- **Important symbols/config:** `GSeekableIface` vtable (`tell`, `can_seek`, `seek`, `can_truncate`, `truncate_fn`), type/check macros, exported wrapper prototypes.
- **Dependencies:** GIO type system and `GSeekType`, `GCancellable`, `GError`.
- **Integration role:** Contract implemented by stream classes and consumed by generic code.
- **Risks:** ABI-sensitive interface; changing vtable layout would be breaking.
- **Study notes:** Includes TODO note for async seek/truncate extension.

## FILE: `sources/desktop/glib/gio/gsettings-mapping.c`
- **Purpose:** Default bidirectional mapping between `GValue` and `GVariant` for `g_settings_bind*` style operations.
- **Important symbols/config:** `g_settings_set_mapping()`, `g_settings_get_mapping()`, `g_settings_mapping_is_compatible()` plus integer/float/unsigned helpers.
- **Dependencies:** GObject type system (`GValue`, enum/flags classes), `GVariant` type APIs/builders/parsers.
- **Integration role:** Core conversion layer so settings backends (variant-typed) can bind to object properties (GValue-typed).
- **Risks:** Numeric narrowing may set value then report incompatibility boundary checks; enum/flags nick lookup failures warn and fail mapping; unsupported type pairs trigger `g_critical`.
- **Study notes:** Flags are represented as `as` (string array of nicknames); enums as single string nick; bytestring maps to C string on get path.

## FILE: `sources/desktop/glib/gio/gsettings-mapping.h`
- **Purpose:** Declares mapping helpers used internally by GSettings binding code.
- **Important symbols/config:** Prototypes for set/get mapping and compatibility check.
- **Dependencies:** `<glib-object.h>`.
- **Integration role:** Small internal API boundary for conversion logic.
- **Risks:** Caller must ensure `GValue` initialized to target type before get-mapping.
- **Study notes:** `user_data` parameter is present for callback signature compatibility though unused in default implementation.

## FILE: `sources/desktop/glib/gio/gsettings-tool.c`
- **Purpose:** CLI implementation of `gsettings` utility (`list/get/set/reset/monitor/...`).
- **Important symbols/config:** Global command context (`global_schema_source/settings/schema/key/value`), command handlers, `--schemadir`, schema:path parsing, relocatable schema checks, help/usage generator.
- **Dependencies:** High-level GSettings APIs (`GSettings`, `GSettingsSchema*`), GLib main loop for monitor mode, i18n setup (`gettext`, locale), `g_variant_parse/print`.
- **Integration role:** User-facing admin/debug tool for schema introspection and runtime key management.
- **Risks:** Argument/command dispatch is manual and global-state driven; monitor loops forever by design; `set` parsing heuristics for bare strings can surprise users if they intended variant syntax.
- **Study notes:** `list-recursively` avoids duplicate traversal of non-relocatable child schemas when run from top-level; errors are explicit for invalid schema/path/key combinations.

