# Research: sources/multimedia/pipewire/spa/include/spa/graph/graph.h

Source group: `group-025552-8b14b9c55da6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/include/spa/graph/graph.h`

- **Purpose**: Defines a lightweight SPA node-graph execution model (nodes, ports, links, graph state) as mostly `static inline` API helpers for scheduling and signal-driven processing.
- **Key symbols**: `spa_graph`, `spa_graph_node`, `spa_graph_port`, `spa_graph_link`, `spa_graph_state`; callback vtable `spa_graph_node_callbacks`; run/control APIs like `spa_graph_run`, `spa_graph_finish`, `spa_graph_node_trigger`, link/port/node add-remove/init helpers.
- **Execution model**:  
  - `required`/`pending` counters represent dependency/signal counts.  
  - `spa_graph_run()` resets graph/node pending counters, queues nodes whose pending reaches zero, then processes queued nodes.  
  - `spa_graph_link_trigger()` atomically decrements target state pending and invokes `signal` when it reaches zero.  
  - Node default process path calls `spa_node_process`; non-OK status triggers downstream links immediately.
- **Important configuration/macros**: `SPA_API_GRAPH` controls linkage (`SPA_API_IMPL` or inline), `spa_graph_state_dec` uses `SPA_ATOMIC_DEC`, `spa_debug(...)` is no-op unless overridden, callback dispatch via `spa_graph_node_call`.
- **Dependencies**: SPA utilities (`atomic`, `defs`, `list`, `hook`) and SPA node interfaces (`spa/node/node.h`, `spa/node/io.h`), especially `spa_node_process` and `spa_node_port_reuse_buffer`.
- **Integration role**: Bridges generic `spa_node` processing into a schedulable graph with optional subgraphs (`spa_graph_node_set_subgraph`), parent-graph completion signaling, and explicit port peer wiring.
- **Risks/footguns**:  
  - Counter integrity is manual; incorrect add/remove pairing can corrupt `required` logic and scheduling.  
  - Concurrency assumptions are subtle: only decrement uses atomic op; other state mutations appear unsynchronized.  
  - `spa_graph_run()` only processes nodes initially queued in `pending`; follow-up propagation depends on callback/link signaling behavior.  
  - `spa_graph_port_link`/`unlink` are minimal (single peer pointer), so lifetime/order mistakes can leave stale peers.
- **Study notes**:  
  - Trace `required` increments in `spa_graph_node_add` and `spa_graph_link_add` to understand dependency topology.  
  - Compare `spa_graph_node_impl_default` vs `spa_graph_node_sub_impl_default` for regular-node vs subgraph execution.  
  - Follow non-`SPA_STATUS_OK` behavior in `spa_graph_node_impl_process` to understand early/propagated wakeups and finish signaling.

