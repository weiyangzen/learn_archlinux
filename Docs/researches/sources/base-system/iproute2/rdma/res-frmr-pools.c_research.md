# Research: sources/base-system/iproute2/rdma/res-frmr-pools.c

Source group: `group-003353-06498476b8d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/iproute2/rdma/.gitignore](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/.gitignore)
- Purpose & integration: Ignores the built `rdma` executable in this subdir.
- Key config: Single ignore entry `rdma`.
- Dependencies: Tied to local build output naming in `Makefile`.
- Risks & study notes: If binary name changes, ignore rule must be updated to avoid dirty worktrees.

## [sources/base-system/iproute2/rdma/Makefile](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/Makefile)
- Purpose & integration: Builds and installs the RDMA CLI (`rdma`) as part of iproute2 tooling.
- Key symbols/config: `include ../config.mk`, `CFLAGS += -I./include/uapi/`, `RDMA_OBJ` object list, `TARGETS += rdma`, `install` to `$(SBINDIR)`.
- Dependencies: Common iproute2 build variables/macros (`QUIET_LINK`, `LIBS`, `LDFLAGS`, `LDLIBS`, `DESTDIR`).
- Risks & study notes: Manual object list can drift from source files; verify `RDMA_OBJ` whenever adding/removing modules.

## [sources/base-system/iproute2/rdma/dev.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/dev.c)
- Purpose & integration: Implements `rdma dev` subcommands (`show/add/delete/set`) and device-level attribute formatting.
- Key symbols/config: `cmd_dev`, `dev_parse_cb`, setters (`dev_set_name`, `dev_set_netns`, `dev_set_dim_*`), creators/deleters (`dev_add`, `_dev_del`), capability mapping via split LOW/HIGH flag tables for 32-bit enum safety.
- Dependencies: `rdma.h` command framework, libmnl attr parsing, RDMA netlink attrs/commands, filesystem open of network namespaces.
- Risks & study notes: Device type parsing currently only recognizes `"smi"`; capability/name tables can drift from kernel enums; GUID formatting relies on host byte layout via `memcpy` pattern.

## [sources/base-system/iproute2/rdma/link.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/link.c)
- Purpose & integration: Implements `rdma link` commands for listing link/port state and creating/deleting RDMA links.
- Key symbols/config: `cmd_link`, `link_parse_cb`, capability decoder `caps_to_str`, state/phys-state string maps, `link_add_*`/`_link_del`.
- Dependencies: Shared command execution (`rd_exec_link`, `rd_exec_require_dev`), RDMA netlink attrs for port/netdev/link type.
- Risks & study notes: Explicitly rejects switch-style responses (requires `PORT_INDEX`); capability labels include typos/legacy names that may confuse output interpretation.

## [sources/base-system/iproute2/rdma/monitor.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/monitor.c)
- Purpose & integration: Implements `rdma monitor`, subscribing to RDMA notify multicast events and printing event stream.
- Key symbols/config: `mon_is_supported` precheck via `RDMA_NLDEV_CMD_SYS_GET`, `mon_show_cb` event printer, group join `RDMA_NL_GROUP_NOTIFY`.
- Dependencies: `rdma.h`, `utils.h`, libmnl socket operations, JSON printer lifecycle.
- Risks & study notes: Long-running receive loop with minimal shutdown handling in this unit; unknown event types are surfaced numerically (`[UNKNOWN 0x..]`) which is good for forward compatibility.

## [sources/base-system/iproute2/rdma/rdma.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/rdma.c)
- Purpose & integration: Top-level CLI entry point; parses global flags and dispatches to object handlers (`dev/link/resource/system/statistic/monitor`).
- Key symbols/config: `main`, `rd_cmd`, `rd_batch`, `rd_init` (device map bootstrap), global `json` flag, options `-V -d -j -p -r -f -b -o`.
- Dependencies: `rdma.h` framework, `version.h`, `color.h`, batching helper `do_batch`.
- Risks & study notes: Two-level `-d` behavior (`show_details` then `show_driver_details`) is non-obvious; all command handlers rely on prior successful `rd_init`.

## [sources/base-system/iproute2/rdma/rdma.h](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/rdma.h)
- Purpose & integration: Central public header for RDMA CLI internals (state structs, command interfaces, netlink/print helpers).
- Key symbols/config: `struct rd` runtime context, `struct rd_cmd`, filter/dev-map types, bitmap helper macros, function declarations for all command families.
- Dependencies: libmnl, kernel RDMA headers (`rdma_netlink.h`, `rdma_user_cm.h`), iproute2 list/json/utils layers.
- Risks & study notes: `struct rd` is shared mutable state across many modules; understanding field ownership/reset rules is key when extending commands.

## [sources/base-system/iproute2/rdma/res-cmid.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-cmid.c)
- Purpose & integration: Resource view for CM IDs (`resource show cm_id`), including state, protocol space, endpoints, and owner process.
- Key symbols/config: `cm_id_state_to_str`, `cm_id_ps_to_str`, `ss_ntop`, `res_cm_id_line`, parse callbacks for indexed and nested tables.
- Dependencies: `res.h` filtering/printing framework, sockaddr parsing/inet conversion, task-name lookup.
- Risks & study notes: Address parsing rejects unknown families; filter path depends on optional attrs being present and consistent with kernel payloads.

## [sources/base-system/iproute2/rdma/res-cq.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-cq.c)
- Purpose & integration: Resource view for completion queues (`resource show cq`) with optional raw mode.
- Key symbols/config: `poll_ctx_to_str`, `print_cq_dim_setting`, `res_cq_line`/`res_cq_line_raw`, idx/nested parse callbacks.
- Dependencies: `res.h`, shared filter helpers, RDMA attr IDs for CQE/users/poll context/ctxn.
- Risks & study notes: Requires both `RES_CQE` and `RES_USECNT`; raw-mode and decoded-mode behavior diverge, so tests should cover both.

## [sources/base-system/iproute2/rdma/res-ctx.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-ctx.c)
- Purpose & integration: Resource view for RDMA contexts (`resource show ctx`).
- Key symbols/config: `res_ctx_line`, `res_ctx_idx_parse_cb`, `res_ctx_parse_cb`.
- Dependencies: `res.h` print/filter helpers; optional process ownership attrs (`PID`/`KERN_NAME`).
- Risks & study notes: Minimal validation beyond presence of `CTXN`; correctness largely depends on shared parser and filter routines.

## [sources/base-system/iproute2/rdma/res-frmr-pools.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-frmr-pools.c)
- Purpose & integration: Shows and configures FRMR pool resources (`resource show/set frmr_pools`), including aging and pinned handles.
- Key symbols/config: `decode_pool_key`, `res_frmr_pools_line`, setters `res_frmr_pools_one_set_aging` and `_pinned`, pool key format `vendor:num_dma_blocks:access_flags:ats`.
- Dependencies: `res.h`, nested netlink attrs for FRMR key fields, numeric parsing helpers (`get_u32`, `strtoull`).
- Risks & study notes: `res_frmr_pools_idx_parse_cb` is a no-op (no indexed fast path); key-string parsing is strict and error-prone for users.

## [sources/base-system/iproute2/rdma/res-mr.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-mr.c)
- Purpose & integration: Resource view for memory regions (`resource show mr`) with decoded and raw representations.
- Key symbols/config: `res_mr_line`, `res_mr_line_raw`, keys/length/pdn/pid reporting, idx/nested parse callbacks.
- Dependencies: `res.h`, process-name lookup, shared filter functions.
- Risks & study notes: `MRLEN` is mandatory; when `show_raw` is enabled, decode details are bypassed, so behavior differs by global flag.

## [sources/base-system/iproute2/rdma/res-pd.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-pd.c)
- Purpose & integration: Resource view for protection domains (`resource show pd`).
- Key symbols/config: `res_pd_line`, prints `pdn`, `users`, `local_dma_lkey`, `unsafe_global_rkey`, `ctxn`, owner pid/comm.
- Dependencies: `res.h`, shared filtering and driver-detail printing.
- Risks & study notes: `RES_USECNT` required; sensitive fields like unsafe global rkey are exposed, so output consumers should treat as diagnostic data.

## [sources/base-system/iproute2/rdma/res-qp.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-qp.c)
- Purpose & integration: Resource view for QPs (`resource show qp`) including state, type/subtype, PSNs, migration state.
- Key symbols/config: `qp_states_to_str`, `path_mig_to_str`, `res_qp_line`/`raw`, optional subtype for driver QPs (`type == 0xFF`).
- Dependencies: `res.h`, link-level execution and filtering, task-name lookup.
- Risks & study notes: Port matching is strict (`port != rd->port_idx` skip); behavior depends heavily on `rd_exec_link` port selection semantics.

## [sources/base-system/iproute2/rdma/res-srq.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res-srq.c)
- Purpose & integration: Resource view for SRQs (`resource show srq`), including attached QPs/ranges.
- Key symbols/config: `srq_types_to_str`, `get_srq_qps`, `filter_srq_range_qps`, `print_qps`, raw/decoded line handlers.
- Dependencies: `res.h`, filter list support, nested QP table parsing.
- Risks & study notes: QP aggregation uses fixed-size buffer (`MAX_QP_STR_LEN`), so large associations may truncate display; parsing logic is non-trivial and merits focused tests.

## [sources/base-system/iproute2/rdma/res.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res.c)
- Purpose & integration: Core `resource` command router and shared resource send/print helpers.
- Key symbols/config: `cmd_res`, `res_show`, `res_set`, `_res_send_msg`, `_res_send_idx_msg`, summary printer `res_print_summary`, utility printers (`print_dev`, `print_link`, `print_key`).
- Dependencies: `res.h` macro-generated per-resource handlers; RDMA netlink command IDs; JSON/text print infrastructure.
- Risks & study notes: Shared send helpers include command-specific conditionals (e.g., `STAT_GET` forcing MR resource), which increases coupling and can surprise future extensions.

## [sources/base-system/iproute2/rdma/res.h](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/res.h)
- Purpose & integration: Resource-layer interface and macro framework for generating per-resource command handlers.
- Key symbols/config: `RES_FUNC` macro, `res_get_command` raw-command switching, valid-filter tables for each resource type, parse callback declarations.
- Dependencies: `rdma.h` command/filter primitives; kernel netlink command constants.
- Risks & study notes: `RES_FUNC` packs parsing, filter build, `.doit` fallback, and dispatch in one macro, making debugging harder; filter table maintenance is error-prone (e.g., duplicated `ctxn` key in `pd_valid_filters`).

## [sources/base-system/iproute2/rdma/stat-mr.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/stat-mr.c)
- Purpose & integration: Implements MR-specific statistics display (`statistic mr ...`) by printing MR ID plus HW counters.
- Key symbols/config: `stat_mr_line`, `stat_mr_parse_cb`, `stat_mr_idx_parse_cb`.
- Dependencies: `res.h`/`stat.h`, shared counter extraction `res_get_hwcounters`.
- Risks & study notes: Assumes kernel provides expected MR table layout; filter coverage is narrow (`mrn` only via `stat.h`).

## [sources/base-system/iproute2/rdma/stat.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/stat.c)
- Purpose & integration: Full `statistic` command implementation (show/mode/set/unset + qp bind/unbind + optional counters).
- Key symbols/config: `cmd_stat`, `stat_qp_*` family, auto-mode mask handling (`auto_params`, `prepare_auto_mode_str`), counter parsing (`res_counter_line`), mode/status parsing, optional-counter set/unset flows.
- Dependencies: `rdma.h`, `res.h`, `stat.h`, libmnl nested parsing, common filter/parser helpers.
- Risks & study notes: Argument parsing mutates input strings via `strtok(_r)`; some helpers (`stat_get_arg`) do weak validation; unbind path uses manual recv/close workaround, so this area is fragile and worth regression testing.

## [sources/base-system/iproute2/rdma/stat.h](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/stat.h)
- Purpose & integration: Statistics header exposing shared APIs and declaring MR-stat command via `RES_FUNC`.
- Key symbols/config: `res_get_hwcounters`, parse callback declarations, `stat_mr_valid_filters`, inline `stat_mr` wrapper generation.
- Dependencies: `rdma.h` and `RES_FUNC` from `res.h`.
- Risks & study notes: Header-level command generation means include ordering matters; changes to macro behavior ripple into stats paths.

## [sources/base-system/iproute2/rdma/sys.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/sys.c)
- Purpose & integration: Implements `rdma system show/set` for global RDMA settings (netns mode, privileged qkey, monitor, copy-on-fork).
- Key symbols/config: `cmd_sys`, `sys_show_parse_cb`, `sys_set_netns_args`, `sys_set_privileged_qkey_args`, `netns_modes_str`.
- Dependencies: `rdma.h`, shared command dispatch and on/off parser.
- Risks & study notes: Netns mode mapping is encoded by string-array order and boolean conversion; compatibility depends on kernel enum stability.

## [sources/base-system/iproute2/rdma/utils.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/rdma/utils.c)
- Purpose & integration: Core utility layer for argument traversal, device/link resolution, filter parsing/matching, netlink send/recv, attr policy validation, and driver/raw output formatting.
- Key symbols/config: command helpers (`rd_arg*`, `rd_exec_*`, `rd_exec_cmd`), filter engine (`rd_build_filter`, `rd_is_filtered_attr`, `rd_is_string_filtered_attr`), netlink pipeline (`rd_prepare_msg`, `rd_send_msg`, `rd_recv_msg`), attr policy table `nldev_policy`.
- Dependencies: libmnl, RDMA netlink constants, iproute2 JSON/print helpers, list utilities.
- Risks & study notes: Prefix matching (`strcmpx`) allows abbreviated commands/filters but can create ambiguity; `rd_is_string_filtered_attr` path when `attr == NULL` does not early-return key existence, so missing-string-attr filtering deserves careful audit; this file is the highest leverage point for behavior changes across all subcommands.

