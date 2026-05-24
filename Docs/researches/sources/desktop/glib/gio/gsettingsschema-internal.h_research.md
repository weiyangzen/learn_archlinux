# Research: sources/desktop/glib/gio/gsettingsschema-internal.h

Source group: `group-009773-fcf4aca11ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gsettings.c`
- **Purpose:** Core `GSettings` object implementation: schema-backed get/set APIs, signal fan-out, delay-apply mode, property binding, and `GAction` bridge.
- **Important symbols/config:** `GSettingsPrivate` (`main_context`, `backend`, `schema`, `path`); signals `changed`, `change-event`, `writable-changed`, `writable-change-event`; constructors (`g_settings_new*`); delay API (`g_settings_delay/apply/revert`); binding machinery (`GSettingsBinding`); action adapter (`GSettingsAction`).
- **Dependencies:** `gsettingsbackendinternal.h` for backend IO/watch; `gsettingsschema-internal.h` for key metadata/range/enum/flags; `gsettings-mapping.h` for default property↔variant conversions; `gdelayedsettingsbackend.h` for buffered writes; `gaction.h`.
- **Integration role:** Main consumer-facing layer over schema + backend; translates backend notifications into per-key signals and typed convenience APIs; ties settings to UI objects and actions.
- **Risks:** Hard aborts via `g_error()` for missing schema/path mismatches and invalid “must-succeed” mapping paths; fixed `GQuark quarks[256]` buffer in batched key-change path; delayed backend swap can race with queued notifications (explicitly tolerated).
- **Study notes:** Read in this order: object construction/validation → backend read/write helpers → typed APIs → delay-apply switch → bind/bind_writable lifecycle (`qdata` ownership) → `g_settings_create_action()` behavior for boolean toggle vs parameterized actions.

## `sources/desktop/glib/gio/gsettings.h`
- **Purpose:** Public `GSettings` API surface and ABI contract.
- **Important symbols/config:** Type macros, `GSettingsClass` virtual signal handlers, constructor/get/set/reset/child/writable APIs, bind APIs and `GSettingsBindFlags`, mapping callback typedefs, version/deprecation annotations.
- **Dependencies:** Publicly depends on `gio/gsettingsschema.h`, `gio/giotypes.h`, and GObject ABI conventions.
- **Integration role:** Stable interface apps and libraries compile against; exposes high-level settings operations while hiding backend/schema internals.
- **Risks:** Deprecated properties/APIs (`schema`, `list_keys`, old range APIs) can confuse callers; `G_SETTINGS_BIND_INVERT_BOOLEAN` valid for `bind()` but not `bind_with_mapping()`.
- **Study notes:** Treat this header as canonical API matrix and version gate map; cross-check behavior in `gsettings.c`.

## `sources/desktop/glib/gio/gsettingsbackend.c`
- **Purpose:** Abstract backend base implementation and notification dispatch framework for settings storage engines.
- **Important symbols/config:** `GSettingsBackendPrivate` watch list + mutex; `GSettingsBackendWatch` (weak target ref + context + vtable); dispatch helpers (`g_settings_backend_dispatch_signal()`), key/path validators, tree flattening helpers, default backend singleton loader.
- **Dependencies:** `gsettingsbackendinternal.h`, `giomodule-priv.h` extension-point loading, `gsimplepermission.h`.
- **Integration role:** Backend-facing contract used by concrete backends (dconf/memory/keyfile/etc.) and by `GSettings` for reads/writes/writability/subscriptions.
- **Risks:** Concurrency complexity around weak refs + lock + cross-context invocation; `origin_tag` semantics become unreliable across thread-context dispatch (documented caveat); assert on unexpected weak-notify removal path.
- **Study notes:** Focus on watch lifecycle (`watch`/`unwatch`), signal delivery model, and default backend singleton semantics (`g_settings_has_backend`, lazy sync).

## `sources/desktop/glib/gio/gsettingsbackend.h`
- **Purpose:** Public backend extension API for third-party `GSettingsBackend` implementations.
- **Important symbols/config:** `GSettingsBackendClass` vfuncs (`read`, `write`, `write_tree`, `reset`, `get_writable`, subscription/sync/permission, `read_user_value`); extension point name `gsettings-backend`; helper notification functions.
- **Dependencies:** Requires `G_SETTINGS_ENABLE_BACKEND` (or `GIO_COMPILATION`) to include; built on GObject types from `giotypes.h`.
- **Integration role:** Plugin contract for alternative storage backends; used by backend modules loaded via GIO extension system.
- **Risks:** Explicitly weaker stability guarantees than normal GIO public API; implementers must match strict signal/write semantics from backend docs.
- **Study notes:** Pair with `gsettingsbackend.c` to understand required behavior vs convenience wrappers.

## `sources/desktop/glib/gio/gsettingsbackendinternal.h`
- **Purpose:** Internal bridge between `GSettings` and backend internals.
- **Important symbols/config:** `GSettingsListenerVTable` callback set; internal wrappers for read/write/reset/writability/subscribe/watch/sync; internal type getters for built-in backends.
- **Dependencies:** Includes public `gsettingsbackend.h` plus private internal-only contracts.
- **Integration role:** Enables `gsettings.c` to register backend listeners and call backend operations without exposing internals publicly.
- **Risks:** Internal ABI only; misuse of listener callbacks or lifetime rules can break dispatch safety.
- **Study notes:** Treat as glue layer documentation for how backend events are expected to reach `GSettings`.

## `sources/desktop/glib/gio/gsettingsschema-internal.h`
- **Purpose:** Internal schema-key representation and helper API definitions.
- **Important symbols/config:** `struct _GSettingsSchemaKey` fields for type/range/default/enum-flags metadata, translated default parsing data (`unparsed`, `lc_char`), desktop overrides; helper funcs for init/clear/type/range/default/enum/flags conversions.
- **Dependencies:** Public `gsettingsschema.h`; `strinfo`-encoded enum/choice metadata consumed in implementation.
- **Integration role:** Shared internal contract used by `gsettings.c` and `gsettingsschema.c` for key-level validation and coercion.
- **Risks:** Internal struct layout is tightly coupled to parser/compiled-schema encoding; not safe for external use.
- **Study notes:** Understand this struct before reading enum/flags and range-fixup paths in implementation.

## `sources/desktop/glib/gio/gsettingsschema.c`
- **Purpose:** Implements schema sources, schema lookup/introspection, key parsing/validation, translated/per-desktop defaults, and enum/flags/range logic.
- **Important symbols/config:** `GSettingsSchemaSource` chain (`parent`, `directory`, `gvdb table`); global source init via `XDG_*` + optional `GSETTINGS_SCHEMA_DIR` (blocked for setuid); schema lookup with optional `extends`; text table parser for summary/description localization; key opcode parsing (`l/e/f/c/r/d`).
- **Dependencies:** GVDB reader (`gvdb-reader.h`), GLib locale/gettext, internal `strinfo.c`, public `gsettings.h` for deprecated list APIs.
- **Integration role:** Supplies runtime schema metadata consumed by `GSettings`; enforces key existence/type/range and fallback default behavior.
- **Risks:** Missing key lookup is fatal (`g_error` in `g_settings_schema_get_value`); summary/description retrieval is intentionally slow (parses XML files); one-time caching of `XDG_CURRENT_DESKTOP` means later env changes won’t apply.
- **Study notes:** Key flow is `schema_source_lookup()` → `g_settings_schema_key_init()` → type/range/default helpers; range/default behavior here directly controls runtime safety and fallback semantics in `gsettings.c`.

## `sources/desktop/glib/gio/gsettingsschema.h`
- **Purpose:** Public schema and schema-key introspection API.
- **Important symbols/config:** Boxed types (`GSettingsSchemaSource`, `GSettingsSchema`, `GSettingsSchemaKey`), source creation/lookup/listing APIs, key introspection APIs (`get_default_value`, `get_range`, `range_check`, summary/description, list keys/children).
- **Dependencies:** GObject + GIO visibility macros; consumed by apps/tools and by `GSettings` constructors.
- **Integration role:** Public metadata interface for tools, plugin systems, and advanced runtime schema loading.
- **Risks:** Some APIs are introspection-oriented and expensive (especially summary/description); callers may confuse schema defaults with effective backend defaults/policies.
- **Study notes:** Use this header for sanctioned schema introspection; use internal header only when working inside GIO itself.

