# Research: sources/multimedia/pipewire/spa/plugins/alsa/acp/conf-parser.h

Source group: `group-025571-9cefa1725946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/conf-parser.c`
- **Purpose:** Implements a line-oriented config parser used by ACP/PulseAudio-style ALSA card profile code, including `.include` support, section handling, and optional `filename.d/*.conf` cascading.
- **Important symbols/config:** `pa_config_parse()`, `parse_line()`, `normal_assignment()`, `proplist_assignment()`, `pa_config_parse_int/unsigned/size/bool/not_bool/string`; special section name `"Properties"` toggles proplist mode.
- **Dependencies:** `conf-parser.h` types, `compat.h` helpers (`pa_assert`, string helpers, alloc wrappers, logging), `pa_proplist` API, C stdio/dir APIs, platform-specific file enumeration (`scandir` or Win32 `FindFirstFile`).
- **Integration role:** Central dispatcher from textual config keys to parser callbacks in `pa_config_item` tables; used by higher ACP modules to map config into typed fields and proplist metadata.
- **Risks/edge cases:** Unknown keys and malformed lines are hard errors; recursive `.include` has no explicit cycle detection; `.d` parse errors are ignored at call site (return values not checked in loop); fixed `buf[4096]` truncation risk for very long lines.
- **Study notes:** Flow is: read line -> strip comments/whitespace -> handle include/section/assignment -> route to item parser or proplist; proplist is parsed into a temporary list then merged with `PA_UPDATE_REPLACE`.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/conf-parser.h`
- **Purpose:** Public interface for the ACP config parser and generic value parsers.
- **Important symbols/config:** `pa_config_item` (lvalue, parse callback, data pointer, optional section), `pa_config_parser_state`, `pa_config_parse(...)`, and typed parsers (`_int`, `_unsigned`, `_size`, `_bool`, `_not_bool`, `_string`).
- **Dependencies:** `compat.h`, `stdio.h`, `stdbool.h`; references `pa_proplist` and ACP utility types via included compatibility layer.
- **Integration role:** Contract between config-consuming modules and `conf-parser.c`; modules provide a terminated `pa_config_item` table and receive parsed state via callback.
- **Risks/edge cases:** Sentinel termination requirement (“parse field NULL-terminated table”) is critical; misuse can cause out-of-bounds iteration in caller-provided tables.
- **Study notes:** Header comments document `.d` include semantics and strict behavior of `"Properties"` depending on whether `proplist` arg is NULL.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/device-port.h`
- **Purpose:** Defines ACP device port model (metadata, availability, profile/device associations) and constructor/update APIs.
- **Important symbols/config:** `pa_device_port_type_t` enum, `struct pa_device_port`, `pa_device_port_new_data` builder helpers, `pa_device_port_new/free`, `pa_device_port_set_available`.
- **Dependencies:** `compat.h`; uses ACP/Pulse types like `acp_port`, `pa_card`, `pa_available_t`, `pa_direction_t`, `pa_proplist`, `pa_hashmap`, `pa_dynarray`.
- **Integration role:** Core abstraction linking hardware-facing port concepts to profile selection and routing logic in ACP.
- **Risks/edge cases:** Ownership is split across multiple containers (`profiles`, `prof`, `devices`) and callback-based cleanup (`impl_free`), so lifetime coordination is error-prone if callers violate conventions.
- **Study notes:** `PA_DEVICE_PORT_DATA(p)` macro exposes opaque per-port extension storage via `user_data`; useful for backend-specific state.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/dynarray.h`
- **Purpose:** Lightweight dynamic array wrapper storing `void*` items with optional per-item free callback.
- **Important symbols/config:** `pa_dynarray`, `pa_dynarray_init/new/free`, `append`, `insert_by_index`, `remove_by_index`, `remove_by_data`, `size`, `PA_DYNARRAY_FOREACH`.
- **Dependencies:** `compat.h` for `pa_array` primitives and callback typedefs; standard `calloc/free`, errno constants for return codes.
- **Integration role:** Utility container used across ACP structs (e.g., device/profile lists) when simple ordered pointer storage is sufficient.
- **Risks/edge cases:** No bounds growth policy control beyond underlying `pa_array`; remove/insert are O(n); API assumes single-threaded access; callback misuse can double-free shared pointers.
- **Study notes:** Removes call `free_cb` before deleting slot; this is ownership-bearing behavior and must match insertion ownership expectations.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/hashmap.h`
- **Purpose:** Simple hashmap-like associative container implemented on top of linear `pa_array` storage.
- **Important symbols/config:** `pa_hashmap_new/new_full/free`, `put/get/remove/remove_and_free`, `iterate`, `size/isempty`, `PA_HASHMAP_FOREACH` macros.
- **Dependencies:** `array.h` (`pa_array` helpers), function pointers for hash/compare and optional key/value destructors.
- **Integration role:** Generic key->value map for ACP internals (profiles, lookup tables) where compact inline implementation is preferred over external dependency.
- **Risks/edge cases:** `hash_func` is stored but not used for lookup (search is linear via `compare_func`), so performance is O(n); tombstone slots (`key==NULL`) persist until full reset; no thread safety.
- **Study notes:** `remove()` frees key (if configured) but returns value without freeing; `remove_and_free()` handles value cleanup path.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/idxset.h`
- **Purpose:** Indexed set container storing unique pointers, with optional string/pointer hash+compare helpers.
- **Important symbols/config:** `PA_IDXSET_INVALID`, `pa_idxset_new/free/put`, search/iteration (`first/next/last`), membership and set-relation helpers (`contains`, `issubset`, etc.).
- **Dependencies:** `array.h`, standard string compare, callback typedefs from compatibility layer.
- **Integration role:** Provides stable-ish integer index handles alongside uniqueness checks; useful for ACP collections that need both lookup and index-based traversal.
- **Risks/edge cases:** Like `hashmap`, hash function is not used for accelerated lookup; linear scans dominate; sparse/tombstone behavior can leave holes; some reverse iteration helpers rely on careful index initialization.
- **Study notes:** `pa_idxset_put` returns `-1` if already present but still writes existing index to `idx` when requested, which callers may rely on.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/llist.h`
- **Purpose:** Macro-based doubly linked list utility copied from PulseAudio style.
- **Important symbols/config:** `PA_LLIST_HEAD`, `PA_LLIST_FIELDS`, `PA_LLIST_PREPEND`, `PA_LLIST_REMOVE`, `PA_LLIST_INSERT_AFTER`, iteration macros.
- **Dependencies:** Assertion macro `pa_assert` from broader ACP/Pulse compatibility environment.
- **Integration role:** Zero-overhead intrusive list operations for ACP objects that embed `next/prev`.
- **Risks/edge cases:** Macro APIs are type-safe only by convention; misuse can silently corrupt links; no runtime bounds/ownership protection beyond assertions.
- **Study notes:** `PA_LLIST_FIND_HEAD` walks `prev` pointers from any node; useful when only interior node pointer is available.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/meson.build`
- **Purpose:** Build definition for ACP static library within PipeWire SPA ALSA plugin tree.
- **Important symbols/config:** `acp_sources` includes `conf-parser.c` plus ACP core files; compile flags `-DHAVE_ALSA_UCM`, `-DHAVE_READLINK`; outputs `static_library('acp')` and `acp_dep`.
- **Dependencies:** Meson deps `spa_dep`, `alsa_dep`, `mathlib`; include dirs `configinc`, `includes_inc`.
- **Integration role:** Ensures parser and supporting ACP modules are compiled and linkable as a reusable dependency for higher plugin targets.
- **Risks/edge cases:** Feature macros are hard-enabled here; if platform/toolchain lacks expected functionality, compile/runtime divergence may appear in conditional code paths.
- **Study notes:** `acp_dep` abstraction suggests downstream Meson targets consume ACP via declared dependency rather than listing sources directly.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/proplist.h`
- **Purpose:** Inline property-list implementation (string key/value store) and update/merge utilities.
- **Important symbols/config:** `pa_proplist`, common property key macros (`PA_PROP_DEVICE_*`), CRUD functions (`sets`, `unset`, `gets`), formatted set (`setf`), `pa_update_mode_t`, dict conversion helpers.
- **Dependencies:** `array.h`, `acp.h`, stdio/varargs/errno/string allocation helpers (`strdup`, `vasprintf`).
- **Integration role:** Shared metadata carrier across ACP entities and config parsing (`conf-parser.c` “Properties” section merges into this type).
- **Risks/edge cases:** All operations are linear scans; potential allocation failure handling is minimal (`sets` always returns 0, assumes `strdup` success); `pa_proplist_as_dict` exposes internal storage directly, so lifetime coupling is strict.
- **Study notes:** `PA_UPDATE_SET/MERGE/REPLACE` semantics are central when combining base config with overrides from includes or `.d` fragments.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/volume.h`
- **Purpose:** Inline software volume math and channel-volume helpers using PulseAudio-compatible scaling.
- **Important symbols/config:** `pa_volume_t`, constants (`PA_VOLUME_MUTED`, `PA_VOLUME_NORM`, `PA_VOLUME_MAX`), conversions (`linear<->dB`, `sw_volume<->linear/dB`), `pa_cvolume` ops, multiply/divide helpers.
- **Dependencies:** `<math.h>` and compatibility macros/types (`PA_CLAMP_UNLIKELY`, `PA_CHANNELS_MAX`, `pa_channel_map`, logging).
- **Integration role:** Common DSP-adjacent utility layer for ACP/ALSA mixer control paths that need consistent volume transformations and per-channel operations.
- **Risks/edge cases:** Nonlinear cubic mapping (`f^3` / `cbrt`) is intentional but easy to misinterpret; clipping logs warnings but still clamps; division by muted volume returns 0 by design.
- **Study notes:** `pa_sw_volume_multiply/divide` perform integer math with rounding and saturation, preserving deterministic behavior across platforms.

