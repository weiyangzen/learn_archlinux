# Research: sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/module_ipa_proxy_worker.cpp.tmpl

Source group: `group-025490-beeeaec7d077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/core_ipa_interface.h.tmpl`
- **Purpose:** Generates the shared/core IPA C++ interface types (constants, enums, structs) used across IPA modules.
- **Important symbols/config:** Conditional includes via `has_map`, `has_string`, `has_array`; emitted `consts`; `enums_gen_header` and `structs_gen_header` rendered via `definition_functions.tmpl`.
- **Dependencies:** Jinja import `definition_functions.tmpl`; C++ deps on `controls.h`, `framebuffer.h`, `geometry.h`, `ipa_interface.h`.
- **Integration role:** Foundation header consumed by module-specific interface/serializer code.
- **Risks:** Header-level constant emission can multiply definitions (mitigated here by `static const`); ABI/schema drift if generated struct/enum layout changes without coordinated serializer changes.
- **Study notes:** The TODO about `std::string` indicates planned ABI/data-path simplification for string handling.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/core_ipa_serializer.h.tmpl`
- **Purpose:** Generates `IPADataSerializer<T>` specializations for core IPA structs.
- **Important symbols/config:** Iterates `structs_gen_serializer`; emits `serializer()` and `deserializer()` bodies from `serializer.tmpl`.
- **Dependencies:** `core_ipa_interface.h`, internal `control_serializer.h`, `ipa_data_serializer.h`, logging category `IPADataSerializer`.
- **Integration role:** Serialization contract for core types used by IPC proxies/workers.
- **Risks:** Any mismatch between struct definitions and generated serializer logic can break IPC decoding at runtime.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/definition_functions.tmpl`
- **Purpose:** Reusable Jinja macros to generate enum and struct C++ definitions.
- **Important symbols/config:** `define_enum()`, `define_struct()`; forwarding constructor template with `std::enable_if_t<std::is_convertible_v<...>>`; `__DOXYGEN__` guard; per-field default values.
- **Dependencies:** Relies on template filters like `name`, `default_value`, `is_scoped`.
- **Integration role:** Shared codegen primitive used by core/module interface templates.
- **Risks:** Constructor template complexity may produce subtle overload/conversion behavior; generated defaults must stay aligned with mojom schema expectations.
- **Study notes:** This file is a key place for type-shape changes affecting both core and module interfaces.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/meson.build`
- **Purpose:** Registers all Jinja template files for the IPC generator build flow.
- **Important symbols/config:** `mojom_template_files` list defines template inventory.
- **Dependencies:** Meson `files([...])` declaration.
- **Integration role:** Build-system entry point ensuring these templates are packaged/available to codegen.
- **Risks:** Missing/renamed template entries can silently break generation stages that expect them.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/module_ipa_interface.h.tmpl`
- **Purpose:** Generates module-specific IPA interface header (commands, events, types, abstract interface).
- **Important symbols/config:** `cmd_enum_name` with `Exit`; `cmd_event_enum_name`; `interface_main.methods` as pure virtual API; `interface_event.methods` as `Signal<...>`; optional nested namespaces.
- **Dependencies:** Core IPA interface header + base signal/flags + common libcamera types; `definition_functions.tmpl`.
- **Integration role:** Canonical contract between pipeline/proxy side and IPA implementation for a module.
- **Risks:** Command enum ordering is index-based (`loop.index`), so method reordering can break IPC compatibility unless both sides regenerate together.
- **Study notes:** Event signal parameter policy (`const &` for non-POD/non-enum) is intentional for copy reduction and API consistency.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/module_ipa_proxy.cpp.tmpl`
- **Purpose:** Generates implementation of two proxy modes: threaded in-process and isolated IPC worker.
- **Important symbols/config:** `{{proxy_name}}Threaded` lifecycle (`init/start/stop` special handling), `{{proxy_name}}Isolated` IPC path + `seq_` cookies, `recvMessage()` switch on event cmd enum.
- **Dependencies:** Module interface/serializer headers, internal IPC classes (`IPCPipeUnixSocket`, `IPCMessage`), `IPAModule`, `IPAProxy`, `Thread`.
- **Integration role:** Runtime bridge from pipeline handler calls to IPA execution context; also forwards IPA events back to client signals.
- **Risks:** Async/queued calls can race with stop/shutdown state transitions; deserialization offsets for return+out params must stay exact; unknown command handling is runtime-only (no compile-time guard).
- **Study notes:** `configure` triggers `controlSerializer_.reset()` on both sides, indicating stateful control-ID translation across IPC.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/module_ipa_proxy.h.tmpl`
- **Purpose:** Declares proxy class hierarchy and method signatures for threaded/isolated module proxies.
- **Important symbols/config:** Base `{{proxy_name}} : IPAProxy, {{interface_name}}, Object`; nested `ThreadProxy` helper for cross-thread invocation; per-method generated overrides.
- **Dependencies:** Module interface header, base threading/object headers, internal IPC/proxy headers.
- **Integration role:** Public/generated API surface used by libcamera internals to instantiate and call IPA proxies.
- **Risks:** ThreadProxy assumes `ipa_` lifetime validity; shutdown sequencing must prevent calls after teardown.
- **Study notes:** The separation of threaded vs isolated classes mirrors two deployment/security models with the same interface.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/module_ipa_proxy_worker.cpp.tmpl`
- **Purpose:** Generates standalone worker executable for isolated IPA mode.
- **Important symbols/config:** `readyRead()` command dispatch, method invoke + optional reply, event-to-IPC forwarding, `main()` arg parsing (`<ipa so path> <fd>`), `setpgid(0,0)` isolation.
- **Dependencies:** Module interface/serializer, internal IPC/socket/proxy/module classes, event dispatcher/thread/logging.
- **Integration role:** Executes IPA logic in separate process and communicates via Unix socket payloads.
- **Risks:** IPC protocol is strict; size/fd mismatches or enum drift cause runtime failures; worker shutdown can be pre-empted by signals (noted by code comments).
- **Study notes:** `Exit` command and `exit_` loop flag provide cooperative shutdown path from proxy destructor.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/module_ipa_serializer.h.tmpl`
- **Purpose:** Generates `IPADataSerializer` specializations for module-local structs.
- **Important symbols/config:** Iterates `structs_nonempty`; specializations keyed by fully-qualified `name_full`; uses shared `serializer.tmpl`.
- **Dependencies:** Module interface header, `core_ipa_serializer.h`, internal serializer headers.
- **Integration role:** Extends core serializer set with module-specific payload types for IPC calls/events.
- **Risks:** Cross-module namespace/type qualification mistakes would break template specialization resolution.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/proxy_functions.tmpl`
- **Purpose:** Shared macro library for generating proxy/worker function signatures and IPC (de)serialization call glue.
- **Important symbols/config:** `func_sig`, `stop_thread_body`, `serialize_call`, `deserialize_param`, `deserialize_call`; optional pointer-mode deserialization with null checks; `init_offset` support.
- **Dependencies:** Assumes runtime helpers like `appendPOD`, `readPOD`, `IPADataSerializer<...>`, `controlSerializer_`.
- **Integration role:** Centralizes codegen patterns used by proxy `.h/.cpp` and worker templates, reducing duplicated logic.
- **Risks:** Multi-parameter framing relies on serialized size headers ordering; any macro bug propagates to all generated proxies/workers.
- **Study notes:** TODOs mention intermediate buffer/vector overhead, a likely performance optimization target.

### FILE: `sources/multimedia/libcamera/utils/codegen/ipc/generators/libcamera_templates/serializer.tmpl`
- **Purpose:** Core macro library generating per-struct serializer/deserializer implementations with type-specific branches.
- **Important symbols/config:** `check_data_size`; field handlers for POD/enum/FD/controls/struct/array/map/string; overload sets for structs with and without FDs (`deserializer_fd`, `deserializer_no_fd`, `deserializer_fd_simple`).
- **Dependencies:** `IPADataSerializer` recursion, `ControlSerializer`, `SharedFD`, logging (`IPADataSerializer`), POD read/write helpers.
- **Integration role:** Defines the binary IPC payload contract for all generated IPA data types.
- **Risks:** Protocol is size-prefix based and sensitive to ordering; malformed buffers/fd vectors rely on runtime checks/logging only; no explicit version tagging in this layer.
- **Study notes:** This is the highest-leverage file for understanding/altering wire format semantics and error behavior.

