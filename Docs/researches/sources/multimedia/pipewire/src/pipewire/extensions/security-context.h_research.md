# Research: sources/multimedia/pipewire/src/pipewire/extensions/security-context.h

Source group: `group-025657-48a868555288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/pipewire/extensions/client-node.h`

- **Purpose**: Declares the `ClientNode` extension interface used for server↔client node coordination (transport setup, params/IO, ports, activation, commands/events, buffers).
- **Important symbols/config**:
  - Interface/version: `PW_TYPE_INTERFACE_ClientNode`, `PW_VERSION_CLIENT_NODE` (`6`, with version-history notes in comments).
  - Module key: `PW_EXTENSION_MODULE_CLIENT_NODE`.
  - Event/method opcode constants: `PW_CLIENT_NODE_EVENT_*`, `PW_CLIENT_NODE_METHOD_*`.
  - Change masks: `PW_CLIENT_NODE_UPDATE_*`, `PW_CLIENT_NODE_PORT_UPDATE_*`.
  - Data structure: `struct pw_client_node_buffer` (shared memory mapping + `spa_buffer` metadata).
- **Dependencies**:
  - SPA core types/macros: `spa/utils/defs.h`, `spa/param/param.h`, `spa_api_method_r`.
  - SPA runtime objects in signatures: `spa_pod`, `spa_event`, `spa_command`, `spa_node_info`, `spa_port_info`, `spa_dict`, `spa_direction`, `spa_hook`.
  - PipeWire type linkage via `struct pw_node`.
- **Integration role**:
  - Defines ABI contract for the module and consumers implementing/listening to node lifecycle + realtime data-plane setup.
  - Inline wrappers (`pw_client_node_*`) are thin vtable dispatchers with `-ENOTSUP` fallback when unsupported.
- **Risks / sharp edges**:
  - ABI/version mismatch risk (server/client built against different `PW_VERSION_CLIENT_NODE` semantics).
  - FD/shared-memory lifecycle and offset/size correctness are critical (transport, set_io, activation).
  - Port dynamicity (`add_port`/`remove_port`) implies race/order sensitivity.
  - Activation semantics changed by version notes (client activation state transition responsibility).
- **Study notes**:
  - Treat this as an interface contract header, not behavior source.
  - Cross-read with module implementation of `module-client-node` to understand scheduling/activation flow in practice.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/meson.build`

- **Purpose**: Build/install manifest for extension headers.
- **Important symbols/config**:
  - Header lists: `pipewire_ext_sm_headers` (session-manager subheaders), `pipewire_ext_headers` (top-level extension headers).
  - `install_headers(...)` with subdirs:
    - `.../extensions/session-manager`
    - `.../extensions`
- **Dependencies**:
  - Meson variables from parent build context: `pipewire_headers_dir`.
- **Integration role**:
  - Controls public SDK surface exported to users/dev packages.
  - Ensures umbrella + submodule headers are installed in stable include tree.
- **Risks / sharp edges**:
  - Missing header in lists silently removes it from installed API.
  - Install path changes can break downstream include paths.
- **Study notes**:
  - Use this file to confirm what is officially exported versus internal-only headers.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/metadata.h`

- **Purpose**: Declares metadata extension API for setting/clearing key/value metadata attached to object subjects.
- **Important symbols/config**:
  - Interface/version: `PW_TYPE_INTERFACE_Metadata`, `PW_VERSION_METADATA` (`3`).
  - Permission mask: `PW_METADATA_PERM_MASK` (`PW_PERM_RWX`).
  - Module key: `PW_EXTENSION_MODULE_METADATA`.
  - Event: `property(subject,key,type,value)`.
  - Methods: `add_listener`, `set_property`, `clear`.
  - Common keys: `PW_KEY_METADATA_NAME`, `PW_KEY_METADATA_VALUES`.
- **Dependencies**:
  - SPA defs/hook and `spa_api_method_r`; errno (`ENOTSUP`) fallback behavior.
- **Integration role**:
  - Central control-plane mechanism for runtime annotations/policy metadata.
  - Permission comment links operation to both metadata object permissions and subject global permissions.
- **Risks / sharp edges**:
  - Clearing semantics are overloaded (`key == NULL` clears subject metadata; `value == NULL` clears key).
  - Permission model must be enforced correctly to avoid unauthorized metadata mutation.
- **Study notes**:
  - Track consumers of `property` events to understand propagation and policy impact.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/profiler.h`

- **Purpose**: Declares read-only profiler extension event stream interface.
- **Important symbols/config**:
  - Interface/version: `PW_TYPE_INTERFACE_Profiler`, `PW_VERSION_PROFILER` (`3`).
  - Permission mask: `PW_PROFILER_PERM_MASK` (`PW_PERM_R`).
  - Module key: `PW_EXTENSION_MODULE_PROFILER`.
  - Event: `profile(void *data, const struct spa_pod *pod)`.
  - Method set is minimal: only `add_listener`.
  - Key: `PW_KEY_PROFILER_NAME`.
- **Dependencies**:
  - SPA defs and pods; hook/listener dispatch via `spa_api_method_r`.
- **Integration role**:
  - Telemetry channel from PipeWire profiler module to clients.
- **Risks / sharp edges**:
  - Payload is generic `spa_pod`; schema interpretation is external and version-sensitive.
  - Read-only API means data consumers must tolerate missing/unsupported provider implementations.
- **Study notes**:
  - Pair with profiler pod schema/producer code to decode event content meaningfully.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/protocol-native.h`

- **Purpose**: Exposes low-level helper API for PipeWire native protocol message marshalling/demarshalling and FD passing.
- **Important symbols/config**:
  - Protocol type tag: `PW_TYPE_INFO_PROTOCOL_Native`.
  - Wire/message struct: `pw_protocol_native_message` (`id`, `opcode`, payload ptr/size, FDs, sequence).
  - Demarshal entry contract: `pw_protocol_native_demarshal` (`func`, `permissions`, `flags`).
  - Extension vtable: `pw_protocol_native_ext` (begin/add_fd/get_fd/end for proxies/resources).
  - Convenience macros: `pw_protocol_native_begin_proxy`, `_add_proxy_fd`, etc., using `pw_protocol_ext(...)`.
- **Dependencies**:
  - SPA defs + PipeWire proxy/resource APIs (`pipewire/proxy.h`, `pipewire/resource.h`).
- **Integration role**:
  - Core plumbing for native protocol transport framing and ancillary FD transfer on both client (`proxy`) and server (`resource`) sides.
- **Risks / sharp edges**:
  - FD index/ownership mistakes can cause leaks or invalid descriptor use.
  - Message size/data consistency is critical for protocol safety.
  - Permission flags in demarshal table are security-relevant.
- **Study notes**:
  - Follow macro expansion and protocol implementation to see exact error handling and wire encoding decisions.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/security-context.h`

- **Purpose**: Declares API to create security contexts that accept client connections via provided listening socket FD.
- **Important symbols/config**:
  - Interface/version: `PW_TYPE_INTERFACE_SecurityContext`, `PW_VERSION_SECURITY_CONTEXT` (`3`).
  - Permission mask: `PW_SECURITY_CONTEXT_PERM_MASK` (`PW_PERM_RWX`).
  - Module key: `PW_EXTENSION_MODULE_SECURITY_CONTEXT`.
  - Methods: `add_listener`, `create(listen_fd, close_fd, props)`.
  - No runtime events (`PW_SECURITY_CONTEXT_EVENT_NUM 0`).
- **Dependencies**:
  - SPA defs/hook/dict and vtable dispatch macro path.
- **Integration role**:
  - Lets a client hand PipeWire pre-bound/pre-listening sockets and metadata props for security-engine attribution.
  - Bridges PipeWire with external security-context engine conventions (referenced Wayland protocol doc).
- **Risks / sharp edges**:
  - Requires strict FD lifecycle handling after request (only close operations valid).
  - Incorrect socket readiness (`bind`/`listen`) before call breaks expected behavior.
  - Security properties are policy-critical; malformed/missing props can misattribute client identity.
- **Study notes**:
  - Confirm runtime behavior for creator disconnect handling (comment says PipeWire must continue accepting).

---

## `sources/multimedia/pipewire/src/pipewire/extensions/session-manager.h`

- **Purpose**: Umbrella include header for session-manager extension API.
- **Important symbols/config**:
  - Re-exports:
    - `session-manager/introspect.h`
    - `session-manager/interfaces.h`
    - `session-manager/impl-interfaces.h`
    - `session-manager/keys.h`
- **Dependencies**:
  - Entirely dependent on included subheaders; no own types/methods declared here.
- **Integration role**:
  - Convenience/stable entry point for consumers needing full session-manager interface set.
- **Risks / sharp edges**:
  - Changes in included header set alter transitive API exposure and compile dependencies.
- **Study notes**:
  - Real semantics live in subheaders; use this as map, not source of behavior.

