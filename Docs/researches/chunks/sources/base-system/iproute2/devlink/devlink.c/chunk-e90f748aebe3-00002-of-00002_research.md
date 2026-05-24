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
