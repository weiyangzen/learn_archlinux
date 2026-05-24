# Research: sources/base-system/networkmanager/examples/ruby/get-basic-nm-info.rb

Source group: `group-003911-a23c05962c5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/examples/ruby/add-connection.rb`

- **Purpose**: Demonstrates creating a new Ethernet profile in NetworkManager via D-Bus `org.freedesktop.NetworkManager.Settings.AddConnection`.
- **Important symbols/config**:
  - `ip_to_int(ip_addr)`: converts dotted IPv4 to integer for legacy NM `addresses`/`dns` fields.
  - `rand_uuid`: builds a UUID-like string for `connection.uuid`.
  - `s_con`, `s_wired`, `s_ip4`, `s_ip6`: per-setting dictionaries assembled into `con`.
  - Explicit D-Bus signatures in Ruby arrays, e.g. `["ay", [...]]`, `["aau", [...]]`, `["au", [...]]`.
  - Uses legacy IPv4 keys (`addresses`) instead of newer `address-data`.
- **Dependencies**: Ruby `dbus` gem, Ruby `ipaddr` stdlib, running system D-Bus, active NetworkManager service.
- **Integration role**: Example of write-path configuration against NM settings API; useful as reference for typed D-Bus payload construction in Ruby bindings.
- **Risks**:
  - Hardcoded IPs/DNS/MAC and connection name can conflict with real host config.
  - Uses old compatibility schema; may be less maintainable than NM 1.0-style properties.
  - `rand_uuid` is UUID-like but not standards-versioned; potential validation edge cases.
  - `unpack('L')` is native-endian dependent; portability concern for integer encoding assumptions.
- **Study notes**:
  - Key learning is Ruby D-Bus type annotation pattern for nontrivial NM settings.
  - Compare with Python examples mentioned in comments for modern property format migration.

## `sources/base-system/networkmanager/examples/ruby/get-basic-nm-info.rb`

- **Purpose**: Reads and prints top-level NetworkManager daemon properties from `/org/freedesktop/NetworkManager`.
- **Important symbols/config**:
  - Sets `default_iface = "org.freedesktop.NetworkManager"`.
  - Calls `org.freedesktop.DBus.Properties.GetAll("org.freedesktop.NetworkManager")`.
  - Iterates returned hash to print `prop = val`.
- **Dependencies**: Ruby `dbus` gem, system D-Bus, NM service availability.
- **Integration role**: Minimal read-only introspection example; baseline for tooling/scripts that inspect NM daemon state.
- **Risks**:
  - No error handling for missing service, permission issues, or transient bus failures.
  - Raw value printing may be noisy for complex variant types.
- **Study notes**:
  - Shows the canonical object/service/interface triad for NM D-Bus access in Ruby.
  - Good starter pattern before querying device/connection-specific objects.

## `sources/base-system/networkmanager/examples/ruby/list-devices.rb`

- **Purpose**: Enumerates NM-known devices and prints interface, type, driver, and state.
- **Important symbols/config**:
  - `devtypes` and `states` maps decode numeric enums to readable strings.
  - Uses `GetDevices` on `org.freedesktop.NetworkManager`, then per-device `GetAll("org.freedesktop.NetworkManager.Device")`.
  - Fallback to `"Unknown"` when enum values are unmapped.
- **Dependencies**: Ruby `dbus` gem, NM D-Bus API, system D-Bus.
- **Integration role**: Example of traversing from manager object to per-device object paths and reading device properties.
- **Risks**:
  - Enum maps are static and dated; newer NM device/state constants may show as `Unknown`.
  - Repeated service/object lookup per device and no exception handling.
- **Study notes**:
  - Demonstrates common NM workflow: get object paths first, then property-bulk-read each object.
  - Useful template for extending into richer per-device diagnostics (IP config, capabilities, active connection).

