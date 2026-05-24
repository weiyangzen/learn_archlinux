# Research: sources/base-system/iproute2/devlink/devlink.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/iproute2/devlink/devlink.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/iproute2/devlink/devlink.c/chunk-e90f748aebe3-00001-of-00002_research.md` |
| 2 | 262144-287814 | `Docs/researches/chunks/sources/base-system/iproute2/devlink/devlink.c/chunk-e90f748aebe3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e90f748aebe3-00001-of-00002`

## `sources/base-system/iproute2/devlink/devlink.c` (chunk `00001/00002`)

### Purpose
This chunk contains most of the `devlink` userspace CLI engine in iproute2: argument parsing, netlink message construction, response decoding, and text/JSON output for many subcommands (`dev`, `port`, `sb`, `resource`, `region`, `dpipe`, `linecard`, `monitor`, partial `health`/fmsg path).

### Important symbols and configuration
- **Output/state globals**
  - `g_new_line_count`, `g_indent_level`, `g_indent_newline`, `g_err_suspended`, `g_indent_str`
  - Drive pretty text output and suppressible error printing (`pr_err`, `pr_out`, JSON-aware wrappers).
- **Option bitmask model**
  - `DL_OPT_*` flags + `struct dl_opts` are the central command-argument contract.
  - `dl_args_required[]` maps required flags to user-facing missing-argument errors.
- **Main runtime context**
  - `struct dl`: netlink socket, argv cursor, mapping cache, output mode flags (`json_output`, `pretty_output`, `stats`, `hex`, `use_iec`), and parsed opts.
- **Netlink attribute validation**
  - `devlink_policy[]`, `devlink_stats_policy[]`, `devlink_function_policy[]`, plus callbacks (`attr_cb`, etc.) enforce expected attr types.
- **Handle parsing**
  - Supports `bus/dev`, `bus/dev/port`, and netdev ifname indirection via ifname map (`ifname_map_*`).
- **Command dispatch**
  - Large family of `cmd_*` handlers: parse opts (`dl_argv_parse*`), fill attrs (`dl_opts_put`), issue generic-netlink commands, print replies.
- **Protocol/domain-specific helpers**
  - Enum/string converters for eswitch, trap action, reload, port flavour/function state, linecard state, tc-bw parsing, parameter value conversion table (`param_val_conv[]`).

### Dependencies
- **Kernel UAPI**: `linux/devlink.h`, `linux/genetlink.h`, netlink headers.
- **libmnl / mnlg wrappers**: send/recv, multicast group subscription, nested attr parsing.
- **iproute2 internals**: `json_print.h`, `utils.h`, `libnetlink.h`, `namespace.h`, `rt_names.h`, `ip_common.h`, `list.h`.
- **rtnetlink path**: used for ifname↔devlink-port map bootstrap/fallback.

### Integration role
- This is the core adapter between human CLI syntax and kernel `DEVLINK_CMD_*` operations.
- It normalizes kernel replies into stable human/JSON output and provides backward-compat behavior (e.g., legacy `encap`/`enable|disable` parsing).
- It also supports long-running/event workflows: monitor multicast stream and flash update progress UI.

### Risks / notable technical debt
- **Monolithic design**: one very large file mixing parsing, transport, and formatting increases change risk.
- **Error-path inconsistencies** visible in this chunk:
  - `cmd_port_fn_rate_show()` stores parse error but does not check it before building/sending request.
  - `cmd_sb_port_pool_show()` always returns `0` after send/recv path, ignoring `err`.
- **Global mutable output state** can be fragile across nested printers and mixed JSON/plain flows.
- **Parser duplication**: dev param/port param set logic is very similar, likely divergence risk.
- **Partial-view caution**: chunk ends mid-`cmd_fmsg_nest`; health/fmsg behavior is incomplete in this view.

### Study notes
- To understand behavior quickly, follow this path:
  1. `dl_argv_parse*` and `DL_OPT_*` definitions.
  2. `dl_opts_put()` for request encoding.
  3. `cmd_*_cb` printers for reply decoding.
- High-value review targets: shared parsing helpers, duplicated param-set code paths, and return-value handling in command functions.
- When auditing regressions, compare command help strings with accepted tokens in `dl_argv_parse()` branches (there are compatibility aliases and subtle selector logic).

### Chunk 2: `chunk-e90f748aebe3-00002-of-00002`

## `sources/base-system/iproute2/devlink/devlink.c` (chunk `e90f748aebe3-00002-of-00002`)

### Purpose
This chunk covers the tail of `devlink` CLI logic:  
- FMSG object parsing/printing for health reporter dump/diagnose/test outputs.  
- `health` command family dispatch and rendering.  
- `trap`, `trap group`, and `trap policer` show/set flows.  
- Top-level object dispatch (`dl_cmd`), process init/fini, batch mode, and `main()` option parsing.

### Important symbols and configuration
- FMSG parsing:
  - `cmd_fmsg_object_cb`, `cmd_fmsg_nest`, `cmd_fmsg_init`, `fmsg_cb_data`.
  - Handles nested object/pair/array markers and value typing (`DEVLINK_ATTR_FMSG_*`).
  - Uses global `g_new_line_count` to control first-line formatting in plain text.
- Health operations:
  - `cmd_health_object_common` shared request path for `diagnose`, `test`, `dump show`.
  - `cmd_health_recover`, `__cmd_health_show`, `cmd_health`, `cmd_health_dump`.
  - Output helpers: `pr_out_health`, `health_state_name`, timestamp formatters.
- Trap operations:
  - Show/set for trap/trap-group/trap-policer via `cmd_trap_*`.
  - Name mappers: `trap_type_name`, `trap_action_name`, `trap_metadata_name`.
- CLI/runtime options in `main()`:
  - `-j/-p` JSON+pretty, `-v` verbose, `-s` stats, `-n` no-nice-names, `-i` IEC, `-x` hex, `-N` netns, `-b/-f` batch+force, `-V` version.

### Dependencies
- Netlink/genetlink plumbing via `libmnl` + local wrappers:
  - `mnlu_gen_socket_open/close/cmd_prepare/sndrcv`
  - `mnl_attr_parse`, `mnl_attr_parse_nested`, `mnl_attr_for_each_nested`, `mnl_attr_get_*`
- Shared devlink utility framework functions from other file regions:
  - Arg parsing (`dl_argv_parse*`, `dl_opts_put`)
  - Output (`pr_out_*`, `print_*`, JSON object lifecycle)
  - Batch and namespace helpers (`do_batch`, `netns_switch`, `ifname_map_*`).

### Integration role
- This is the command/control tail of the binary:
  - Converts CLI tokens into devlink generic-netlink commands.
  - Validates required attributes in callbacks before rendering.
  - Normalizes output across plain/JSON and object/array contexts.
  - Provides object router for all major subcommands (`dev`, `port`, `sb`, `health`, `trap`, `lc`, etc.).

### Risks and edge cases
- `cmd_health_recover()` calls `dl_opts_put(nlh, dl);` twice, which looks unintended and may duplicate attributes.
- Strict callback validation (`if !required_attr -> MNL_CB_ERROR`) can reject partial/newer kernel payload variants.
- `localtime()` usage is non-reentrant (fine in this single-thread CLI, but still a shared-state API).
- `cmd_fmsg_object_cb` frees/replaces `name` repeatedly; memory handling is careful but tightly coupled to attribute order.
- `cmd_fmsg_init` mutates global formatting state (`g_new_line_count`), so output behavior is stateful across code paths.

### Study notes
- Track request lifecycle pattern: `dl_argv_parse*` -> `cmd_prepare` -> `dl_opts_put` -> `sndrcv(callback)`.
- Compare health timestamp handling:
  - `*_DUMP_TS_NS` uses nanoseconds since epoch.
  - Legacy `*_DUMP_TS` reconstructs from system uptime and milliseconds offset.
- For maintenance, audit all `*_show_cb` required-attribute checks against current kernel ABI to avoid over-strict failures.
- Verify whether duplicated `dl_opts_put` in recover path is present upstream or a local divergence.
