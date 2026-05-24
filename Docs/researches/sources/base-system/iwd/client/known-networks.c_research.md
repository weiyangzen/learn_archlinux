# Research: sources/base-system/iwd/client/known-networks.c

Source group: `group-003453-48900ef0c6dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/client/ad-hoc.c`
- **Purpose:** Implements `iwctl ad-hoc` command family and proxy type for `net.connman.iwd.AdHoc`.
- **Key symbols/config:** `struct ad_hoc { bool started; }`, `ad_hoc_properties` (`Started`), commands `list/start/start_open/stop`, `IWD_AD_HOC_INTERFACE`.
- **Dependencies:** `command`, `dbus-proxy`, `device`, `display`; uses `device_proxy_find()` and `proxy_interface_method_call()`.
- **Integration/risk notes:** Device-scoped operations are mapped by object path; input checks only enforce SSID max 32 and passphrase min 8. Typo in user text (“shorted”) and no richer validation/error mapping beyond DBus error print.

### `sources/base-system/iwd/client/adapter.c`
- **Purpose:** Manages adapter objects and `iwctl adapter` commands (`list/show/set-property`).
- **Key symbols/config:** `struct adapter` fields (`powered/name/vendor/model/supported_modes_str`), read-write `Powered` property with on/off builder.
- **Dependencies:** `dbus-proxy`, `properties`, `display`, `command`.
- **Integration/risk notes:** Completion mixes command names and adapter-name completion; property setting is generic through proxy layer. `match_by_name`/`match_by_partial_name` call `strcmp/strncmp` on `adapter->name` without null guards.

### `sources/base-system/iwd/client/agent-manager.c`
- **Purpose:** Registers/unregisters local credential agent with `net.connman.iwd.AgentManager`.
- **Key symbols/config:** fixed manager path `/net/connman/iwd`; dynamic agent path `/agent/<pid>`; `command_needs_no_agent()` short-circuit.
- **Dependencies:** `agent.c`, `dbus-proxy`, `command`.
- **Integration/risk notes:** Created as interface-type lifecycle hook; agent registration is best-effort (errors only surfaced via DBus callback printing).

### `sources/base-system/iwd/client/agent-manager.h`
- **Purpose:** Minimal external API for agent unregistration.
- **Key symbols/config:** `bool agent_manager_unregister_agent(void);`
- **Integration/risk notes:** Keeps manager internals private; shutdown path relies on this from `dbus_proxy_exit()`.

### `sources/base-system/iwd/client/agent.c`
- **Purpose:** Implements local DBus `net.connman.iwd.Agent` object and interactive/non-interactive credential flow.
- **Key symbols/config:** `pending_message`, `pending_op` state machine (`PASSPHRASE`, `PASSWORD`, `UNAME_PASSWORD`); methods `RequestPassphrase`, `RequestUserPassword`, `RequestUserNameAndPassword`, `Cancel`, `Release`.
- **Dependencies:** `command` options (`--username/--password/--passphrase/--dont-ask`), `display` prompt masking, `dbus-proxy` for network identity lookups.
- **Integration/risk notes:** Single global pending request means no concurrent prompt handling; cancellation paths are explicit. In non-interactive mode, missing creds can force process failure/quit.

### `sources/base-system/iwd/client/agent.h`
- **Purpose:** Public API for prompt handling and agent object lifecycle.
- **Key symbols/config:** `agent_prompt`, `agent_init`, `agent_exit`.
- **Integration/risk notes:** `display.c` uses `agent_prompt()` to intercept readline input before command parsing.

### `sources/base-system/iwd/client/ap.c`
- **Purpose:** Implements AP mode commands (`list/start/start-profile/stop/show/scan/get-networks`) and AP proxy properties.
- **Key symbols/config:** `struct ap`, properties (`Started`, `Name`, `Scanning`, `Frequency`, `PairwiseCiphers`, `GroupCipher`), diagnostic interface `IWD_AP_DIAGNOSTIC_INTERFACE`.
- **Dependencies:** `device`, `dbus-proxy`, `display`, `diagnostic`.
- **Integration/risk notes:** Combines property display and async diagnostics callback. Notable mismatch: `PairwiseCiphers` property declared type `"s"` but parser expects array `"as"`. `get_freq_tostr()` uses `char str[5]`, which is too small for some frequencies.

### `sources/base-system/iwd/client/bss.c`
- **Purpose:** Registers lightweight proxy type for BSS objects (`net.connman.iwd.BasicServiceSet`).
- **Key symbols/config:** only `Address` property in `struct bss`.
- **Dependencies:** `dbus-proxy`, `display`.
- **Integration/risk notes:** Used by station/network flows (not command family itself); minimal state footprint.

### `sources/base-system/iwd/client/command.c`
- **Purpose:** Core command framework: option parsing, command-family dispatch, readline completion, interactive vs one-shot behavior.
- **Key symbols/config:** `command_families`, `command_options`, `command_noninteractive`, statuses (`CMD_STATUS_*`), built-in misc commands (`version/quit/help`).
- **Dependencies:** `display`, readline, `ell` queues/arg parsing; families auto-registered via linker section descriptors.
- **Integration/risk notes:** Controls process exit semantics for non-interactive mode and refresh triggering. `command_needs_no_agent()` enables no-agent path when only `--dont-ask` is present.

### `sources/base-system/iwd/client/command.h`
- **Purpose:** Shared command model and registration macros.
- **Key symbols/config:** option-name macros; `struct command`, `struct command_family`; `COMMAND_FAMILY(...)` linker-section macro.
- **Integration/risk notes:** Central contract for all command modules; compile/link section behavior is critical to auto-discovery.

### `sources/base-system/iwd/client/daemon.c`
- **Purpose:** Tracks daemon-level info (`GetInfo`) and exposes `daemon_netconfig_enabled()`.
- **Key symbols/config:** daemon path `/net/connman/iwd`, static `netconfig_enabled`, interface `IWD_DAEMON_INTERFACE`.
- **Dependencies:** `dbus-proxy`, `display`, `command`.
- **Integration/risk notes:** State is asynchronously populated on interface create; consumers may see `-ENOENT` before proxy exists.

### `sources/base-system/iwd/client/daemon.h`
- **Purpose:** Exposes daemon netconfig state accessor.
- **Key symbols/config:** `int daemon_netconfig_enabled(void);`
- **Integration/risk notes:** Used by station display logic for DHCP hinting.

### `sources/base-system/iwd/client/dbus-proxy.c`
- **Purpose:** Central DBus object/proxy layer for iwctl: object-manager sync, property tracking, interface type registry, method/property helpers.
- **Key symbols/config:** service `net.connman.iwd`, root `/`, queues `proxy_interfaces`/`proxy_interface_types`, section-driven `INTERFACE_TYPE` init/exit.
- **Dependencies:** `ell` DBus/object-manager, `command`, `display`, `properties`, `agent-manager`.
- **Integration/risk notes:** Foundation for every module. Non-interactive behavior quits on most method replies (except daemon/agent-manager). In `proxy_interface_display_list`, encountering one matching proxy without display callback causes `break` (can prematurely stop listing). `proxy_property_str_completion` uses static iteration state (fine single-threaded, not re-entrant).

### `sources/base-system/iwd/client/dbus-proxy.h`
- **Purpose:** Public API/constants for proxy layer and interface/property descriptors.
- **Key symbols/config:** all `IWD_*_INTERFACE` strings, `proxy_interface_property`, `proxy_interface_type_ops`, `INTERFACE_TYPE(...)`.
- **Integration/risk notes:** Shared across all client modules; contains typo-like macro name `IWD_KNOWN_NETWORK_INTREFACE` that is consistently used.

### `sources/base-system/iwd/client/device.c`
- **Purpose:** Represents `net.connman.iwd.Device` objects and `iwctl device` commands (`list/show/set-property`).
- **Key symbols/config:** properties `Name/Mode/Powered/Adapter/Address`; `Mode` read-write with options `ad-hoc|ap|station`; helper lookup APIs `device_proxy_find_by_name`, `device_proxy_find`.
- **Dependencies:** `dbus-proxy`, `properties`, `display`, `network`, `command`.
- **Integration/risk notes:** Core bridge for mode-specific command families via shared path mapping. `display_device_inline` prints `device->mode` directly (potential NULL formatting risk depending on formatter behavior).

### `sources/base-system/iwd/client/device.h`
- **Purpose:** Declares device lookup/completion helpers for other modules.
- **Key symbols/config:** `device_arg_completion`, `device_proxy_find_by_name`, `device_proxy_find`, `device_get_default`.
- **Integration/risk notes:** Header declares `device_get_default()` but this file set does not show its implementation.

### `sources/base-system/iwd/client/diagnostic.c`
- **Purpose:** Generic formatter for diagnostic `a{sv}` dictionaries (station/AP diagnostic output).
- **Key symbols/config:** `diagnostic_dict_mapping` table, typed extraction (`s/u/q/n/y`), custom bitrate formatter (`rate * 100` Kbit/s).
- **Dependencies:** `display`, `ell` DBus iterators.
- **Integration/risk notes:** Unknown keys are ignored; parse errors report once. Extensible mapping table is the customization point.

### `sources/base-system/iwd/client/diagnostic.h`
- **Purpose:** Public declaration for diagnostic rendering utility.
- **Key symbols/config:** `diagnostic_display(...)`.
- **Integration/risk notes:** Keeps diagnostic formatting reusable across station/AP modules.

### `sources/base-system/iwd/client/display.c`
- **Purpose:** Terminal UI layer: prompt/readline wiring, table rendering, colorized output, refresh engine, masked credential entry, history.
- **Key symbols/config:** prompt `[iwd]#`, `display_refresh` state machine, `display_table_*`, masked input buffer (`MAX_PASSPHRASE_LEN=63`), SIGWINCH handling.
- **Dependencies:** readline/history, `command`, `agent`, `ell` I/O/timeouts/signals.
- **Integration/risk notes:** Critical interaction hub for interactive mode; agent prompts temporarily replace normal prompt and restore prior input. Table row wrapping handles UTF-8 and ANSI color escapes.

### `sources/base-system/iwd/client/display.h`
- **Purpose:** Display API and color macros shared across client modules.
- **Key symbols/config:** color constants, `MARGIN`, table/refresh/prompt lifecycle function declarations.
- **Integration/risk notes:** Tight coupling with command execution semantics (refresh hooks).

### `sources/base-system/iwd/client/dpp-pkex.c`
- **Purpose:** Implements PKEX shared-code provisioning command family (`pkex`).
- **Key symbols/config:** properties `Started`/`Role`; commands `list/show/enroll/configure/stop`; methods `StartEnrollee`/`ConfigureEnrollee` with `a{sv}` args (`Code`, optional `Identifier`).
- **Dependencies:** `device`, `dbus-proxy`, `display`, `command`.
- **Integration/risk notes:** Device-mode gated via `device_proxy_find(..., IWD_DPP_PKEX_INTERFACE)`. Error text has duplicated wording (`"No pkex pkex..."`).

### `sources/base-system/iwd/client/dpp.c`
- **Purpose:** Implements DPP command family (`dpp`) for enrollee/configurator flow and status display.
- **Key symbols/config:** properties `Started`/`Role`/`URI`; commands `start-enrollee/start-configurator/stop/show/list`; URI callback optionally pipes to `qrencode`.
- **Dependencies:** `device`, `dbus-proxy`, `display`, `command`, shell `system/popen`.
- **Integration/risk notes:** External command usage (`which qrencode`, `popen`) introduces environment dependency and shell-invocation surface (URI is DBus-returned but still shell-quoted).

### `sources/base-system/iwd/client/iwctl.rst`
- **Purpose:** User manual for iwctl CLI usage.
- **Key symbols/config:** interactive/non-interactive examples; options list.
- **Dependencies:** Documentation for command subsystem.
- **Integration/risk notes:** Option short flag for `--dont-ask` is documented as `-v`, but implementation uses `-d` (`getopt_long` in `command.c`), indicating doc drift.

### `sources/base-system/iwd/client/known-networks.c`
- **Purpose:** Handles persisted known-network objects and `known-networks` commands (`list/show/forget/set-property`).
- **Key symbols/config:** properties `Name/Type/LastConnectedTime/Hidden/AutoConnect`; suffix-based disambiguation (`.psk`, `.8021x`, `.open`).
- **Dependencies:** `dbus-proxy`, `display`, `properties`, `network` types.
- **Integration/risk notes:** Ambiguity handling is explicit and user-facing. `format_iso8601` uses `mktime/localtime` on parsed UTC-style input (`%FT%TZ`), so timezone conversion semantics are implicit and may surprise.

### `sources/base-system/iwd/client/main.c`
- **Purpose:** Process entrypoint and lifecycle orchestration.
- **Key symbols/config:** init order (`l_main_init` → `command_init` → `display_init` (interactive) → `dbus_proxy_init`); signal handler for `SIGINT/SIGTERM`.
- **Dependencies:** `command`, `display`, `dbus-proxy`, ELL main loop.
- **Integration/risk notes:** Exit status resolved from local signal-set value first, then command status.

### `sources/base-system/iwd/client/network.c`
- **Purpose:** Maintains `net.connman.iwd.Network` proxy state and helpers (lookup, connect, completion, matching).
- **Key symbols/config:** `struct network` (`connected/name/type/device/bss_list`), property `ExtendedServiceSet` parsed as `ao`.
- **Dependencies:** `dbus-proxy`, `display`.
- **Integration/risk notes:** `update_ess` appends/removes paths but does not clear stale paths absent from incremental updates unless explicitly removed by later entries; behavior depends on DBus property change semantics.

### `sources/base-system/iwd/client/network.h`
- **Purpose:** Public interface for network object utilities.
- **Key symbols/config:** `struct network_args`, connect/query APIs, completion and matching helpers, `network_get_bss_list`.
- **Integration/risk notes:** Used heavily by station/debug/known-networks flows for consistent name/type matching.

### `sources/base-system/iwd/client/properties.c`
- **Purpose:** Shared builders/options for boolean property setting.
- **Key symbols/config:** `properties_on_off_opts`, `properties_yes_no_opts`, appenders for DBus boolean variant encoding.
- **Dependencies:** ELL DBus message builder.
- **Integration/risk notes:** Centralizes string-to-bool parsing so command modules stay declarative.

### `sources/base-system/iwd/client/properties.h`
- **Purpose:** Exposes common property option arrays and builder helpers.
- **Key symbols/config:** extern arrays and function declarations.
- **Integration/risk notes:** Consumed by any module defining read-write boolean DBus properties.

### `sources/base-system/iwd/client/station-debug.c`
- **Purpose:** Developer/debug command family (`debug`) for station internals (`connect/roam/get-networks/autoconnect`).
- **Key symbols/config:** parses nested `GetNetworks` payload `a{oaa{sv}}`; stores network→BSS debug cache for completion; methods `ConnectBssid`, `Roam`.
- **Dependencies:** `device`, `dbus-proxy`, `network`, `display`, `properties`, `src/util.h` MAC helpers.
- **Integration/risk notes:** Assumes developer-mode interface exists; otherwise errors out. `network_free` destroys BSS queue with `l_free`, but BSS entries are heap structs (leaks nested allocations risk if structure grows). Type helper names/messages have small inconsistencies (`get_u16` returns `uint32_t`, error strings all “Frequency”).

### `sources/base-system/iwd/client/station.c`
- **Purpose:** Main station workflow (`station` commands) for scanning, network listing, connect/disconnect, diagnostics, hidden APs, BSS display.
- **Key symbols/config:** station properties `Scanning/State/ConnectedNetwork`; commands include `get-networks [rssi-dbms/rssi-bars]`, `get-hidden-access-points`, `get-bsses`.
- **Dependencies:** `device`, `network`, `dbus-proxy`, `display`, `diagnostic`, `daemon`, libc net APIs (`getifaddrs`, `inet_ntop`).
- **Integration/risk notes:** Combines DBus state with host interface IP introspection for richer `show`. In hidden AP callback, DBus tuple parsed into `uint16_t strength` then stored as signed-ish signal; potential sign/scale mismatch if daemon returns negative RSSI via DBus `n`.

### `sources/base-system/iwd/client/wsc.c`
- **Purpose:** Implements Wi-Fi Simple Configuration (`wsc`) commands.
- **Key symbols/config:** commands `list/push-button/start-user-pin/start-pin/cancel`; `GeneratePin` callback immediately calls `StartPin`.
- **Dependencies:** `device`, `dbus-proxy`, `display`, `command`.
- **Integration/risk notes:** Straight-through async DBus method wrapper; no local PIN format validation for `start-user-pin` beyond argument count.

