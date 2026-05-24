# Research: sources/multimedia/pipewire/spa/include/spa/param/port-config-types.h

Source group: `group-025556-842fb8e76514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/buffers-types.h`
- **Purpose:** Runtime type metadata (`spa_type_info`) for `ParamMeta`, `ParamIO`, and `ParamBuffers` pod object fields.
- **Important symbols/config:** `spa_type_param_meta`, `spa_type_param_io`, `spa_type_param_buffers`; string bases like `SPA_TYPE_INFO_PARAM_BUFFERS_BASE` and `...BLOCK_INFO_BASE`.
- **Dependencies/integration:** Depends on enum IDs from [`buffers.h`] and base registries from `param-types.h`/`node/type-info.h`; used by introspection/debug/type-name mapping layers.
- **Risks/study notes:** `static const` tables in headers are duplicated per translation unit (normal for SPA headers). Keep enum↔type-table entries synchronized with `buffers.h` to avoid stale tooling output.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/buffers.h`
- **Purpose:** Declares parameter field enums for buffer negotiation (`ParamBuffers`, `ParamMeta`, `ParamIO`).
- **Important symbols/config:** `enum spa_param_buffers`, `enum spa_param_meta`, `enum spa_param_io`; semantic comments define expected pod value types (Int/Id/flags masks).
- **Dependencies/integration:** Included via `param.h`; IDs are consumed by builders/parsers and reflected in `buffers-types.h`.
- **Risks/study notes:** ABI-sensitive numeric ordering; appending is safe, reordering is not. `metaType`/`dataType` are masks: callers must treat them as bitsets, not scalar enums.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/dict-types.h`
- **Purpose:** Type-info table for `SPA_TYPE_OBJECT_ParamDict`.
- **Important symbols/config:** `SPA_TYPE_INFO_PARAM_Dict`, `spa_type_param_dict` with `SPA_PARAM_DICT_info` as `SPA_TYPE_Struct`.
- **Dependencies/integration:** Bridges `dict.h` enum IDs with generic type registry (`spa_type_param`).
- **Risks/study notes:** Structure shape is not encoded here beyond “Struct”; parsing correctness relies on `dict-utils.h` conventions.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/dict-utils.h`
- **Purpose:** Inline helpers to compare/build/parse `ParamDict` objects and unpack dict items.
- **Important symbols/config:** `spa_param_dict_compare`, `spa_param_dict_build_dict`, `spa_param_dict_build_info`, `spa_param_dict_parse`, `spa_param_dict_info_parse`.
- **Dependencies/integration:** Uses pod builder/parser APIs and `spa_dict`; `SPA_POD_PROP_FLAG_HINT_DICT` marks human/semantic dict intent.
- **Risks/study notes:** `info_parse` requires caller-managed item buffer and two-pass usage (`items==NULL` to size). Returned key/value pointers reference pod memory; lifetime must outlive use.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/dict.h`
- **Purpose:** Defines `ParamDict` field IDs and lightweight holder struct.
- **Important symbols/config:** `enum spa_param_dict` (`SPA_PARAM_DICT_info`), `struct spa_param_dict_info { const struct spa_pod *info; }`.
- **Dependencies/integration:** ID consumed by `dict-types.h` and parse/build helpers in `dict-utils.h`.
- **Risks/study notes:** `info` is opaque pod payload; consumers must parse exact `(n_items, key/value...)` convention consistently.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/format-types.h`
- **Purpose:** Central type-info mapping for `Format` objects and media type/subtype enums.
- **Important symbols/config:** `spa_type_media_type`, `spa_type_media_subtype`, `spa_type_format`; many audio/video/control field mappings to concrete value types.
- **Dependencies/integration:** Pulls subtype/format registries from audio/video/control type-info headers; used for introspection and generic tooling.
- **Risks/study notes:** Drift risk vs `format.h`: `format.h` defines H265 subtype/fields, while this table exposes H264 fields and no H265 field entries, which can reduce discoverability in type-name tooling.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/format-utils.h`
- **Purpose:** Minimal parser helper for common format identity fields.
- **Important symbols/config:** `spa_format_parse(format, &media_type, &media_subtype)`.
- **Dependencies/integration:** Wraps `spa_pod_parse_object` for `SPA_TYPE_OBJECT_Format`.
- **Risks/study notes:** Parses only top-level media type/subtype; callers still need subtype-specific parsing elsewhere.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/format.h`
- **Purpose:** Authoritative enum IDs for media kinds and all format-property keys.
- **Important symbols/config:** `enum spa_media_type`, `enum spa_media_subtype` (namespaced value blocks), `enum spa_format`, `SPA_KEY_FORMAT_DSP`.
- **Dependencies/integration:** Included broadly via `param-types.h`; numeric IDs are protocol/ABI contract for format negotiation.
- **Risks/study notes:** Version-tagged additions (comments like “since 1.5.1”) indicate forward-compat growth points; consumers should tolerate unknown keys/subtypes.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/latency-types.h`
- **Purpose:** Type-info metadata for `ParamLatency` and `ParamProcessLatency`.
- **Important symbols/config:** `spa_type_param_latency`, `spa_type_param_process_latency`.
- **Dependencies/integration:** Uses IDs from `latency.h`, base param registry, and `spa_type_direction`.
- **Risks/study notes:** First entry in `spa_type_param_process_latency` uses `SPA_TYPE_INFO_PARAM_LATENCY_BASE` (not PROCESS base) for the root label; functional but naming consistency is slightly odd.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/latency-utils.h`
- **Purpose:** Utility API for latency compare/combine/parse/build and process-latency composition.
- **Important symbols/config:** `spa_latency_info_combine_*`, `spa_latency_parse/build`, `spa_process_latency_parse/build`, `spa_process_latency_info_add/compare`.
- **Dependencies/integration:** Relies on `SPA_LATENCY_INFO_UNSET` sentinel scheme from `latency.h` and pod parser/builder.
- **Risks/study notes:** `combine` requires same direction (`-EINVAL` otherwise). `parse` masks direction with `& 1`, implicitly normalizing unexpected bits; callers should not rely on richer direction encodings.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/latency.h`
- **Purpose:** Defines latency-related param IDs and helper structs/macros.
- **Important symbols/config:** `enum spa_param_latency`, `struct spa_latency_info`, `SPA_LATENCY_INFO_UNSET`, `enum spa_param_process_latency`, `struct spa_process_latency_info`.
- **Dependencies/integration:** Included by latency utils/type-info; interacts conceptually with `SPA_PROP_latencyOffsetNsec` and processing-latency docs.
- **Risks/study notes:** Header guard macro is misspelled (`SPA_PARAM_LATENY_H`), but consistent internally so compilation works; can confuse grep/tooling and copy-paste includes.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/param-types.h`
- **Purpose:** Master param ID→object type registry and shared enum/type helper tables.
- **Important symbols/config:** `spa_type_param` (maps `SPA_PARAM_*` to object types), `spa_type_param_bitorder`, `spa_type_param_availability`, channel/int/float array helper type tables.
- **Dependencies/integration:** Depends on `props.h`, `format.h`, buffer type-info; foundational for almost all param type introspection.
- **Risks/study notes:** New param IDs must be reflected here for tooling visibility. Includes newer IDs (`Capability`, `PeerCapability`) showing schema expansion.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/param.h`
- **Purpose:** Core parameter API: global param kinds, param info flags, and common enums.
- **Important symbols/config:** `enum spa_param_type`, `struct spa_param_info`, `SPA_PARAM_INFO_*` flags, `spa_param_bitorder`, `spa_param_availability`.
- **Dependencies/integration:** Base include for most param headers; pulls in concrete groups (`buffers/profile/port-config/route`) at end.
- **Risks/study notes:** `spa_param_info` contains user/seq fields for caller state; misuse can create update-tracking bugs. Enum values are protocol-facing and should remain stable.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/peer-types.h`
- **Purpose:** Type-info for `SPA_TYPE_OBJECT_PeerParam`.
- **Important symbols/config:** `spa_type_peer_param` maps base key plus generic `SPA_ID_INVALID` fallback entry.
- **Dependencies/integration:** Links peer-param object to `spa_type_param` ID space for peer-wrapped params.
- **Risks/study notes:** Dynamic peer keys mean static type info is intentionally generic; deeper validation is deferred to runtime parsers.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/peer-utils.h`
- **Purpose:** Build/parse helpers for peer-parameter envelopes carrying params per peer id.
- **Important symbols/config:** `spa_peer_param_parse` iterator-style parser with `state`, plus `build_start/add_param/end`.
- **Dependencies/integration:** Uses pod object property iteration (`spa_pod_prop_first/next/is_inside`) and generic pod builder/parser.
- **Risks/study notes:** Stateful iteration requires caller to preserve/reset `state` correctly. Returned `info->param` points into source pod memory.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/peer.h`
- **Purpose:** Declares peer-param object key space and parsed item struct.
- **Important symbols/config:** `enum spa_peer_param` (`START`, sentinel `END`), `struct spa_peer_param_info`.
- **Dependencies/integration:** Consumed by `peer-utils.h` and `peer-types.h`.
- **Risks/study notes:** Header guard uses verbose name (`SPA_PARAM_PEER_PARAM_H`) and is consistent; no ABI payload structure enforced beyond “key=id, value=Pod”.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/port-config-types.h`
- **Purpose:** Type metadata for port-config mode enum and `ParamPortConfig` object fields.
- **Important symbols/config:** `spa_type_param_port_config_mode`, `spa_type_param_port_config`.
- **Dependencies/integration:** Uses `spa_type_direction` and `SPA_TYPE_OBJECT_Format` for embedded format filter.
- **Risks/study notes:** `format` is typed only as object; semantic validity depends on downstream expecting `SPA_TYPE_OBJECT_Format`.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/port-config.h`
- **Purpose:** Defines port configuration modes and field IDs.
- **Important symbols/config:** `enum spa_param_port_config_mode`, `enum spa_param_port_config`.
- **Dependencies/integration:** Used during port negotiation (passthrough/convert/dsp) and represented in type-info.
- **Risks/study notes:** `dsp` mode semantics are format-family specific (explicitly audio-focused in comment), so non-audio users need separate conventions.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/profile-types.h`
- **Purpose:** Type-info for `ParamProfile`.
- **Important symbols/config:** `spa_type_param_profile` with fields like `available`, `info`, `classes`, `save`.
- **Dependencies/integration:** `available` links to `spa_type_param_availability`.
- **Risks/study notes:** `info`/`classes` are generic structs; parsers must follow documented internal layout from `profile.h`.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/profile.h`
- **Purpose:** Enumerates profile object properties and documents struct payload layouts.
- **Important symbols/config:** `enum spa_param_profile` with complex structured fields `info` and `classes`.
- **Dependencies/integration:** Profile management for device/card role switching; reflected in `profile-types.h`.
- **Risks/study notes:** `classes` structure is nested and easy to parse incorrectly; robust validation needed for counts and element types.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/profiler-types.h`
- **Purpose:** Type-info map for profiler object properties.
- **Important symbols/config:** `spa_type_profiler` entries for `info`, `clock`, `driverBlock`, `followerBlock`, `followerClock`.
- **Dependencies/integration:** Depends on profiler field IDs from `profiler.h`; used for introspection naming.
- **Risks/study notes:** All detailed payloads are `Struct`; type-info cannot enforce per-field internal schema.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/profiler.h`
- **Purpose:** Defines profiler property IDs for runtime performance/clock telemetry.
- **Important symbols/config:** `enum spa_profiler` with value ranges for driver/follower/custom domains.
- **Dependencies/integration:** Intended for `SPA_TYPE_OBJECT_Profiler` reports; complements type-info table.
- **Risks/study notes:** Complex struct comments imply strict field ordering; consumer/parser mismatch can silently corrupt interpretation.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/props-types.h`
- **Purpose:** Large type-info registry for generic properties (`Props`) and property metadata (`PropInfo`).
- **Important symbols/config:** `spa_type_props`, `spa_type_prop_info`; maps many device/audio/video keys and array element-type helpers.
- **Dependencies/integration:** Uses shared array/type tables from `param-types.h` and bluetooth/audio enum type-info.
- **Risks/study notes:** High churn surface: adding/removing props requires synchronized updates with `props.h`; mismatch causes introspection/type-label drift.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/props.h`
- **Purpose:** Canonical enum IDs for property info and concrete property keys.
- **Important symbols/config:** `enum spa_prop_info`, `enum spa_prop` with numeric ranges for device/audio/video/other/custom.
- **Dependencies/integration:** Used across nodes/devices for settings/control; reflected in `props-types.h`.
- **Risks/study notes:** Many fields are semantically coupled (e.g., hardware vs software volume paths). Consumers should tolerate partial implementation and unknown custom keys.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/route-types.h`
- **Purpose:** Type-info for routing parameter objects.
- **Important symbols/config:** `spa_type_param_route` covering index/direction/device/name/availability/info/profiles/props/devices/profile/save.
- **Dependencies/integration:** Uses `spa_type_direction`, `spa_type_param_availability`, and int-array helper types.
- **Risks/study notes:** Multiple related IDs (`profiles`, `profile`, `devices`) can be semantically confused; callers need clear precedence rules.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/route.h`
- **Purpose:** Declares routing field IDs and their intended meaning.
- **Important symbols/config:** `enum spa_param_route` including embedded `Props` and dict-like `info`.
- **Dependencies/integration:** Used by route negotiation/config save flows; mapped in `route-types.h`.
- **Risks/study notes:** Structured `info` contract is comment-defined; malformed pod structs need defensive parsing.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/tag-types.h`
- **Purpose:** Type-info table for tag objects.
- **Important symbols/config:** `spa_type_param_tag` with `direction` and `info` struct.
- **Dependencies/integration:** Binds `tag.h` IDs to runtime type-name system.
- **Risks/study notes:** `info` opaque struct means schema validation is deferred to `tag-utils.h` parsers.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/tag-utils.h`
- **Purpose:** Inline compare/parse/build helpers for tag dictionaries with direction.
- **Important symbols/config:** `spa_tag_parse` stateful iterator, `spa_tag_info_parse`, `spa_tag_build_*` helpers, `spa_tag_compare`.
- **Dependencies/integration:** Uses pod parser/builder and `spa_dict`; mirrors dict helper patterns for `ParamTag`.
- **Risks/study notes:** Caller must manage iteration `state` and item buffer sizing. Parsed key/value pointers borrow storage from pod payload.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/tag.h`
- **Purpose:** Defines tag object keys and helper struct.
- **Important symbols/config:** `enum spa_param_tag`, `struct spa_tag_info`, `SPA_TAG_INFO(...)`.
- **Dependencies/integration:** Parsed/built by `tag-utils.h`; typed by `tag-types.h`.
- **Risks/study notes:** `direction` plus arbitrary dict-like info allows flexible metadata but weak compile-time guarantees.

### FILE: `sources/multimedia/pipewire/spa/include/spa/param/type-info.h`
- **Purpose:** Aggregator header that includes all param type-info tables.
- **Important symbols/config:** Inclusion list of `*-types.h` files (buffers/props/format/latency/.../peer).
- **Dependencies/integration:** Convenient single include for consumers needing complete param type registry.
- **Risks/study notes:** Inclusion order matters for prerequisite type tables/macros; missing a new `*-types.h` here can hide it from full-registry users.

