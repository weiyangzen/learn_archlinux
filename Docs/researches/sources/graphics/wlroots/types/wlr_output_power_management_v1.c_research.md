# Research: sources/graphics/wlroots/types/wlr_output_power_management_v1.c

Source group: `group-022313-ba743290bb59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/types/wlr_linux_drm_syncobj_v1.c`
- **Purpose:** Implements `linux-drm-syncobj-v1` server protocol: imports DRM timeline syncobjs, attaches per-surface acquire/release points, and coordinates commit/release synchronization.
- **Key symbols/config:** `wlr_linux_drm_syncobj_manager_v1_create`, `surface_handle_client_commit`, `lock_surface_commit`, `wlr_linux_drm_syncobj_v1_get_surface_state`, `LINUX_DRM_SYNCOBJ_V1_VERSION=1`; feature gates `HAVE_LINUX_SYNC_FILE` and `check_syncobj_eventfd`.
- **Dependencies/integration:** Wayland resources, `wlr_surface_synced`, `wlr_addon`, DRM ioctls/caps (`DRM_CAP_SYNCOBJ_TIMELINE`, `DRM_IOCTL_SYNCOBJ_EVENTFD`), timeline waiter/merger helpers, dmabuf implicit sync merge path.
- **Risks:** Strict protocol validation rejects bad commit patterns (no buffer/points, conflicting points); sync wait failures map to OOM-style failure path; lifetime complexity across inert resources, pending/current state, and async waiters.
- **Study notes:** Trace where `current.release_merger` is consumed in renderer/output paths; verify timeline waiter cleanup paths during surface destruction.

### `sources/graphics/wlroots/types/wlr_output_layer.c`
- **Purpose:** Minimal lifecycle for `wlr_output_layer` objects attached to an output.
- **Key symbols/config:** `wlr_output_layer_create`, `wlr_output_layer_destroy`; initializes addon set and `events.feedback`.
- **Dependencies/integration:** Linked into `output->layers`, uses addon framework for extensibility.
- **Risks:** Destruction asserts no feedback listeners remain; caller must detach listeners first.
- **Study notes:** Find producers/consumers of `events.feedback` to understand layer-feedback contract.

### `sources/graphics/wlroots/types/wlr_output_layout.c`
- **Purpose:** Maintains logical output arrangement and geometry queries (contains/intersects/closest/adjacent/farthest).
- **Key symbols/config:** `wlr_output_layout_add[_auto]`, `output_layout_reconfigure`, `wlr_output_layout_get_box`, `wlr_output_layout_adjacent_output`; auto outputs placed to the right of rightmost manual output.
- **Dependencies/integration:** Hooks output commit events (mode/scale/transform changes), uses `wlr_addon` to bind outputs to layout entries, updates output globals when resolution validity changes.
- **Risks:** Auto-layout policy is simple and deterministic but may surprise multi-monitor UX; many operations depend on effective resolution and transform correctness.
- **Study notes:** Follow parent code that sets manual vs auto outputs; inspect callers relying on direction search heuristics.

### `sources/graphics/wlroots/types/wlr_output_management_v1.c`
- **Purpose:** Implements `wlr-output-management-unstable-v1` protocol for advertising heads/modes and accepting test/apply configurations.
- **Key symbols/config:** `OUTPUT_MANAGER_VERSION=4`; `wlr_output_manager_v1_set_configuration`, `config_finalize`, `config_validate_serial`, `wlr_output_configuration_v1_build_state`, per-head state bitmask (`HEAD_STATE_*`).
- **Dependencies/integration:** Integrates with `wlr_output`/backend atomic state, tracks client resources per head/mode, emits manager events `apply`/`test`/`destroy`.
- **Risks:** Serial mismatch cancels and destroys config; many inert-resource paths; custom-mode virtual resources require careful cleanup to avoid stale mode objects.
- **Study notes:** Trace compositor-side handlers for `events.apply/test` and outcome reporting via `send_succeeded/failed`.

### `sources/graphics/wlroots/types/wlr_output_power_management_v1.c`
- **Purpose:** Implements output power control protocol (`set_mode` ON/OFF per output).
- **Key symbols/config:** `OUTPUT_POWER_MANAGER_V1_VERSION=1`; `output_power_manager_get_output_power`, `output_power_handle_set_mode`.
- **Dependencies/integration:** Emits `manager->events.set_mode` for compositor policy/backend action; listens to output commit/destroy to mirror state and fail broken resources.
- **Risks:** One management object per output enforced at runtime; inert output resource handling may silently fail requests.
- **Study notes:** Check compositor event handler that translates set_mode to output enable/disable commits.

### `sources/graphics/wlroots/types/wlr_output_swapchain_manager.c`
- **Purpose:** Prepares output buffers/swapchains for multi-output backend test commits, with fallback from explicit to implicit modifiers.
- **Key symbols/config:** `wlr_output_swapchain_manager_prepare/apply/finish`, `manager_output_prepare`, `manager_test`, `swapchain_is_compatible`.
- **Dependencies/integration:** Uses output allocator, format negotiation (`output_pick_format`, DRM modifiers), backend `wlr_backend_test`.
- **Risks:** Fails on zero resolution or format incompatibility; implicit-modifier fallback only if `DRM_FORMAT_MOD_INVALID` supported; internal state requires `prepare` before `get_swapchain`.
- **Study notes:** Map how callers sequence `prepare -> backend commit -> apply` and handle partial test failures.

### `sources/graphics/wlroots/types/wlr_pointer.c`
- **Purpose:** Core pointer device init/teardown and button-state tracking.
- **Key symbols/config:** `wlr_pointer_init/finish`, `wlr_pointer_notify_button`; maintains pressed button set with `WLR_POINTER_BUTTONS_CAP`.
- **Dependencies/integration:** Builds on generic `wlr_input_device`; emits pointer events signals for compositor input stack.
- **Risks:** `finish` synthesizes release events for all pressed buttons; consumers must tolerate late synthetic releases.
- **Study notes:** Inspect motion/axis gesture event producers in backend/input code for full pointer pipeline.

### `sources/graphics/wlroots/types/wlr_pointer_constraints_v1.c`
- **Purpose:** Implements locked/confined pointer constraints protocol with synchronized per-surface state.
- **Key symbols/config:** constraint creation in `pointer_constraint_create`; state via `wlr_surface_synced` (`region`, `cursor_hint`), activation APIs `send_activated/deactivated`.
- **Dependencies/integration:** Seat pointer resources, surface input region, pixman regions, lifetime modes (persistent/oneshot).
- **Risks:** Destroy re-entrancy handled via `destroying` flag; oneshot deactivation destroys constraint; duplicate constraints (same surface+seat) rejected.
- **Study notes:** Review seat logic that chooses active constraint and applies region clipping/locking behavior.

### `sources/graphics/wlroots/types/wlr_pointer_gestures_v1.c`
- **Purpose:** Implements unstable pointer gestures protocol (swipe/pinch/hold objects and event fanout).
- **Key symbols/config:** `POINTER_GESTURES_VERSION=3`; send helpers `send_*_begin/update/end`; resource creators `get_swipe/pinch/hold_gesture`.
- **Dependencies/integration:** Routes only to resources matching focused seat+client; relies on seat pointer focus state and serial generation.
- **Risks:** Inert gesture resources (invalid pointer resource) remain but never receive events; no explicit cleanup on manager destroy beyond global teardown/list link removal.
- **Study notes:** Follow where gesture events originate (libinput/backend) and how seat focus transitions affect delivery.

### `sources/graphics/wlroots/types/wlr_pointer_warp_v1.c`
- **Purpose:** Provides protocol to request pointer warp events from client to compositor policy layer.
- **Key symbols/config:** `POINTER_WARP_VERSION=1`; request handler `pointer_warp_handle_warp_pointer`; emits `events.warp`.
- **Dependencies/integration:** Converts Wayland fixed coords to doubles; requires valid `wlr_seat_client` from pointer resource.
- **Risks:** No built-in authorization/policy checks here; compositor must validate serial/surface/seat before applying warp.
- **Study notes:** Locate listener on `events.warp` to see security and focus constraints.

### `sources/graphics/wlroots/types/wlr_presentation_time.c`
- **Purpose:** Implements `wp_presentation` feedback lifecycle, from client request on a surface to present/discard events after output presentation.
- **Key symbols/config:** `PRESENTATION_VERSION=2`; per-surface addon+synced state holding pending/current feedback; `wlr_presentation_surface_[textured/scanned_out]_on_output`.
- **Dependencies/integration:** Hooks output commit/present/destroy; maps output present event to protocol payload (`seq`, `refresh`, flags).
- **Risks:** Correctness depends on commit sequence matching (`commit_seq`); feedback objects destroyed/discarded on many paths; v1 adaptive-sync path forces refresh=0.
- **Study notes:** Track where render pipeline calls textured vs scanned-out helpers to understand zero-copy flag semantics.

### `sources/graphics/wlroots/types/wlr_primary_selection.c`
- **Purpose:** Core primary-selection source abstraction and seat-level selection request/set handling.
- **Key symbols/config:** `wlr_primary_selection_source_init/destroy/send`, `wlr_seat_request_set_primary_selection`, `wlr_seat_set_primary_selection`.
- **Dependencies/integration:** Uses seat serial validation and event signaling for compositor arbitration.
- **Risks:** Serial supersession guard (`UINT32_MAX/2` wrap logic) can reject stale requests; setting new source destroys old source immediately.
- **Study notes:** Pair with protocol frontend (`wlr_primary_selection_v1.c`) for full client-facing behavior.

### `sources/graphics/wlroots/types/wlr_primary_selection_v1.c`
- **Purpose:** Implements unstable primary selection Wayland protocol: source offers, per-seat devices, and selection propagation to focused keyboard client.
- **Key symbols/config:** `DEVICE_MANAGER_VERSION=1`; `create_offer`, `device_handle_set_selection`, `get_or_create_device`.
- **Dependencies/integration:** Bridges client-provided source MIME types to core `wlr_primary_selection_source`; listens seat focus and set_primary_selection events.
- **Risks:** Many inert-resource cases; duplicate MIME offers ignored; source can keep accepting offers after finalized (logged but allowed).
- **Study notes:** Inspect keyboard-focus policy interactions and how offer invalidation on selection change affects client UX.

### `sources/graphics/wlroots/types/wlr_region.c`
- **Purpose:** Server-side implementation of `wl_region` objects backed by `pixman_region32_t`.
- **Key symbols/config:** `region_add`, `region_subtract`, `region_create`, `wlr_region_from_resource`.
- **Dependencies/integration:** Used by compositor/surface protocols for input/opaque/damage region semantics.
- **Risks:** `subtract` intentionally unions then subtracts same rect (effectively clears that rect regardless prior state); verify this matches intended Wayland semantics in surrounding code paths.
- **Study notes:** Confirm region op behavior against wl_region spec expectations.

### `sources/graphics/wlroots/types/wlr_relative_pointer_v1.c`
- **Purpose:** Implements relative pointer protocol manager and per-pointer objects.
- **Key symbols/config:** `RELATIVE_POINTER_MANAGER_VERSION=1`; creation in `get_relative_pointer`; send path `send_relative_motion`.
- **Dependencies/integration:** Filters delivery to focused seat client and matching pointer resource; listens for seat/pointer destruction.
- **Risks:** Inert resources when pointer invalid; resource/user-data cleanup order must avoid use-after-free on destroy callbacks.
- **Study notes:** Follow compositor input loop where relative motion is generated and consumed.

### `sources/graphics/wlroots/types/wlr_screencopy_v1.c`
- **Purpose:** Implements unstable screencopy protocol for full/region capture with shm or dmabuf target buffers and optional damage tracking.
- **Key symbols/config:** `SCREENCOPY_MANAGER_VERSION=3`; `capture_output`, `frame_handle_copy[_with_damage]`, copy backends `frame_shm_copy`/`frame_dma_copy`.
- **Dependencies/integration:** Uses output commit pipeline, renderer texture read/render pass, output swapchain lock APIs, per-client damage accumulators on output precommit.
- **Risks:** Strict buffer validation (size/format/stride/type) and many failure exits; frame holds output render/cursor locks until completion; out-of-bounds region checks done at commit time.
- **Study notes:** Inspect compositor behavior under high frame rate and multiple clients; verify damage semantics reset/accumulate as expected.

### `sources/graphics/wlroots/types/wlr_security_context_v1.c`
- **Purpose:** Implements security-context protocol where a parent client creates a listening socket context; accepted child clients inherit metadata (`app_id`, `sandbox_engine`, `instance_id`).
- **Key symbols/config:** `SECURITY_CONTEXT_MANAGER_V1_VERSION=1`; `create_listener`, `security_context_handle_commit`, lookup API `wlr_security_context_manager_v1_lookup_client`.
- **Dependencies/integration:** Uses WL event loop FD watchers, socket validation (`fstat`, `SO_ACCEPTCONN`), child `wl_client_create`, manager `events.commit`.
- **Risks:** FD lifecycle/event-source cleanup is critical; nested contexts explicitly forbidden; metadata copy failures trigger client no-memory path after accept.
- **Study notes:** Review compositor global filter and policy that consumes `events.commit` + lookup state.

### `sources/graphics/wlroots/types/wlr_server_decoration.c`
- **Purpose:** Implements KDE server-decoration protocol manager and per-surface decoration mode negotiation.
- **Key symbols/config:** `wlr_server_decoration_manager_set_default_mode`, `server_decoration_handle_request_mode`.
- **Dependencies/integration:** Tracks manager resources for broadcasting default mode; per-decoration binds to surface destroy.
- **Risks:** Protocol accepts client mode request directly; compositor must observe `events.mode` if policy wants to override/validate.
- **Study notes:** Check integration with xdg shell decoration logic to resolve client/server-side decoration precedence.

### `sources/graphics/wlroots/types/wlr_session_lock_v1.c`
- **Purpose:** Implements ext-session-lock protocol: lock object lifecycle, per-output lock surfaces, configure/ack and strict commit validation.
- **Key symbols/config:** `SESSION_LOCK_VERSION=1`; `wlr_session_lock_v1_send_locked/destroy`, lock-surface role hooks (`client_commit`, `commit`, `destroy`), configure queue/serial handling.
- **Dependencies/integration:** Uses surface roles and `wlr_surface_synced`; output destroy listeners; manager emits `new_lock`.
- **Risks:** Many inert-object states (lock finished, stale lock_surface); protocol errors for premature/null/mismatched commits; unlock allowed only after `locked` event sent.
- **Study notes:** Trace compositor-side lock controller that decides accept/reject and drives configure sizing per output.

### `sources/graphics/wlroots/types/wlr_shm.c`
- **Purpose:** Implements `wl_shm` globals, pools, and wl_buffer-backed `wlr_buffer` objects, including resilient SIGBUS handling for client-shrunk files.
- **Key symbols/config:** `SHM_VERSION=2`; `mapping_create/drop`, `pool_handle_create_buffer/resize`, `buffer_begin_data_ptr_access` installs SIGBUS handler with lock-free atomic linked list.
- **Dependencies/integration:** Wayland shm protocol, pix format conversion helpers, `wlr_buffer` resource-interface registration.
- **Risks:** Signal-handler complexity (async-signal-safety caveat noted for `mmap`); mapping lifetime split between pool ownership and in-flight accesses; strict stride/size checks gate safety.
- **Study notes:** High-value file for memory-safety review; inspect concurrent access assumptions and signal restoration paths.

### `sources/graphics/wlroots/types/wlr_single_pixel_buffer_v1.c`
- **Purpose:** Implements single-pixel-buffer protocol by exposing 1x1 read-only `wlr_buffer` resources.
- **Key symbols/config:** `SINGLE_PIXEL_MANAGER_VERSION=1`; `create_u32_rgba_buffer`; `buffer_begin_data_ptr_access` returns ARGB8888 byte.
- **Dependencies/integration:** Registers custom buffer resource interface; integrates anywhere generic `wlr_buffer` is accepted.
- **Risks:** Color conversion compresses 32-bit channels to 8-bit via scaling; potential precision expectations mismatch but protocol-compatible.
- **Study notes:** Useful for solid-color surfaces/cursors; verify compositor fast-paths for 1x1 textures.

### `sources/graphics/wlroots/types/wlr_subcompositor.c`
- **Purpose:** Implements `wl_subcompositor`/`wl_subsurface`: hierarchy, z-order, synchronized/desynchronized commit behavior.
- **Key symbols/config:** `subsurface_is_synchronized`, `subsurface_handle_place_above/below`, cached commit lock/unlock (`wlr_surface_lock_pending`), `subsurface_handle_parent_commit`.
- **Dependencies/integration:** Uses dedicated surface role, parent `wlr_surface_synced` states to carry position/order across commits.
- **Risks:** Commit caching logic is subtle; sync ancestry affects whether child commits are deferred; ordering errors can break scene graph determinism.
- **Study notes:** Cross-read with `wlr_surface` commit pipeline to understand when pending/current subsurface lists are applied.

### `sources/graphics/wlroots/types/wlr_switch.c`
- **Purpose:** Core switch input device wrapper (e.g., lid/tablet-mode toggles).
- **Key symbols/config:** `wlr_switch_init/finish`, `events.toggle`.
- **Dependencies/integration:** Built on `wlr_input_device`.
- **Risks:** Minimal; destruction asserts listeners cleaned up.
- **Study notes:** Find backend emitters for toggle events and compositor policy handlers.

### `sources/graphics/wlroots/types/wlr_tablet_pad.c`
- **Purpose:** Core tablet pad device lifecycle and event channels.
- **Key symbols/config:** `wlr_tablet_pad_init/finish`; events (`button`, `ring`, `strip`, `attach_tablet`); `groups` list and device `paths`.
- **Dependencies/integration:** Generic input device base.
- **Risks:** Ownership TODO: pad does not own `wlr_tablet_pad_group`; logs error if groups remain on finish.
- **Study notes:** Inspect group lifecycle management elsewhere to avoid leaks/dangling group links.

### `sources/graphics/wlroots/types/wlr_tablet_tool.c`
- **Purpose:** Core tablet (tool) input device lifecycle.
- **Key symbols/config:** `wlr_tablet_init/finish`; events (`axis`, `proximity`, `tip`, `button`); `paths` array cleanup.
- **Dependencies/integration:** Generic input device base.
- **Risks:** Minimal; relies on callers to detach listeners and manage backend-side tool objects.
- **Study notes:** Pair with tablet-v2 protocol implementation for client delivery semantics.

### `sources/graphics/wlroots/types/wlr_tearing_control_v1.c`
- **Purpose:** Implements tearing-control protocol: per-surface presentation hint objects synchronized to commits.
- **Key symbols/config:** `TEARING_CONTROL_MANAGER_VERSION=1`; `get_tearing_control`, `set_presentation_hint`, query API `surface_hint_from_surface`.
- **Dependencies/integration:** Uses `wlr_addon` + `wlr_surface_synced`; emits manager `new_object` and object `set_hint/destroy`.
- **Risks:** One hint object per surface enforced; default fallback is `VSYNC` when no addon; hint change notification only on commit boundary.
- **Study notes:** Trace where compositor/renderer reads hint and maps it to backend tearing/vsync policy.

