# Research: sources/multimedia/pipewire/spa/include/spa/debug/context.h

Source group: `group-025550-ca687f6c5ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/buffer.h`
- Purpose: Pretty-printer for `struct spa_buffer`, including metas and data planes/chunks.
- Important symbols/config: `SPA_API_DEBUG_BUFFER`, `spa_debugc_buffer`, `spa_debug_buffer`; type-name lookup via `spa_debug_type_find_name`; meta-specific branches for `SPA_META_Header`, `SPA_META_VideoCrop`, `SPA_META_VideoDamage`.
- Dependencies: `spa/debug/context.h`, `spa/debug/mem.h`, `spa/debug/types.h`, `spa/buffer/type-info.h`.
- Integration role: Core buffer inspection helper used by debugging/logging paths to decode runtime media buffers into readable text.
- Risks: No null checks for `buffer`, `buffer->metas`, `buffer->datas`, or `d->chunk`; malformed input can crash (notably unconditional `d->chunk->...` access). Unknown metas dump raw memory, which can leak sensitive data in logs.
- Study notes: This is intentionally lightweight inline debug code; correctness relies on caller providing valid SPA objects.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/context.h`
- Purpose: Defines the generic debug sink abstraction (`spa_debug_context`) and fallback print macros.
- Important symbols/config: `spa_debugn`, `spa_debug`, `spa_debugc` macro routing to context logger or `printf`; `spa_debugc_error_location` renders source-line/column caret diagnostics.
- Dependencies: stdio/varargs/ctype and `spa/utils/defs.h` for `SPA_PRINTF_FUNC`.
- Integration role: Foundation used by all other debug helpers to be output-target agnostic.
- Risks: Default fallback writes to stdout; possible noisy logs in production if not overridden. `spa_debugc_error_location` assumes `loc` fields are valid.
- Study notes: The macro design enables zero-allocation, inline dispatch while preserving printf-format checking.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/dict.h`
- Purpose: Dumps `spa_dict` key/value metadata for diagnostics.
- Important symbols/config: `SPA_API_DEBUG_DICT`, `spa_debugc_dict`, `spa_debug_dict`, `spa_dict_for_each`.
- Dependencies: `spa/debug/context.h`, `spa/utils/dict.h`.
- Integration role: Reused by node/info/log wrappers to print property dictionaries consistently.
- Risks: No null guard for `dict`; assumes keys/values are printable C strings.
- Study notes: Very small utility but appears frequently in higher-level debug output.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/file.h`
- Purpose: Adapts debug output to `FILE*`.
- Important symbols/config: `struct spa_debug_file_ctx`, `spa_debug_file_log`, `SPA_DEBUG_FILE_INIT`, `spa_debug_file_error_location`.
- Dependencies: `spa/support/log.h`, debug helpers (`dict/format/mem/pod`), context headers.
- Integration role: Convenient bridge for writing structured SPA debug output to files/streams.
- Risks: Caller must ensure `FILE*` lifetime/locking; macro `spa_debug_file_error_location` uses statement-expression GNU extension.
- Study notes: Pattern mirrors `debug/log.h` adapter, suggesting interchangeable backends through `spa_debug_context`.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/format.h`
- Purpose: Formats SPA media format POD objects into readable strings/log lines.
- Important symbols/config: `spa_debug_strbuf_format_value`, `spa_debug_format_value`, `spa_debugc_format`, `spa_debug_format`; supports primitive and compound types, SPA choices (`Range/Step/Enum/Flags`).
- Dependencies: POD iteration, string buffer utils, debug type lookup, `spa/param/type-info.h`, `spa/param/format-utils.h`.
- Integration role: Main decoder for negotiated media format objects (media type/subtype plus properties).
- Risks: Fixed 1024-byte local buffers can truncate long outputs silently; returns `-EINVAL` for non-object/invalid format but otherwise mostly best-effort.
- Study notes: Uses type tables to resolve symbolic names, improving operator visibility during negotiation/debugging.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/log.h`
- Purpose: Adapts debug helpers to SPA logging subsystem with level/topic gating.
- Important symbols/config: `struct spa_debug_log_ctx`, `spa_debug_log_log`, init macros (`SPA_LOGF_DEBUG_INIT`, `SPA_LOGT_DEBUG_INIT`, `SPA_LOG_DEBUG_INIT`), convenience macros `spa_debug_log_pod/format/mem/dict/error_location`.
- Dependencies: `spa/support/log.h`, `spa/debug/context.h`, plus debug printers.
- Integration role: Efficient conditional debug emission through existing `spa_log` infrastructure.
- Risks: Macro-heavy API with GNU statement-expressions; side effects in macro args can be tricky. Logging raw memory/pods may expose data.
- Study notes: `spa_log_level_topic_enabled` guard avoids expensive formatting when disabled.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/mem.h`
- Purpose: Hex dump helper for raw memory regions.
- Important symbols/config: `spa_debugc_mem`, `spa_debug_mem`; 16-byte line layout with pointer prefix.
- Dependencies: `spa/debug/context.h`, `spa/utils/string.h`.
- Integration role: Fallback/low-level diagnostic path used by unknown POD/meta cases.
- Risks: No redaction; can leak binary payloads and addresses. Assumes `data` valid for `size` bytes.
- Study notes: Minimal implementation, intentionally simple for inline use in headers.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/node.h`
- Purpose: Debug print for `spa_port_info`.
- Important symbols/config: `spa_debugc_port_info`, `spa_debug_port_info`; prints flags, rate, and props dict.
- Dependencies: `spa/node/node.h`, `spa/debug/context.h`, `spa/debug/dict.h`.
- Integration role: Targeted helper for node/port capability inspection.
- Risks: No null check for `info`; assumes `rate` and `props` fields are initialized.
- Study notes: Small wrapper, but useful anchor when tracing port negotiation state.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/pod.h`
- Purpose: Recursive pretty-printer for generic SPA POD values and containers.
- Important symbols/config: `spa_debugc_pod_value`, `spa_debugc_pod`, `spa_debug_pod_value`, `spa_debug_pod`; handles bool/id/int/float/string/fd/pointer/rectangle/fraction/array/choice/struct/object/sequence/bytes/none.
- Dependencies: debug context/mem/types, `spa/pod/pod.h`, `spa/pod/iter.h`.
- Integration role: Central introspection engine for SPA’s typed binary object model; reused by format/log tooling.
- Risks: Deeply nested/malformed data could produce verbose logs or stress recursion-like traversal paths; still checks many minimum sizes before decoding children.
- Study notes: Good reference for SPA POD wire/layout semantics, especially object prop and sequence control handling.

### FILE: `sources/multimedia/pipewire/spa/include/spa/debug/types.h`
- Purpose: Type-info lookup utilities (id↔name, short-name mapping, recursive search).
- Important symbols/config: `spa_debug_type_find`, `spa_debug_type_find_name`, `spa_debug_type_find_short_name`, `spa_debug_type_find_type`, `spa_debug_type_find_short`, `spa_debug_type_find_type_short`.
- Dependencies: `spa/utils/type-info.h`, `string.h` (and uses `atoi`).
- Integration role: Shared resolution layer enabling readable symbolic output across all debug printers.
- Risks: `atoi` parsing is permissive; ambiguous names/short names can resolve unexpectedly. Recursive lookup cost depends on table depth.
- Study notes: This header underpins human-readable output quality; if type tables are incomplete, callers fall back to numeric values.

