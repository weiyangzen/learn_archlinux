# Research: sources/base-system/systemd/src/network/generator/test-network-generator.c

Source group: `group-008746-dde6fc82f81b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/network/generator/network-generator-main.c`

- **Purpose**: Entry point for the network generator binary. It parses kernel cmdline (or explicit `-- key=value` args), builds an in-memory `Context`, writes generated `.network/.netdev/.link` files, and imports credential-provided drop-ins.
- **Important symbols/config**:
  - `NETWORK_UNIT_DIRECTORY` = `/run/systemd/network/` output target (under optional `--root`).
  - `run()` orchestration: `parse_argv()` -> `parse_cmdline_item()` loop -> `context_finalize_bootif()` -> `context_merge_networks()` -> `context_save()` -> `pick_up_credentials(...)`.
  - Save helpers: `network_save`, `netdev_save`, `link_save` use temp files + `conservative_rename()` for atomic-ish writes.
  - Filename priority encoding:
    - `.network`: `70-<ifname>.network`, default catch-all as `71-default.network`.
    - `.netdev`: `70-<ifname>.netdev`.
    - `.link`: `70-<ifname>.link`, MAC-based `71-*`, fallback `72-default`.
- **Dependencies**:
  - Generator/file helpers (`generator_open_unit_file_full`, `conservative_rename`, `mkdir_p`).
  - Parser/model layer from `network-generator.c` via `parse_cmdline_item`, `context_*`, and `*_dump`.
  - Credentials system via `pick_up_credentials`.
- **Integration role**: Bridges boot-time inputs to concrete networkd config files under `/run/systemd/network`, consumed by `systemd-networkd`.
- **Risks**:
  - Hashmap iteration order is not deterministic; file creation order may vary.
  - Parse failures are logged as warnings and can terminate early for specific malformed args.
  - `--root` changes write location; misconfiguration can silently write into alternate root.
- **Study notes**:
  - Credential prefixes (`network.conf.`, `network.link.`, `network.netdev.`, `network.network.`) are a second config injection path after cmdline parsing.
  - `RET_GATHER` means partial failures are accumulated, not immediate abort for every item.

## `sources/base-system/systemd/src/network/generator/network-generator.c`

- **Purpose**: Core parser and model logic converting dracut-style kernel cmdline network parameters into `Network`, `NetDev`, and `Link` objects, plus serializers to networkd unit syntax.
- **Important symbols/config**:
  - `DHCPType` mapping tables:
    - dracut tokens (`dhcp`, `auto6`, `link-local`, etc.) -> enum.
    - enum -> networkd keys (`DHCP=`, `LinkLocalAddressing=`, `IPv6AcceptRA=`).
  - Data builders: `network_acquire`, `netdev_acquire`, `link_new`, `address_new`, `route_new`.
  - Main dispatch: `parse_cmdline_item()` handles keys `ip`, `rd.route`, `nameserver`, `rd.peerdns`, `vlan`, `bridge`, `bond`, `ifname`, `net.ifname_policy`, `rd.bootif`, `BOOTIF`.
  - BOOTIF handling:
    - `network_set_bootif_mac_address()` accepts PXE `01-` prefix variants.
    - `context_finalize_bootif()` drops BOOTIF network if disabled (`rd.bootif=0`) or unresolved.
  - Merge behavior:
    - `context_merge_networks()` propagates global `""` network settings (`nameserver`, `rd.route`, `rd.peerdns`) into interface-specific networks.
  - Dump/format functions produce INI sections `[Match]`, `[Link]`, `[Network]`, `[DHCP]`, `[Address]`, `[Route]`, `[NetDev]`, `[VLAN]`.
- **Dependencies**:
  - Address/hostname parsers (`in_addr_*`, `parse_hw_addr`, `parse_mtu`, `hostname_is_valid`).
  - Cmdline tokenization helpers (`extract_first_word`, `proc_cmdline_*`).
  - Naming policy conversion (`name_policy_from_string`, `alternative_names_policy_from_string`).
- **Integration role**: Implements generator business rules and serialization contract consumed by `network-generator-main.c`.
- **Risks**:
  - Ambiguous `ip=` tail parsing (`mtu/mac` vs `dns/ntp`) depends on parse success order.
  - Some dracut semantics are intentionally partial (`team` unsupported, bond options TODO).
  - VLAN ID parsing may interpret leading-zero IDs as octal (`0013` -> `11`), which can surprise users.
  - Conflicting netdev kind reuse on same name returns `-EEXIST`.
- **Study notes**:
  - Empty `ifname` (`""`) is special global scope, later merged then removed.
  - BOOTIF is represented as pseudo-interface `"BOOTIF"` until finalized.
  - Serializer logic shows exact emitted networkd keys; use this as canonical output behavior.

## `sources/base-system/systemd/src/network/generator/network-generator.h`

- **Purpose**: Public internal interface for the generator module, defining core types and exported functions used by main binary and tests.
- **Important symbols/config**:
  - `DHCPType` enum includes dracut modes and invalid sentinel (`_DHCP_TYPE_INVALID = -EINVAL`).
  - Model structs:
    - `Network` holds match/link/network/dhcp settings + address/route linked lists.
    - `NetDev` holds kind/name/mtu/vlan-id.
    - `Link` holds filename, MAC matcher, rename policies.
    - `Context` owns hashmaps and `skip_bootif`.
  - API surface: `parse_cmdline_item`, `context_merge_networks`, `context_finalize_bootif`, `context_clear`, getters, dump/format functions.
- **Dependencies**:
  - systemd utility types (`hashmap`, `list`, `in_addr_union`, `ether_addr`, `hw_addr_data`).
- **Integration role**: Contract between parser/serializer implementation (`network-generator.c`), runtime entrypoint (`network-generator-main.c`), and tests.
- **Risks**:
  - Memory ownership is manual; correct `context_clear` use is required to avoid leaks.
  - Struct fields directly expose mutable state; callers must respect initialization assumptions.
- **Study notes**:
  - Comments in struct fields map directly to output INI sections, useful for tracing parser->output flow.

## `sources/base-system/systemd/src/network/generator/test-network-generator.c`

- **Purpose**: Regression tests validating parsing and rendering behavior for `Network`, `NetDev`, and `Link` outputs.
- **Important symbols/config**:
  - Helpers `test_network_one/two/three`, `test_netdev_one`, `test_link_one` standardize parse->format->string-compare assertions.
  - Uses exact expected serialized text, making formatting and section order part of API behavior.
  - Explicitly exercises:
    - Multiple `ip=` forms (simple DHCP, full static tuples, IPv6 bracketed syntax, DNS/NTP tails).
    - `rd.route`, `nameserver`, `rd.peerdns` merge behavior.
    - `vlan`, `bridge`, `bond` parsing and netdev creation.
    - `ifname` and `net.ifname-policy` link generation.
    - BOOTIF variants and `rd.bootif=0/1` gate.
- **Dependencies**:
  - `network-generator.h` API and `tests.h` assertion/logging harness.
- **Integration role**: Encodes expected kernel-cmdline-to-networkd translation behavior; primary safety net for parser/serializer changes.
- **Risks**:
  - Heavy string-literal expectations are brittle to intentional formatting changes.
  - Key spelling in tests includes `net.ifname-policy` while parser checks `net.ifname_policy`; this likely relies on key normalization in `proc_cmdline_key_streq` and should be remembered when refactoring.
- **Study notes**:
  - Tests reveal intended precedence/append rules, e.g. per-interface DNS plus global nameserver merge order, and route ordering after merge.

