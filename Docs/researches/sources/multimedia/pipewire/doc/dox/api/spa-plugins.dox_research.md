# Research: sources/multimedia/pipewire/doc/dox/api/spa-plugins.dox

Source group: `group-025523-f164056901f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/doc/dox/api/index.dox`
- **Purpose**: Top-level API map for PipeWire docs; defines major API families and their intended users.
- **Important symbols/configuration**: `pw_stream`, `pw_filter`, `api_pw_core`, `api_pw_impl`, `api_pw_util`, `api_pw_ext`; Doxygen groups `api_pw_core` and `api_pw_impl`; proxy/RPC model via `page_module_protocol_native`.
- **Dependencies**: Cross-links to daemon/session-manager docs (`page_daemon`, `page_session_manager`) and SPA subdocs (`page_spa`, `page_proxy`, `page_streams`, `page_thread_loop`).
- **Integration role**: Navigation hub explaining client-side vs implementation-side APIs and that both can be used together from one library.
- **Risks**: High-level only; readers may assume boundaries are stricter than reality (doc explicitly says mixed `core` + `impl` use is common).
- **Study notes**: Start here to choose API layer, then drill into `page_spa` and object/proxy docs for call semantics.

## `sources/multimedia/pipewire/doc/dox/api/spa-buffer.dox`
- **Purpose**: Explains `spa_buffer` memory model: metadata array + data array + per-data `spa_chunk`.
- **Important symbols/configuration**: `struct spa_buffer`, `struct spa_meta`, `struct spa_data`, `struct spa_chunk`, `n_metas`, `n_datas`, `fd`, `mapoffset`, `maxsize`, `data`, `chunk`; shared-memory-oriented layout and alignment notes.
- **Dependencies**: References SPA buffer allocator source (`spa/include/spa/buffer/alloc.h`) and assumes familiarity with shared memory + `mmap`.
- **Integration role**: Core contract for zero-copy/low-copy media exchange across processes/threads.
- **Risks**: Misinterpreting `spa_data.type` can cause bad FD/pointer handling; chunk bounds/stride misuse can corrupt reads/writes; alignment/layout assumptions are critical.
- **Study notes**: Treat “buffer skeleton vs inlined/external payload” as key mental model before reading alloc and transport code.

## `sources/multimedia/pipewire/doc/dox/api/spa-design.dox`
- **Purpose**: Design conventions for SPA type system, error semantics, and utility macros.
- **Important symbols/configuration**: Negative errno-style returns; `spa_strerror()`; async result encoding with `ASYNC_BIT` (bit 30) + sequence in low bits; `<spa/utils/defs.h>`.
- **Dependencies**: Type-system docs and `spa_utils`.
- **Integration role**: Defines cross-cutting behavior all SPA interfaces/plugins rely on (result handling and type conventions).
- **Risks**: Treating positive async return as immediate success without correlating sequence can break control flow.
- **Study notes**: Keep async-code decoding helpers close at hand when reading enum/query APIs.

## `sources/multimedia/pipewire/doc/dox/api/spa-index.dox`
- **Purpose**: Entry page for SPA concept, motivation, and usage model (header-only API + runtime plugins).
- **Important symbols/configuration**: `api_spa`, `spa_` namespace, runtime loading via `dlopen(3)`, plugin dir from `pkg-config --variable plugindir libspa-0.2`.
- **Dependencies**: Links to `page_spa_design`, `page_spa_plugins`, `page_spa_pod`, `page_spa_buffer`.
- **Integration role**: Positions SPA as PipeWire’s low-level substrate and external embeddable plugin API.
- **Risks**: “Header-only” can be misunderstood as “no runtime components”; actual deployments often depend on `.so` plugins.
- **Study notes**: Good primer before plugin/factory details; example shows minimal compile path with `libspa-0.2` cflags.

## `sources/multimedia/pipewire/doc/dox/api/spa-plugins.dox`
- **Purpose**: Practical lifecycle for using and implementing SPA plugins: load, inspect factories/interfaces, instantiate handles, fetch interfaces, listen for events.
- **Important symbols/configuration**: `SPA_HANDLE_FACTORY_ENUM_FUNC_NAME`, `spa_handle_factory_enum_func_t`, `spa_handle_factory_get_size`, `spa_handle_factory_init`, `spa_handle_get_interface`, `spa_handle_clear`, `spa_hook`, `spa_hook_remove`, `SPA_RESULT_IS_ASYNC`, `SPA_RESULT_ASYNC_SEQ`; common names like `SPA_NAME_SUPPORT_LOG`.
- **Dependencies**: Dynamic loader (`dlopen/dlsym/dlclose`), `pkg-config` plugindir, headers like `<spa/utils/names.h>`, interface headers (`<spa/support/log.h>`), tooling (`spa-inspect`).
- **Integration role**: Defines runtime discovery/instantiation pattern enabling replaceable implementations behind stable interface strings.
- **Risks**: Pseudo/examples include minor inconsistencies/typos (e.g., malformed macro/string snippets, extra parenthesis); easy to misuse string IDs (`SPA_TYPE_INTERFACE_*` vs name constants) if copied blindly; support-object requirements can be overlooked.
- **Study notes**: Focus on factory-interface-handle separation and event/result model; verify exact signatures in headers, not prose examples.

## `sources/multimedia/pipewire/doc/dox/api/spa-pod.dox`
- **Purpose**: Full specification and usage guide for SPA POD binary container format, builders/parsers, choice negotiation, and wire layout.
- **Important symbols/configuration**: `struct spa_pod_builder`, `spa_pod_builder_*`, `struct spa_pod_parser`, `spa_pod_parser_*`, `spa_pod_from_data`, `spa_pod_filter`, `spa_pod_object_fixate`, `spa_pod_get_values`, iteration macros (`SPA_POD_OBJECT_FOREACH`, `SPA_POD_STRUCT_FOREACH`), type IDs `SPA_TYPE_*` including containers and `Choice`.
- **Dependencies**: SPA type system/object/property IDs (`SPA_TYPE_OBJECT_*`, `SPA_PARAM_*`, `SPA_FORMAT_*`, etc.); alignment assumptions (8-byte padding).
- **Integration role**: Serialization/negotiation backbone for format/capability exchange and control payload transport in PipeWire/SPA.
- **Risks**: Binary layout is strict; wrong size/type/padding or unordered/invalid properties breaks parsing/interop; parser limitations (no sequence/array vararg parse) require iterator paths; in-place fixate mutates inputs.
- **Study notes**: Learn three layers: 1) memory layout rules, 2) builder/parser APIs, 3) choice/filter semantics for format negotiation.

