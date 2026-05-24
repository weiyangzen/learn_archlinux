# Research: sources/multimedia/pipewire/src/modules/module-client-node/protocol-native.c

Source group: `group-025632-9bc7ecc116e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-client-node/client-node.c`

- **Purpose:** Server-side implementation of `pw_impl_client_node`; bridges a PipeWire impl node and a remote client-node resource, including param/port sync, buffer import/export, IO mapping, activation signaling, and port-mix lifecycle.
- **Important symbols/config:**
  - Core structs: `impl`, `port`, `mix`, `buffer`, `params`.
  - Limits: `MAX_BUFFERS=64`, `MAX_METAS=16`, `MAX_DATAS=256`, `MAX_AREAS=32`; async IO area sizing via `AREA_SLOT/AREA_SIZE`.
  - Key flows: `do_port_use_buffers()`, `do_port_set_io()`, `client_node_port_buffers()`, `port_init_mix()/port_release_mix()`, `node_on_data_fd_events()`.
  - Version-gated behavior: `resource->version` checks (notably `<5` completion path, `>=4` mix-info propagation, old client activation compatibility).
- **Dependencies:**
  - SPA node/pod/system APIs (`spa_node_*`, `spa_pod_*`, eventfd clock helpers).
  - PipeWire internals: mempool/memblock/map (`pw_mempool_*`, `pw_memmap_*`), resource/proxy notification, impl node/port mix interfaces.
- **Integration role:** Acts as the in-process endpoint for `ClientNode` protocol messages (paired with `protocol-native.c`) and coordinates with exported-node side (`remote-node.c`) to move buffers, IO pointers, and activation state across process boundaries.
- **Risks/hotspots:**
  - Complex memory ownership across mempool import/unref/close; leaks/double-close risk if early-return paths regress.
  - Heavy pointer arithmetic/range validation in buffer handling; safety relies on strict checks in `do_port_use_buffers()`.
  - Mixed ID normalization (`SPA_ID_INVALID` vs shifted map index) is subtle and easy to misuse.
  - `alloca` for transient arrays (`pw_client_node_buffer`) assumes bounded sizes enforced by constants.
- **Study notes:**
  - Trace lifecycle: `pw_impl_client_node_new()` → node init callbacks → resource transport/activation setup.
  - Follow mix mapping (`mix_id` external vs `impl_mix_id`) and IO-area indexing (`io_map` + `io_areas`) when debugging port-mix issues.
  - Compare behavior for output ports (forced `mix_id = SPA_ID_INVALID`) vs input ports.

## `sources/multimedia/pipewire/src/modules/module-client-node/client-node.h`

- **Purpose:** Public internal header declaring `pw_impl_client_node` wrapper and constructor/destructor/registration hooks.
- **Important symbols/config:**
  - `struct pw_impl_client_node { struct pw_impl_node *node; struct pw_resource *resource; uint32_t flags; }`.
  - API: `pw_impl_client_node_new()`, `pw_impl_client_node_destroy()`, `pw_impl_client_node_registered()`.
- **Dependencies:** `pipewire/impl.h`, `pipewire/extensions/client-node.h`; C/C++ compatibility guards.
- **Integration role:** Contract between module implementation (`client-node.c`) and other PipeWire internals creating/registering client nodes.
- **Risks/hotspots:** Very small surface; main risk is semantic drift if struct/API assumptions change without matching `.c` updates.
- **Study notes:** Treat as ABI-like internal contract; verify call sites for `flags` behavior (`do_register` path).

## `sources/multimedia/pipewire/src/modules/module-client-node/protocol-native.c`

- **Purpose:** Native protocol marshal/demarshal layer for `ClientNode` methods/events on both proxy (client) and resource (server) sides.
- **Important symbols/config:**
  - Bounds: `MAX_DICT=1024`, `MAX_PARAMS=4096`, `MAX_PARAM_INFO=128`, `MAX_BUFFERS=64`, `MAX_METAS=16`, `MAX_DATAS=256`.
  - Utility parsers/builders: `push_dict()/parse_dict`, `parse_params`, `parse_param_info`.
  - Method/event tables: `pw_protocol_native_client_node_method_marshal`, `*_demarshal`, `pw_protocol_native_client_node_marshal`.
  - Init hook: `pw_protocol_native_ext_client_node_init()`.
- **Dependencies:**
  - SPA POD builder/parser/result utilities.
  - PipeWire native protocol helpers for fd passing (`pw_protocol_native_add_*_fd`, `get_*_fd`), proxy/resource notify.
- **Integration role:** Wire-format translation glue between API callbacks in `client-node.c`/`remote-node.c` and transport messages over PipeWire native protocol.
- **Risks/hotspots:**
  - Parser robustness depends on strict struct ordering and size bounds; protocol evolution can break compatibility.
  - Extensive `alloca` use for parsed temporary arrays can stress stack under large-but-allowed message sizes.
  - FD remapping correctness is critical; bad mapping yields invalid IO/buffer setup.
- **Study notes:**
  - Read method/event enum ordering with `PW_CLIENT_NODE_METHOD_*` and `PW_CLIENT_NODE_EVENT_*`.
  - Validate symmetry: each marshal format should match peer demarshal field-for-field.

## `sources/multimedia/pipewire/src/modules/module-client-node/remote-node.c`

- **Purpose:** Remote/export side adapter that exposes an impl node as a `ClientNode` proxy, receives client-node events, and applies them to local node/ports/mixes/transport.
- **Important symbols/config:**
  - Core structs: `node_data`, `mix`, `buffer`, `link`.
  - Transport/activation flows: `client_node_transport()`, `client_node_set_activation()`, `clean_transport()`.
  - Buffer path: `client_node_port_use_buffers()` with mem-id mapping and optional `mlock`.
  - Node export entry points: `pw_core_node_export()`, `pw_core_spa_node_export()`, internal `node_export()`.
  - Runtime completion signaling: `node_rt_complete()` writes eventfd when profiling/driver conditions match.
- **Dependencies:**
  - PipeWire impl node/port APIs, mempool mapping, proxy/client-node event API.
  - SPA node/pod utilities and system/eventfd functions.
- **Integration role:** Counterpart to `client-node.c`; turns protocol events into local `pw_impl_node` operations and propagates local node/port changes back via `pw_client_node_*` updates.
- **Risks/hotspots:**
  - High ownership complexity (mix lists, free lists, mapped blocks, activation links); cleanup ordering bugs can leak or use-after-free.
  - `mlock` behavior depends on runtime limits (`RLIMIT_MEMLOCK`); warnings are throttled via static `mlock_warned`.
  - Many error paths propagate via `pw_proxy_errorf`; wrong recovery can desync client/server state.
  - Mix lookup by `(direction, port_id, mix_id)` is central; stale mix state can break IO/buffer operations.
- **Study notes:**
  - Follow lifecycle: `node_export()` → `do_node_init()` → client events → `client_node_removed()/clean_node()`.
  - Compare buffer representation transforms here vs `client-node.c` for cross-side consistency (`MemId`/`MemPtr`/FD conversions).
  - Inspect link-target trigger version logic (`trigger_target_v0/v1`) when debugging scheduling behavior.

