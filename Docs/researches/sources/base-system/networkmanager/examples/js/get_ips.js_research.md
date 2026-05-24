# Research: sources/base-system/networkmanager/examples/js/get_ips.js

Source group: `group-003905-1d264dc0df34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/examples/js/get_ips.js`

### Purpose
CLI example script (GJS + NetworkManager GI bindings) that inspects one network interface and prints runtime IP details for both IPv4 and IPv6: addresses, gateway, routes, and DNS-related fields.

### Important symbols / configuration
- `NM.Client.new(null)`: creates a NetworkManager client using default main context.
- `c.get_device_by_iface(dev_iface)`: resolves device from interface name argument.
- Address-family switch uses:
  - `GLib.SYSDEF_AF_INET` (IPv4)
  - `GLib.SYSDEF_AF_INET6` (IPv6)
- Helper functions:
  - `show_addresses(dev, family)` → `get_ip4_config()/get_ip6_config()`, `get_addresses()`, `get_address()`, `get_prefix()`
  - `show_gateway(dev, family)` → `get_gateway()`
  - `show_routes(dev, family)` → `get_routes()`, `get_dest()`, `get_prefix()`, `get_next_hop()`, `get_metric()`
  - `show_dns(dev, family)` → `get_nameservers()`, `get_domains()`, `get_searches()`, IPv4-only `get_wins_servers()`
- Input contract: exactly one CLI arg (`<interface>`), otherwise exits with usage.

### Dependencies
- Runtime: `gjs` interpreter.
- GI imports:
  - `imports.gi.NM` (NetworkManager introspection API)
  - `imports.gi.GLib` (address family constants)
  - `imports.system` (exit handling)
- Environment assumption: NetworkManager service and introspection typelibs available.

### Integration role
- Example/teaching utility under NetworkManager examples.
- Demonstrates direct read access to `NMDevice` IP config objects (`NMIP4Config`/`NMIP6Config`) and common accessors for operational networking state.

### Risks / caveats
- Output formatting bug in error path: `print ("Device '%s' not found " + dev_iface);` mixes `%s` literal with string concat; message is awkward.
- Minimal error handling: assumes `NM.Client.new` succeeds and ignores permission/policy issues.
- Prints arrays via implicit string conversion (`Nameservers`, `Domains`, `Searches`), which may be less readable depending on GJS formatting.
- No async/reactive behavior; snapshot only (can be stale immediately after print).
- “None” is used for both missing config and empty data, losing distinction.

### Study notes
- Good reference for GI-based family branching and defensive null/empty checks before iterating.
- Useful map of where per-interface runtime fields live in NM:
  - device → ip config → addresses/routes/gateway/dns.
- If extending: centralize IP-config fetch by family to avoid repetition and improve consistency of null handling.

