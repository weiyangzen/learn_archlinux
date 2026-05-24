# Research: sources/multimedia/sof/src/ipc/ipc4/handler-kernel.c

Source group: `group-025907-3e7ed6b25a47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/CMakeLists.txt`
- **Purpose:** Build wiring for IPC4 sources shared across Zephyr/XTOS, with platform-conditional additions.
- **Important symbols/config:** `add_local_sources(sof ...)`, `CONFIG_LIBRARY` gate for `dai.c`, `is_zephyr(zephyr)`, `CONFIG_AMS` gate for `ams_helpers.c`.
- **Dependencies:** Zephyr build macros (`zephyr_library_sources_ifdef`), `sof_options` include path injection for non-Zephyr via `${RIMAGE_TOP}/src/include`.
- **Integration role:** Determines whether DAI and AMS helper code is compiled, directly shaping runtime IPC4 feature surface.
- **Risks:** Feature mismatch across build targets (library vs firmware, Zephyr vs non-Zephyr) can hide missing symbols until integration.
- **Study notes:** Map build flags to runtime behavior first (`CONFIG_LIBRARY`, `CONFIG_AMS`) before debugging IPC4 feature availability.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/README.md`
- **Purpose:** High-level IPC4 architecture and flow documentation (global/module dispatch, pipeline control, dynamic binding, compound messages).
- **Important symbols/config:** `ipc_cmd()`, `ipc4_process_glb_message()`, `ipc4_process_module_message()`, `ipc4_set_pipeline_state()`, `ipc4_bind()`, `ipc_wait_for_compound_msg()`.
- **Dependencies:** Assumes mailbox interrupt model, pipeline/module runtime graph model, and scheduler-trigger interactions.
- **Integration role:** Conceptual map linking host IPC payloads to firmware handlers and graph operations.
- **Risks:** Describes intent/flow but not all edge-case behavior; implementation may diverge for specific configs.
- **Study notes:** Use this as entry map, then verify each described path in `handler-kernel.c`, `handler-user.c`, and `helper.c`.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/ams_helpers.c`
- **Purpose:** Thin IPC4-to-AMS adapter utilities for producer/consumer registration and payload preparation.
- **Important symbols/config:** `#if CONFIG_AMS`, `ams_helper_register_*`, `ams_helper_unregister_*`, `ams_helper_prepare_payload`; module/instance extraction via `IPC4_MOD_ID()` and `IPC4_INST_ID()`.
- **Dependencies:** AMS APIs (`ams_get_message_type_id`, `ams_register_*`, `ams_unregister_*`) and `comp_dev` identity helpers.
- **Integration role:** Lets modules register AMS message endpoints using IPC4 component IDs.
- **Risks:** UUID-to-message-type lookup failures propagate directly; helpers are unavailable when `CONFIG_AMS` is disabled.
- **Study notes:** Track call sites in modules that emit/consume AMS events; verify lifecycle symmetry (register/unregister).

## FILE: `sources/multimedia/sof/src/ipc/ipc4/dai.c`
- **Purpose:** IPC4 DAI runtime configuration, DMA channel selection, LLP slot allocation/update, and position reporting.
- **Important symbols/config:** `dai_set_link_hda_config`, `dai_config_dma_channel`, `ipc_dai_data_config`, `dai_config`, `dai_dma_release`, `dai_get_unused_llp_slot`, `dai_dma_position_update`; guarded by `ACE_VERSION > ACE_VERSION_1_5`, `CONFIG_COMP_DAI_GROUP`.
- **Dependencies:** Copier config (`ipc4_copier_module_cfg`), DMA APIs, mailbox SW register APIs, DAI driver APIs, IPC4 gateway node IDs.
- **Integration role:** Bridges IPC4 gateway/copier descriptors to actual DMA/DAI runtime state and host-visible position tracking.
- **Risks:** Concurrency sensitivity around LLP slot ownership and register writes; multiple DAI-type branches increase config drift risk; invalid/partial host DMA config can silently route to fallback behavior.
- **Study notes:** Build a per-DAI-type matrix (SSP/DMIC/HDA/ALH/UAOL) for channel/link/LLP behavior; verify reset path releases DMA + clears slot reliably.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/handler-kernel.c`
- **Purpose:** Kernel-side IPC4 command ingress/egress, top-level dispatch, compound-reply synchronization, power-state and core-state control.
- **Important symbols/config:** `ipc_cmd`, `ipc4_process_glb_message`, `ipc4_process_module_message`, `ipc_wait_for_compound_msg`, `ipc_compound_*`, `ipc4_module_process_d0ix`, `ipc4_module_process_dx`, `msg_data`, `msg_reply`, `msg_notify`.
- **Dependencies:** IPC mailbox/msg framework, PM runtime, CPU core enable/disable, user handler delegation (`ipc4_user_process_*`), optional library manager.
- **Integration role:** Central control-plane bridge between host IPC4 requests and user-space/module operations, including reply policy.
- **Risks:** Global mutable message context and delayed-reply bookkeeping are timing-sensitive; fixed compound wait retries can fail under scheduling pressure; power-transition paths have strict state prerequisites.
- **Study notes:** Follow one end-to-end transaction (`ipc_cmd` -> handler -> reply composition) and separate same-core vs secondary-core reply paths.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/handler-user.c`
- **Purpose:** User-facing IPC4 global/module command handlers: pipeline lifecycle/state, module lifecycle/bind/unbind, config get/set (including large/vendor blocks), IPC gateway, chain DMA.
- **Important symbols/config:** `ipc4_set_pipeline_state`, `ipc4_pipeline_prepare`, `ipc4_pipeline_trigger`, `ipc4_init_module_instance`, `ipc4_bind_module_instance`, `ipc4_set/get_large_config_module_instance`, `ipc4_set_vendor_config_module_instance`, `ipc4_user_process_glb_message`, `ipc4_user_process_module_message`.
- **Dependencies:** Pipeline and component core APIs, IDC cross-core dispatch, mailbox payload/caching, driver ops (`set/get_attribute`, `set/get_large_config`), chain DMA and gateway features (`CONFIG_COMP_CHAIN_DMA`, `CONFIG_IPC4_GATEWAY`).
- **Integration role:** Implements most host-visible IPC4 functionality not handled at kernel-control level.
- **Risks:** Complex state machine and multi-pipeline multi-core sequencing can fail partially; TLV parsing/size handling is security-critical; many message types intentionally return `IPC4_UNAVAILABLE`.
- **Study notes:** Validate transitions by command+current-state table; pay special attention to delayed trigger behavior and vendor TLV block semantics.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/helper.c`
- **Purpose:** Core IPC4 utility layer for component/pipeline creation/free, binding/unbinding buffers, driver lookup/registration, format conversion helpers, and chain-DMA helpers.
- **Important symbols/config:** `comp_new_ipc4`, `ipc_pipeline_new/free`, `ipc_comp_connect/disconnect`, `ipc4_get_comp_drv`, `ipc4_get_comp_dev`, `ipc4_add_comp_dev`, `ipc4_process_on_core`, `ipc4_audio_format_to_stream_params`, `ipc4_update_*_format`; config-heavy (`CONFIG_LIBRARY`, `RIMAGE_MANIFEST`, `CONFIG_ZEPHYR_DP_SCHEDULER`, `CONFIG_CROSS_CORE_STREAM`, `CONFIG_COMP_CHAIN_DMA`).
- **Dependencies:** Component registry, firmware manifest/module metadata, lib manager, pipeline/buffer/ring-buffer APIs, cross-core IDC, scheduler domain controls.
- **Integration role:** Main “glue” layer translating IPC4 identifiers/payloads into runtime objects and interconnections.
- **Risks:** High complexity and many config forks; cross-core bind/unbind synchronization is delicate; manifest entry/index assumptions can break module lookup; partial-failure cleanup paths are critical.
- **Study notes:** Study in slices: (1) module creation/driver resolution, (2) pipeline create/complete/free, (3) bind/unbind with cross-core/DP cases.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/logging.c`
- **Purpose:** IPC4 logging control for supported backends (ADSP mtrace or SOF probe), including runtime enable/disable and notification pacing.
- **Important symbols/config:** backend exclusivity check, `ipc4_logging_enable_logs`, `ipc4_logging_shutdown`, mtrace hook (`mtrace_log_hook_unlocked`), aging timer constants, notify threshold.
- **Dependencies:** Zephyr logging backends, IPC notify path (`ipc_send_buffer_status_notify`), workqueue/timer primitives, boot test hook.
- **Integration role:** Connects host log-state IPC control to actual firmware log backend behavior and host notification cadence.
- **Risks:** Runtime filter effect depends on build flags; notification timing logic is core-affinity sensitive; backend switching/init ordering must stay consistent.
- **Study notes:** Verify behavior under each backend config and confirm disable path flushes pending work before backend teardown.

## FILE: `sources/multimedia/sof/src/ipc/ipc4/notification.c`
- **Purpose:** Build and send IPC4 resource-event notifications with optional filtering mask.
- **Important symbols/config:** `notification_mask`, `ipc4_update_notification_mask`, `send_resource_notif`, `send_copier_gateway_xrun_notif_msg`, `send_gateway_xrun_notif_msg`, `send_mixer_underrun_notif_msg`, `send_process_data_error_notif_msg`.
- **Dependencies:** IPC notification pool allocator, IPC message send APIs, IPC4 notification/event structs.
- **Integration role:** Unified outbound event path for XRUN/mixer underrun/process-data errors from runtime components to host.
- **Risks:** Pool exhaustion drops notifications (`false` return); some events are silently filtered; payload union copy mismatch triggers assert path.
- **Study notes:** Track callers’ handling of boolean send result; confirm mask update semantics match host expectations for enable/disable bits.

