# Research: sources/multimedia/pipewire/src/modules/spa/spa-device.c

Source group: `group-025650-6e0d8169aaa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/spa/spa-device.c`
- **Purpose**: Wraps a loaded SPA `Device` interface into a PipeWire `pw_impl_device`, handles lifecycle, optional registration, rule-based property mutation, and error cleanup.
- **Important symbols/configuration**:
  - `struct impl`: private bridge state (`pw_impl_device*`, flags, `spa_handle*`, `spa_device*`, listener hook, optional trailing user-data).
  - `pw_spa_device_new(...)`: creates impl-device, wires callbacks, sets SPA implementation, optionally registers unless `PW_SPA_DEVICE_FLAG_NO_REGISTER`.
  - `pw_spa_device_load(...)`: applies `"device.rules"` via `pw_context_conf_section_match_rules`, loads SPA handle by factory, extracts `SPA_TYPE_INTERFACE_Device`, then delegates to `_new`.
  - `execute_match(...)`: currently supports `"update-props"` rule action.
  - `pw_spa_device_get_user_data(...)`: returns per-instance tail allocation.
- **Dependencies**:
  - PipeWire impl/context APIs: `pw_context_create_device`, `pw_impl_device_*`, `pw_context_load_spa_handle`.
  - SPA APIs: `spa_handle_get_interface`, `spa_hook_*`, `spa_streq`.
  - Properties/rules path depends on context config section `"device.rules"`.
- **Integration role**: Adapter between PipeWire core object model and dynamically loaded SPA device plugins (factory-name driven).
- **Risks/quirks**:
  - `PW_SPA_DEVICE_FLAG_DISABLE` is defined in header but not used here.
  - `pw_spa_device_load` frees `properties` on failure; ownership transfer behavior differs between success/failure paths and must be respected by callers.
  - `impl->unload` exists but appears unused in this file.
- **Study notes**:
  - Trace where `PW_SPA_DEVICE_FLAG_DISABLE` is consumed (if anywhere) to verify feature completeness.
  - Verify caller ownership expectations for `properties` across all load paths.

## `sources/multimedia/pipewire/src/modules/spa/spa-device.h`
- **Purpose**: Public module-local API for creating/loading SPA-backed PipeWire devices.
- **Important symbols/configuration**:
  - `enum pw_spa_device_flags`: `DISABLE`, `NO_REGISTER`.
  - Constructors: `pw_spa_device_new`, `pw_spa_device_load`.
  - Accessor: `pw_spa_device_get_user_data`.
- **Dependencies**:
  - SPA device type (`<spa/monitor/device.h>`) and PipeWire impl API (`<pipewire/impl.h>`).
- **Integration role**: Contract used by other PipeWire modules to instantiate SPA device plugins with optional behavior flags.
- **Risks/quirks**:
  - Flag surface includes `DISABLE`, but implementation file does not act on it directly.
- **Study notes**:
  - Map all call sites to understand which flags are actually exercised in runtime flows.

## `sources/multimedia/pipewire/src/modules/spa/spa-node.c`
- **Purpose**: Wraps a SPA `Node` interface into `pw_impl_node`, including sync/async initialization, optional activation, optional registration, property/rule preprocessing, loop assignment, and cleanup.
- **Important symbols/configuration**:
  - `struct impl`: private node bridge (`pw_impl_node*`, flags, handle/node pointers, listener, `init_pending`, optional user-data).
  - `complete_init(...)`: finalizes initialization; activates if `PW_SPA_NODE_FLAG_ACTIVATE`; registers unless `NO_REGISTER`.
  - `spa_node_result(...)`: listens for result events and completes pending async init when `seq == init_pending`.
  - `pw_spa_node_new(...)`: creates impl-node, sets implementation, chooses async path (`spa_node_sync`) vs immediate completion.
  - `pw_spa_node_load(...)`:
    - Ensures properties exist.
    - Seeds `"clock.quantum-limit"` from context default.
    - Applies `"node.rules"` (`update-props` action).
    - Acquires loop and stores `PW_KEY_NODE_LOOP_NAME`.
    - Loads SPA handle, gets `SPA_TYPE_INTERFACE_Node`, sets `ASYNC` flag when interface result is async.
- **Dependencies**:
  - PipeWire context/loop/node APIs: `pw_context_create_node`, `pw_context_acquire_loop`, `pw_impl_node_*`.
  - SPA node APIs: `spa_handle_get_interface`, `spa_node_sync`, async result macros.
  - Config/rules sections and properties system (`"node.rules"`).
- **Integration role**: Core adapter for dynamically loaded processing nodes, bridging SPA plugin lifecycle and PipeWire node registration/activation policy.
- **Risks/quirks**:
  - Async init correctness depends on matching result sequence IDs; missed/misordered events could stall registration.
  - Failure-path ownership is subtle: `spa_steal_ptr(properties)` only on success path.
  - `init_pending` initialized through async path; correctness relies on event timing and listener setup order (listener is installed before implementation set, which is good).
- **Study notes**:
  - Review `pw_impl_node_set_implementation` and SPA async semantics to confirm no race between initial async completion and listener/result handling.
  - Check where `PW_SPA_NODE_FLAG_ACTIVATE` is set by callers to understand startup behavior.

## `sources/multimedia/pipewire/src/modules/spa/spa-node.h`
- **Purpose**: Declares API and flags for SPA-backed PipeWire node creation/loading.
- **Important symbols/configuration**:
  - `enum pw_spa_node_flags`: `ACTIVATE`, `NO_REGISTER`, `ASYNC`.
  - `pw_spa_node_new`, `pw_spa_node_load`, `pw_spa_node_get_user_data`.
- **Dependencies**:
  - SPA node interface header and PipeWire impl header.
- **Integration role**: Stable interface boundary for other modules that need to materialize SPA nodes with controlled activation/registration behavior.
- **Risks/quirks**:
  - `ASYNC` is both caller-settable and auto-inferred in loader path; mixed usage should be audited for consistency.
- **Study notes**:
  - Compare direct `_new` callers vs `_load` callers to verify async flag handling is uniform.

