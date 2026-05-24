# Research: sources/gaming/wine/dlls/mf/topology_loader.c

Source group: `group-019000-a140ab950e67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mf/topology.c`

- **Purpose**
  - Implements Wine’s Media Foundation topology object model: `IMFTopology`, `IMFTopologyNode`, type-handler helpers, and sequencer-related factory stubs.
  - Owns node graph storage, node/edge connect-disconnect mechanics, attribute forwarding, and object/type metadata for MF pipeline construction.

- **Important symbols / configuration**
  - Core structs: `topology`, `topology_node`, `node_stream(s)`, `type_handler`, `seq_source`, `segment_offset`.
  - ID generators: `next_topology_id`, `next_node_id`, `topology_generate_id()`.
  - Public factories/exports: `MFCreateTopology`, `MFCreateTopologyNode`, `MFGetTopoNodeCurrentType`, `MFCreateSequencerSource`, `MFCreateSequencerSegmentOffset`.
  - Graph ops: `topology_add_node`, `topology_clear`, `topology_node_connect_output`, `topology_node_disconnect_output`, `topology_node_disconnect`.
  - Media-type plumbing: `topology_node_set/get_*PrefType`, `topology_node_get_type_handler()`, `type_handler_*`.
  - Uses per-node `CRITICAL_SECTION` for connection/object/type mutation.

- **Dependencies**
  - MF/COM APIs from `mfidl.h`; Win32 atomics/CS from `winbase.h`.
  - Wine helpers from `mf_private.h` (`mf_array_reserve`, debug helpers, shared MF internals).
  - COM interfaces queried dynamically: `IMFTransform`, `IMFStreamSink`, `IMFStreamDescriptor`, `IPersist*`, etc.

- **Integration role**
  - Foundational runtime representation used by topology loader (`topology_loader.c`) and likely session/pipeline setup paths in `mf`/`mfplat`.
  - Provides adapter behavior for nodes lacking native `IMFMediaTypeHandler` via `type_handler`.

- **Risks / edge cases**
  - `topology_CloneFrom()` returns `S_OK` unconditionally even if intermediate clone/connect/copy steps fail; can hide partial-clone failures.
  - Several getters (`GetNodeType`, `GetTopoNodeID`, input/output count getters) do not validate output pointers; potential null-deref vs COM-style `E_POINTER`.
  - Complex lock and refcount interactions in connect/disconnect paths; correctness depends on strict call patterns.
  - `IMFSequencerSource` methods are mostly `E_NOTIMPL`; behavior gaps for apps expecting sequencer features.

- **Study notes**
  - Read as three layers: attribute-forwarding COM boilerplate, graph/connectivity logic, then media-type handler abstraction.
  - Verify lifecycle by following AddRef/Release around connections: each edge increments refs on both endpoint nodes.
  - For debugging in Wine, `+mfplat` traces here are high value for topology mutation/type negotiation flow.

---

## `sources/gaming/wine/dlls/mf/topology_loader.c`

- **Purpose**
  - Implements `IMFTopoLoader::Load`: resolves a partial MF topology into a connectable/playable graph by negotiating media types and inserting transforms (effects/decoders/converters) as needed.
  - Handles optional-branch traversal and post-resolve DXVA/D3D-aware sink wiring.

- **Important symbols / configuration**
  - `enum connect_method` + `connect_method_from_mf()` map MF flags (`MF_CONNECT_*`) to loader strategy.
  - Branch abstraction: `topology_branch` (`up`/`down` node+stream+handler), with create/destroy/clone/optional helpers.
  - Type negotiation core:
    - `topology_branch_find_best_type()`
    - `topology_branch_connect_direct()`
    - `topology_branch_connect_indirect()` (uses `MFTEnumEx`).
  - Upstream attribute propagation: `update_media_type_from_upstream()` copies common audio/video attributes.
  - DXVA integration: `topology_loader_connect_d3d_aware_sink()`, `topology_node_set_device_manager()`, `stream_sink_get_device_manager()`.
  - Entry points: `topology_loader_Load()`, `MFCreateTopoLoader()`.

- **Dependencies**
  - MF interfaces (`mfidl.h`) plus EVR/D3D/DXVA headers (`evr.h`, `d3d9.h`, `dxva2api.h`).
  - Internal functions/types from `mf_private.h` and `topology.c` (`create_topology`, `topology_node_get_type`, `topology_node_get_type_handler`, etc.).
  - Transform discovery/activation via `MFTEnumEx` and `IMFActivate`.

- **Integration role**
  - Sits between app-provided topology and execution components; materializes implicit transforms and finalizes node attributes required for playback.
  - Complements `topology.c`: loader clones/resolves nodes, then relies on topology/node APIs for graph edits and type state.

- **Risks / edge cases**
  - Recursive resolve (`topology_loader_resolve_node`) assumes manageable graph shape; no explicit cycle detection visible.
  - Optional branch support is partial (`MF_CONNECT_AS_OPTIONAL_BRANCH` logged as FIXME).
  - Device-manager propagation loop calls `IMFTopologyNode_GetInput(node, 0, ...)` inside an index loop, so it repeatedly checks input 0; likely under-propagates for multi-input transforms.
  - Indirect insertion success depends heavily on MFT availability and handler behavior; failures collapse to MF codec/transform errors.

- **Study notes**
  - Follow load flow in order: `clone_topology()` → source-node queue → `topology_loader_resolve_node()` recursion → `topology_loader_resolve_complete()`.
  - For compatibility issues, inspect which connect mode failed first (direct/converter/decoder) and whether upstream attributes were propagated before compare.
  - D3D-aware behavior is post-resolve, not part of initial branch negotiation; keep that separation in mind when debugging GPU-path failures.

