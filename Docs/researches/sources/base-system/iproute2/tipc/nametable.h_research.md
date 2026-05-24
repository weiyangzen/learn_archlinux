# Research: sources/base-system/iproute2/tipc/nametable.h

Source group: `group-003373-dc24c172fd7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-003373-dc24c172fd7f

### `sources/base-system/iproute2/tipc/.gitignore`
- **Purpose**: Ignores the built `tipc` binary in this subdirectory.
- **Integration role**: Keeps generated artifact out of VCS for this tool’s local build flow.
- **Risk**: If build output name changes, ignore rule can go stale.
- **Study note**: Confirms in-tree build produces executable named exactly `tipc`.

### `sources/base-system/iproute2/tipc/Makefile`
- **Purpose**: Builds and installs the `tipc` CLI from module objects.
- **Important symbols/config**: `TIPCOBJ`, `TARGETS += tipc`, `install` to `$(SBINDIR)`, includes `../config.mk`.
- **Dependencies**: Relies on top-level build vars (`CC`, `LDFLAGS`, `LDLIBS`, `QUIET_LINK`).
- **Integration role**: Aggregates all command modules into one frontend binary.
- **Risk**: Manual object list can drift from source set if new module added but not listed.

### `sources/base-system/iproute2/tipc/README`
- **Purpose**: Documents CLI design principles.
- **Important decisions**:
  - `--help/-h` only; no reserved bare `help`.
  - Key-value options everywhere for extensibility.
  - Prefix abbreviation for commands/options.
  - Prefer stack allocation; avoid deep `exit()`.
- **Integration role**: Explains parser behavior implemented in `cmdl.c`.
- **Risk**: Prefix-matching UX can create ambiguity; requires careful option naming.

### `sources/base-system/iproute2/tipc/bearer.c`
- **Purpose**: Implements `tipc bearer` subcommands (`add/enable/disable/set/get/list`), including UDP-specific handling.
- **Important symbols/config**:
  - UDP helpers: `nl_add_udp_enable_opts`, `udp_bearer_add`, `generate_multicast`.
  - Bearer naming: `cmd_get_unique_bearer_name`, `TIPC_MAX_BEARER_NAME`.
  - Netlink cmds: `TIPC_NL_BEARER_*`, nested attrs under `TIPC_NLA_BEARER`.
- **Dependencies**: `cmdl` parser, `msg_*` netlink wrappers, `mnl_utils`, rtnetlink helpers (`rtnl_*`, `ll_*`), libc DNS (`getaddrinfo`).
- **Integration role**: Core transport/bearer lifecycle interface between CLI grammar and kernel TIPC netlink API.
- **Risks**:
  - Uses global static `ifr` for rtnetlink filters (not thread-safe, acceptable for single-process CLI).
  - Several early returns after `mnl_attr_nest_start` skip nest close (message abandoned on error, but flow is fragile).
  - Address family mismatch/validation complexity around local/remote UDP endpoints.
- **Study notes**: Good example of reusable media-identifier abstraction (`tipc_sup_media`) and mixed generic-netlink + rtnetlink usage.

### `sources/base-system/iproute2/tipc/bearer.h`
- **Purpose**: Public interface for bearer command module.
- **Important symbols/config**: `cmd_bearer`, `cmd_bearer_help`, `print_bearer_media`, `cmd_get_unique_bearer_name`, `extern int help_flag`.
- **Dependencies**: `cmdl.h` types (`cmdl`, `opt`, `tipc_sup_media`).
- **Integration role**: Allows other modules (notably `link.c`) to reuse bearer naming/media helpers.
- **Risk**: Exposes global `help_flag` coupling across modules.

### `sources/base-system/iproute2/tipc/cmdl.c`
- **Purpose**: Command/option parsing framework for hierarchical CLI.
- **Important symbols/config**:
  - Prefix matching: `find_cmd`, `find_opt` using `strstr(... ) == ...`.
  - Option parsing: `parse_opts` supports `OPT_KEY` and `OPT_KEYVAL`.
  - Dispatcher: `run_cmd`.
- **Dependencies**: Shared `help_flag`.
- **Integration role**: Central grammar engine used by all subcommand files.
- **Risks**:
  - Ambiguous prefixes return NULL silently as “invalid”.
  - `parse_opts` doesn’t explicitly guard missing value after `OPT_KEYVAL`; malformed argv can mis-assign.
  - Repeated option keys overwrite prior values without warning.
- **Study notes**: Behavior aligns with README’s abbrev and key-value philosophy.

### `sources/base-system/iproute2/tipc/cmdl.h`
- **Purpose**: Parser framework types/APIs.
- **Important symbols/config**: `struct cmdl`, `struct cmd`, `struct opt`, `struct tipc_sup_media`, `OPT_KEY/OPT_KEYVAL`.
- **Dependencies**: `libmnl` for `nlmsghdr`; boolean type assumed from wider build includes.
- **Integration role**: Common contract for all command modules.
- **Risk**: Many modules depend on implicit global state (`help_flag`) alongside explicit `cmdl`.

### `sources/base-system/iproute2/tipc/link.c`
- **Purpose**: Implements `tipc link` commands: list/get/set/statistics/monitor.
- **Important symbols/config**:
  - Property strings: `priority/tolerance/window/broadcast`.
  - Broadcast pseudo-link: `tipc_bclink_name = "broadcast-link"`.
  - Monitor paths: `TIPC_NL_MON_*`, peer dump via separate generic netlink socket.
- **Dependencies**: `msg`, `cmdl`, `utils` print/json helpers, `bearer` helper for media+identifier composition.
- **Integration role**: Exposes link tuning, telemetry, and monitor topology from kernel to CLI/JSON.
- **Risks**:
  - `perc()` can divide by zero if profile total is 0.
  - `map_get` uses `(1 << i)` against `uint64_t` map; shifts beyond int width are unsafe (should be `1ULL`).
  - Large function with many print branches increases maintenance risk.
- **Study notes**: Contains richest output formatting logic and combined human+JSON rendering patterns.

### `sources/base-system/iproute2/tipc/link.h`
- **Purpose**: Public interface for link command module.
- **Important symbols/config**: `cmd_link`, `cmd_link_help`, `extern help_flag`.
- **Integration role**: Registered by top-level dispatcher in `tipc.c`.
- **Risk**: Minimal; primarily declaration surface.

### `sources/base-system/iproute2/tipc/media.c`
- **Purpose**: Implements `tipc media` list/get/set for media-level defaults.
- **Important symbols/config**:
  - Property mapping to `TIPC_NLA_PROP_*`.
  - Restricts `mtu` operations to `udp` media.
  - Netlink commands: `TIPC_NL_MEDIA_GET/SET`.
- **Dependencies**: `cmdl`, `msg`, `parse_attrs`.
- **Integration role**: Configures global media templates, complementing per-bearer/per-link config.
- **Risks**:
  - Similar parsing fragility as other modules (atoi, missing range checks).
  - Error handling returns generic `-EINVAL` frequently, limited diagnostics.
- **Study notes**: Good baseline module: straightforward pattern for other command handlers.

### `sources/base-system/iproute2/tipc/media.h`
- **Purpose**: Public media module declarations.
- **Important symbols/config**: `cmd_media`, `cmd_media_help`, `help_flag`.
- **Integration role**: Hooked by root command table.
- **Risk**: None beyond shared-global coupling.

### `sources/base-system/iproute2/tipc/misc.c`
- **Purpose**: Utility conversions for TIPC addresses, node IDs, and keys.
- **Important symbols/config**:
  - `str2addr` parses `Z.C.N`.
  - `str2nodeid` accepts name-like or hex node IDs.
  - `str2key` parses ASCII or `0x` hex AEAD key material.
  - `hash2nodestr` resolves node hash via `SIOCGETNODEID`.
- **Dependencies**: Kernel TIPC macros/types, sockets/ioctl.
- **Integration role**: Shared validation/encoding helpers for `node`, `peer`, `nametable`.
- **Risks**:
  - `str2nodeid` mutates input (`str[len] = '0'`), which is surprising API behavior.
  - Validation/range checks are basic; callers rely on silent conversions (`atoi` paths elsewhere).
- **Study notes**: Critical for identity/key UX; verify edge cases around odd-length hex and name-vs-hex ambiguity.

### `sources/base-system/iproute2/tipc/misc.h`
- **Purpose**: Declares misc conversion helpers.
- **Important symbols/config**: `str2addr`, `str2nodeid`, `nodeid2str`, `hash2nodestr`, `str2key`.
- **Integration role**: Common include for modules handling addresses/identity/security.
- **Risk**: Header references `struct tipc_aead_key` without including defining header; relies on transitive includes.

### `sources/base-system/iproute2/tipc/msg.c`
- **Purpose**: Thin wrappers around generic netlink send/receive and message init.
- **Important symbols/config**:
  - `parse_attrs` callback stores attrs by type index.
  - `msg_doit` sets `NLM_F_REQUEST|NLM_F_ACK`.
  - `msg_dumpit` sets `NLM_F_REQUEST|NLM_F_DUMP`.
  - `msg_init` uses global `tipc_nlg`.
- **Dependencies**: `libmnl`, `mnl_utils`, global `tipc_nlg` from `tipc.c`.
- **Integration role**: Shared netlink transport abstraction used everywhere.
- **Risks**:
  - `parse_attrs` does no explicit bounds check on type index (depends on caller table sizing and kernel correctness).
  - Global socket state can hinder reuse in multi-context setups.
- **Study notes**: Central choke point for adding tracing/instrumentation.

### `sources/base-system/iproute2/tipc/msg.h`
- **Purpose**: Exposes netlink helper API.
- **Important symbols/config**: `msg_init`, `msg_doit`, `msg_dumpit`, `parse_attrs`.
- **Integration role**: Shared internal transport header.
- **Risk**: Implicit dependency on mnl types via include order in consumers.

### `sources/base-system/iproute2/tipc/nametable.c`
- **Purpose**: Implements `tipc nametable show`.
- **Important symbols/config**:
  - Uses `TIPC_NL_NAME_TABLE_GET`.
  - Parses publication attrs (`TIPC_NLA_PUBL_*`) and scope mapping.
  - Resolves node hash to node-id string via `hash2nodestr`.
- **Dependencies**: `msg`, `misc`, `utils` JSON/output helpers.
- **Integration role**: Read-only visibility into TIPC service publications.
- **Risks**:
  - Assumes scope index valid for static array `scope[]`.
  - `PORTID_STR_LEN` defined but unused (cleanup candidate).
- **Study notes**: Clear example of structured tabular + JSON dual output.

### `sources/base-system/iproute2/tipc/nametable.h`
- **Purpose**: Nametable module interface.
- **Important symbols/config**: `cmd_nametable`, `cmd_nametable_help`, `help_flag`.
- **Integration role**: Root command registration.
- **Risk**: Minimal.

### `sources/base-system/iproute2/tipc/node.c`
- **Purpose**: Implements `tipc node` operations: list/get/set/flush, including key management.
- **Important symbols/config**:
  - Address/netid ops via `TIPC_NL_NET_GET/SET`.
  - Identity ops use split nodeid attrs (`TIPC_NLA_NET_NODEID`, `_W1`).
  - Key ops via `TIPC_NL_KEY_SET/FLUSH`, options `algname/nodeid/master/rekeying`.
- **Dependencies**: `misc` conversion helpers, sockets for local address query, `msg` transport.
- **Integration role**: Main local-node control plane entry (identity, cluster id, symmetric key policy).
- **Risks**:
  - Heavy use of `atoi` without range validation.
  - `nodeid_get_cb` checks `TIPC_NLA_NET_ID` presence before reading node-id attrs; likely brittle/possibly wrong guard.
  - Complex key parsing/packing; security-sensitive path warrants extra tests.
- **Study notes**: Most security-relevant file in group; prioritize tests for key format handling and option combinations.

### `sources/base-system/iproute2/tipc/node.h`
- **Purpose**: Node module declarations.
- **Important symbols/config**: `cmd_node`, `cmd_node_help`, `help_flag`.
- **Integration role**: Hook for top-level dispatcher.
- **Risk**: None significant.

### `sources/base-system/iproute2/tipc/peer.c`
- **Purpose**: Implements `tipc peer remove` by address or node identity.
- **Important symbols/config**:
  - Netlink command `TIPC_NL_PEER_REMOVE`.
  - Accepts legacy `Z.C.N` then integer address fallback.
- **Dependencies**: `misc` for parsing, `msg` for transport, `cmdl`.
- **Integration role**: Administrative cleanup of offline peer records.
- **Risks**:
  - `atoi` fallback can silently accept malformed numeric strings.
  - No explicit confirmation/safety guard for destructive peer removal.
- **Study notes**: Small, focused module; low complexity.

### `sources/base-system/iproute2/tipc/peer.h`
- **Purpose**: Peer module interface.
- **Important symbols/config**: `cmd_peer`, `cmd_peer_help`, `help_flag`.
- **Integration role**: Root command hook.
- **Risk**: Minimal.

### `sources/base-system/iproute2/tipc/socket.c`
- **Purpose**: Implements `tipc socket list`, including connections and publications.
- **Important symbols/config**:
  - Socket dump via `TIPC_NL_SOCK_GET`.
  - Publication sub-dump via separate socket and `TIPC_NL_PUBL_GET`.
  - Parses connection attrs `TIPC_NLA_CON_*`.
- **Dependencies**: `msg` and direct `mnlu_gen_socket_*` usage.
- **Integration role**: Operational introspection of active TIPC ports/sockets.
- **Risks**:
  - Nested callback/output flow (socket list -> publication list) can interleave output in future parallel contexts.
  - Minimal JSON support here compared to `link`/`nametable`.
- **Study notes**: Demonstrates per-object follow-up queries not covered by one dump response.

### `sources/base-system/iproute2/tipc/socket.h`
- **Purpose**: Socket module declarations.
- **Important symbols/config**: `cmd_socket`, `cmd_socket_help`, `help_flag`.
- **Integration role**: Top-level command registration.
- **Risk**: Minimal.

### `sources/base-system/iproute2/tipc/tipc.c`
- **Purpose**: Main entrypoint and dispatcher for `tipc` CLI.
- **Important symbols/config**:
  - Globals: `help_flag`, `json`, `tipc_nlg`.
  - Options: `-h/--help`, `-j/--json`, `-p/--pretty`.
  - Command table: bearer/link/media/nametable/node/peer/socket.
- **Dependencies**: `getopt_long`, `mnl_utils` socket open/close, all module headers.
- **Integration role**: Initializes generic netlink context and routes command chain through `run_cmd`.
- **Risks**:
  - Global mutable state used by all modules.
  - Returns `-1` on many user errors (coarse exit semantics).
- **Study notes**: Clean orchestration layer; command handling logic intentionally delegated to `cmdl.c` and per-domain modules.

