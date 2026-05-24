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
