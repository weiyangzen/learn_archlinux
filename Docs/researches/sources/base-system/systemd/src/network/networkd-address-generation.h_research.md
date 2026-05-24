# Research: sources/base-system/systemd/src/network/networkd-address-generation.h

Source group: `group-008736-527503cde8be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/network/fuzz-netdev-parser.c`
- **Purpose:** libFuzzer entrypoint for parsing a single `.netdev`-style config file through networkd codepaths.
- **Key symbols/config:** `LLVMFuzzerTestOneInput`, `outside_size_range(0..65536)`, temp file via `fmkostemp_safe`, `manager_new(test_mode=true)`, `netdev_load_one(...)`.
- **Dependencies:** `fuzz.h`, `networkd-manager.h`, temp/unlink helpers, stdio.
- **Integration role:** Exercises parser robustness without bringing up full daemon runtime.
- **Risks:** Uses `assert_se`; malformed platform state can abort fuzzer process instead of graceful return.
- **Study notes:** Mirrors real parser entrypoint, so crashes here likely map to production parser defects.

## `sources/base-system/systemd/src/network/fuzz-netdev-parser.options`
- **Purpose:** Fuzzer runtime tuning.
- **Key config:** `[libfuzzer] max_len = 65536`.
- **Integration role:** Matches size guard in C harness; keeps corpus/input bounded.
- **Risks:** Large enough to hit heavy parser paths; can increase fuzz cycle cost.

## `sources/base-system/systemd/src/network/fuzz-network-parser.c`
- **Purpose:** libFuzzer entrypoint for `.network` parser path.
- **Key symbols/config:** same harness pattern as netdev fuzzer; calls `network_load_one(manager, &manager->networks, path)`.
- **Dependencies:** same core fuzz/networkd manager stack.
- **Integration role:** Complements netdev fuzzer by targeting network section parser/state builder.
- **Risks:** Assertions on file create/write can hard-fail if environment is broken.
- **Study notes:** Useful pair with netdev fuzzer for config-surface coverage.

## `sources/base-system/systemd/src/network/fuzz-network-parser.options`
- **Purpose:** fuzzer option file for network parser target.
- **Key config:** `max_len = 65536`.
- **Integration role:** Input-size parity with harness checks.

## `sources/base-system/systemd/src/network/meson.build`
- **Purpose:** Build graph for `systemd-networkd`, `networkctl`, wait-online, generator, tests, fuzzers.
- **Key symbols/config:** `systemd_networkd_extract_sources`, generated gperf targets (`networkd-gperf.c`, `networkd-network-gperf.c`, `netdev-gperf.c`), `network_test_template`, `network_fuzz_template`, `link-networkd-shared` option.
- **Dependencies:** Meson templates (`libexec_template`, `test_template`, `fuzz_template`), `libsystemd_network`, shared/static libs.
- **Integration role:** Central module composition and install-time policy/data file wiring.
- **Risks:** Large source lists are drift-prone; missing updates here can silently drop code from build/tests/fuzzing.
- **Study notes:** This file is the authoritative map of network subcomponent boundaries.

## `sources/base-system/systemd/src/network/networkctl-address-label.c`
- **Purpose:** Implements `networkctl label` output for kernel IPv6 address labels.
- **Key symbols/config:** `dump_address_labels()`, RTM_GETADDRLABEL dump request, table formatting/sorting, `verb_list_address_labels`.
- **Dependencies:** `sd-netlink`, Linux `if_addrlabel`, table/log utilities.
- **Integration role:** Read-only diagnostic command pulling current kernel addrlabel DB.
- **Risks:** Partial-message tolerance may hide malformed kernel replies (continues on many per-entry errors).

## `sources/base-system/systemd/src/network/networkctl-address-label.h`
- **Purpose:** Declares `verb_list_address_labels`.
- **Integration role:** Hook point for verb registration in `networkctl.c`.

## `sources/base-system/systemd/src/network/networkctl-config-file.c`
- **Purpose:** Implements `networkctl edit/cat/mask/unmask` for `.network/.netdev/.link`, including `@ifname[:type]` resolution.
- **Key symbols/config:** `ReloadFlags`, `LinkConfigType`, `parse_link_config`, `get_config_files_by_*`, `add_config_to_edit`, `reload_daemons`, verbs `verb_edit/verb_cat/verb_mask/verb_unmask`.
- **Dependencies:** `sd-network`, `sd-device`, `sd-netlink`, conf-file/drop-in helpers, selinux/edit helpers, varlink reload helpers.
- **Integration role:** High-impact operator UX for config lifecycle and runtime reload orchestration.
- **Risks:** Complex precedence/runtime-scope logic (`/usr` vs `/run` vs `/etc`) is error-prone; misuse may create override surprises or reload wrong daemon.
- **Study notes:** Important file for understanding systemd network config layering semantics.

## `sources/base-system/systemd/src/network/networkctl-config-file.h`
- **Purpose:** Declares config-file related verbs.
- **Integration role:** Public interface for command dispatcher.

## `sources/base-system/systemd/src/network/networkctl-description.c`
- **Purpose:** JSON description dump path (`networkctl --json`) using networkd varlink `Describe`.
- **Key symbols/config:** `dump_manager_description`, `dump_link_description`, pattern matching by name/index/altnames, `dump_description`.
- **Dependencies:** `sd-varlink`, `sd-json`, glob/strv utilities.
- **Integration role:** Early fast-path in commands that can satisfy output directly from varlink JSON.
- **Risks:** Non-glob unmatched names are hard errors; behavior differs intentionally from glob patterns.

## `sources/base-system/systemd/src/network/networkctl-description.h`
- **Purpose:** Declares `dump_description`.
- **Integration role:** Shared pre-check for list/status commands.

## `sources/base-system/systemd/src/network/networkctl-dhcp-lease.c`
- **Purpose:** Implements `networkctl dhcp-lease`.
- **Key symbols/config:** `verb_dhcp_lease`, `acquire_link_info`, JSON path via `dhcp_message_build_json`, text path via `dump_dhcp_message`.
- **Dependencies:** netlink + varlink + DHCP parsing/dump helpers.
- **Integration role:** User-facing per-interface DHCPv4 lease introspection.
- **Risks:** Requires unique interface match; ambiguous names fail hard.

## `sources/base-system/systemd/src/network/networkctl-dhcp-lease.h`
- **Purpose:** Declares `verb_dhcp_lease`.

## `sources/base-system/systemd/src/network/networkctl-dump-util.c`
- **Purpose:** Shared display helpers for lists, addresses, gateways, and MAC vendor lookup.
- **Key symbols/config:** `dump_list`, `ieee_oui`, `dump_gateways`, `dump_addresses`, neighbor walk via RTM_GETNEIGH.
- **Dependencies:** `sd-netlink`, `sd-hwdb`, local address helpers, table utilities.
- **Integration role:** Core formatting substrate reused by status/system/LLDP paths.
- **Risks:** Netlink neighbor parsing is permissive; logs and skips malformed entries.

## `sources/base-system/systemd/src/network/networkctl-dump-util.h`
- **Purpose:** Exports shared dump helpers to multiple `networkctl-*` modules.

## `sources/base-system/systemd/src/network/networkctl-journal.c`
- **Purpose:** Shows relevant journal entries for networkd or specific link.
- **Key symbols/config:** `show_logs`, match construction (`_KERNEL_DEVICE`, `INTERFACE`, `DEVICE`), `arg_lines`, output flags.
- **Dependencies:** `sd-journal`, logs-show utilities, terminal color/pager context.
- **Integration role:** Appended context in status outputs.
- **Risks:** Match logic spans kernel/networkd/udevd keys; missing key conventions could omit events.

## `sources/base-system/systemd/src/network/networkctl-journal.h`
- **Purpose:** Declares `show_logs`.

## `sources/base-system/systemd/src/network/networkctl-link-info-json.c`
- **Purpose:** Enriches `LinkInfo` from networkd varlink JSON description.
- **Key symbols/config:** `acquire_link_bitrates`, `acquire_link_dhcp_client`, `acquire_link_dhcp_message`, `link_info_parse_description`.
- **Dependencies:** JSON dispatch, DHCP client-id/message parsers.
- **Integration role:** Optional augmentation layered atop netlink-derived `LinkInfo`.
- **Risks:** Optional fields are best-effort; silent partial population is expected.

## `sources/base-system/systemd/src/network/networkctl-link-info-json.h`
- **Purpose:** Declares JSON augmentation entrypoint for `LinkInfo`.

## `sources/base-system/systemd/src/network/networkctl-link-info.c`
- **Purpose:** Builds normalized `LinkInfo[]` by enumerating RTM_GETLINK and augmenting with ethtool/wifi/varlink data.
- **Key symbols/config:** `decode_link`, `decode_netdev`, `acquire_link_info`, `link_info_array_free`, pattern matching semantics.
- **Dependencies:** `sd-netlink`, device utilities, ethtool, wifi generic netlink, varlink JSON parser.
- **Integration role:** Foundational data acquisition layer for `list`, `status`, DHCP lease lookup.
- **Risks:** Large per-kind decode matrix can drift with kernel attrs; unsupported/unknown attrs are ignored.
- **Study notes:** Primary place to trace how low-level link attributes map into CLI-visible fields.

## `sources/base-system/systemd/src/network/networkctl-link-info.h`
- **Purpose:** Defines `LinkInfo`/`VxLanInfo` structures and acquisition API.
- **Key symbols:** extensive state bits + union stats + tunnel/bond/vlan/wlan/dhcp fields.
- **Integration role:** Shared schema across status/list/lease modules.
- **Risks:** Struct growth affects ABI expectations inside tree; bitfields require careful initialization.

## `sources/base-system/systemd/src/network/networkctl-list.c`
- **Purpose:** Implements `networkctl list`.
- **Key symbols/config:** `verb_list_links`, optional JSON shortcut via `dump_description`, table columns (`idx/link/type/operational/setup`).
- **Dependencies:** netlink + `acquire_link_info`, `sd_network_link_get_*_state`.
- **Integration role:** Compact inventory view of links and state.
- **Risks:** Depends on both kernel and networkd state APIs; mixed availability can produce partial strings.

## `sources/base-system/systemd/src/network/networkctl-list.h`
- **Purpose:** Declares `verb_list_links`.

## `sources/base-system/systemd/src/network/networkctl-lldp.c`
- **Purpose:** Implements LLDP neighbor reporting (`networkctl lldp`) in table/JSON and per-link helper.
- **Key symbols/config:** `dump_lldp_neighbors`, dispatch tables for interface/neighbor JSON, capabilities encoding and legend.
- **Dependencies:** varlink method `io.systemd.Network.GetLLDPNeighbors`, JSON dispatch, table formatting.
- **Integration role:** Pulls topology context from networkd into status and dedicated command.
- **Risks:** Relies on varlink schema keys; schema evolution needs matching dispatch updates.

## `sources/base-system/systemd/src/network/networkctl-lldp.h`
- **Purpose:** Declares LLDP dump/status APIs.

## `sources/base-system/systemd/src/network/networkctl-misc.c`
- **Purpose:** Implements operational verbs: `delete`, `up/down/renew/forcerenew/reconfigure`, `reload`, `persistent-storage`.
- **Key symbols/config:** `parse_interfaces` (resolves ifname->ifindex set), `verb_link_delete` (RTM_DELLINK), varlink method mapping table, `verb_persistent_storage`.
- **Dependencies:** netlink, varlink, polkit agent, parse helpers.
- **Integration role:** Control-plane actions beyond read-only status.
- **Risks:** Destructive action (`delete`) is immediate; no dry-run or confirmation at this layer.

## `sources/base-system/systemd/src/network/networkctl-misc.h`
- **Purpose:** Declares misc action verbs.

## `sources/base-system/systemd/src/network/networkctl-status-link.c`
- **Purpose:** Implements detailed per-link `networkctl status` rendering.
- **Key symbols/config:** `link_status_one`, large per-netdev-kind dump branches, DHCP/LLDP/statistics/journal integration, `verb_link_status`.
- **Dependencies:** `LinkInfo`, `sd-network`, netlink/hwdb/varlink, many utility formatters.
- **Integration role:** Main diagnostic surface for interface troubleshooting.
- **Risks:** Very broad conditional formatting logic; high regression risk when adding netdev kinds/fields.
- **Study notes:** Best entrypoint to understand user-visible semantics of most collected link metadata.

## `sources/base-system/systemd/src/network/networkctl-status-link.h`
- **Purpose:** Declares `verb_link_status`.

## `sources/base-system/systemd/src/network/networkctl-status-system.c`
- **Purpose:** Implements system-wide status (no interface arg).
- **Key symbols/config:** `system_status`, `get_netifs` from `/run/systemd/netif/links`, global state + addresses/gateways/DNS/NTP + logs.
- **Dependencies:** `sd-network`, filesystem helpers, shared dump/journal utilities.
- **Integration role:** Summary dashboard fallback when `networkctl status` has no target.
- **Risks:** Depends on runtime state dir presence and formatting assumptions of interface index filenames.

## `sources/base-system/systemd/src/network/networkctl-status-system.h`
- **Purpose:** Declares `system_status`.

## `sources/base-system/systemd/src/network/networkctl-util.c`
- **Purpose:** Shared runtime plumbing: connect/reload varlink services, networkd liveness checks, color mapping, JSON traversal helpers.
- **Key symbols/config:** `varlink_connect_networkd` with namespace-id check, `reload_networkd`, `reload_udevd`, `networkd_is_running` cache, `*_state_to_color`, `acquire_link_description`.
- **Dependencies:** varlink/json, stat/access, polkit helper.
- **Integration role:** Cross-cutting utility layer used by many verbs.
- **Risks:** `networkd_is_running` uses cached state file existence; can become stale within long process lifetime.

## `sources/base-system/systemd/src/network/networkctl-util.h`
- **Purpose:** Declares shared `networkctl` helper APIs and color/state helpers.

## `sources/base-system/systemd/src/network/networkctl.c`
- **Purpose:** `networkctl` CLI entrypoint: global args, verb registry, help, arg parsing, dispatch.
- **Key symbols/config:** global `arg_*` flags, `VERB_SCOPE(...)` registrations, `parse_argv`, `run`, `DEFINE_MAIN_FUNCTION`.
- **Dependencies:** options/verbs framework, json parser, help/table infra, per-verb headers.
- **Integration role:** Command surface contract and lifecycle root.
- **Risks:** Global mutable flags couple behavior across modules; parse changes can have broad side effects.

## `sources/base-system/systemd/src/network/networkctl.h`
- **Purpose:** Exposes `networkctl` global argument variables to module files.
- **Integration role:** Shared runtime option state carrier.
- **Risks:** Global state encourages implicit dependencies.

## `sources/base-system/systemd/src/network/networkd-address-generation.c`
- **Purpose:** IPv6 interface token/address generation for DHCP-PD, NDISC, RADV, including RFC7217 stable-private mode.
- **Key symbols/config:** `IPv6Token`, token hash ops, `generate_eui64_address`, `generate_stable_private_address*`, `generate_addresses`, parser `config_parse_address_generation_type`, app IDs (`DHCP_PD_APP_ID`, etc.).
- **Dependencies:** link/network/address models, `sd-id128`, siphash, in6 addr utilities, config parsing.
- **Integration role:** Core algorithmic piece deciding generated IPv6 interface IDs/prefix behavior.
- **Risks:** Address generation subtleties (reserved ranges, retries, previous-address regeneration) can affect connectivity/privacy if wrong.
- **Study notes:** Comment explicitly notes retry loop is not real DAD; important when debugging collisions.

## `sources/base-system/systemd/src/network/networkd-address-generation.h`
- **Purpose:** Declares token ref/unref and address generation/parser entrypoints.
- **Integration role:** Public interface for networkd address-generation subsystem.

## `sources/base-system/systemd/src/network/networkd-address-label.c`
- **Purpose:** Parses, validates, stores, and applies static IPv6 address labels at manager/link scope via netlink requests.
- **Key symbols/config:** `AddressLabel`, section-indexed hashmaps, request handlers (`link_*`, `manager_*`), `config_parse_ipv6_address_label_section`, validation (`prefix_set`, `label != UINT32_MAX`).
- **Dependencies:** netlink, config parser/section infra, manager/link request queue.
- **Integration role:** Bridges config `[IPv6AddressLabel]` sections to kernel RTM_NEWADDRLABEL operations.
- **Risks:** Async request bookkeeping (`*_messages`) gates readiness; miscounts can stall readiness transitions.

## `sources/base-system/systemd/src/network/networkd-address-label.h`
- **Purpose:** Defines `AddressLabel` model, parser enum flags, and request/cleanup APIs.
- **Integration role:** Contract between parser, manager, and link configuration paths.

## `sources/base-system/systemd/src/network/networkd-address-pool.c`
- **Purpose:** Manages default private address pools and random prefix acquisition avoiding collisions.
- **Key symbols/config:** default pools (`fd00::/8`, `192.168/16`, `172.16/12`, `10/8`), `RANDOM_PREFIX_TRIAL_MAX`, collision checks across assigned/configured/queued addresses.
- **Dependencies:** manager/link/network/address/request collections, in-addr utilities.
- **Integration role:** Automatic subnet allocator used when dynamic private prefixes are needed.
- **Risks:** Random trial bound (1024) can fail in dense allocations; no deterministic fallback shown here.

## `sources/base-system/systemd/src/network/networkd-address-pool.h`
- **Purpose:** Defines `AddressPool` and declares setup/acquire APIs.
- **Integration role:** Thin public header for address pool subsystem.

