# Research: sources/base-system/iwd/test/list-known-networks

Source group: `group-003469-0d7b5ca33088`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/test/connect-network`
- Purpose: Minimal CLI helper to connect to a specific iwd network object path.
- Important symbols/configuration: Expects exactly one arg (`<network>` DBus object path); calls `net.connman.iwd.Network.Connect()`.
- Dependencies: `python3`, `dbus-python`, system bus, running `iwd` service (`net.connman.iwd`).
- Integration role: One-shot manual/integration test utility for network association flow.
- Risks and study notes: No object/interface validation or exception handling; failures surface as raw DBus exceptions.

### `sources/base-system/iwd/test/connect-p2p`
- Purpose: Discover P2P peers and initiate WSC push-button connection, optionally filtered by name glob.
- Important symbols/configuration: `DEVICE_IF`, `PEER_IF`, `WSC_IF`; `name_mask`; GLib main loop signal handlers (`PropertiesChanged`, `InterfacesAdded/Removed`); 120s WSC timeout.
- Dependencies: `dbus-python`, `dbus.mainloop.glib`, `gi.repository.GLib`, `fnmatch`, `iwd` P2P interfaces.
- Integration role: Stateful P2P test harness covering enablement, disconnect cleanup, discovery, and connect attempt.
- Risks and study notes: Heavy global mutable state; race windows around peer add/remove and connect flag; broad exception catches hide root causes; useful reference for iwd ObjectManager-driven reactive patterns.

### `sources/base-system/iwd/test/disconnect-network`
- Purpose: Disconnect a station device from current network.
- Important symbols/configuration: Takes `<device>` path; calls `net.connman.iwd.Station.Disconnect()`.
- Dependencies: `dbus-python`, iwd system bus APIs.
- Integration role: Complements connect/scan scripts for basic connection lifecycle testing.
- Risks and study notes: Usage string says `<device>` (correct) but script name implies network; no error handling.

### `sources/base-system/iwd/test/force-roam`
- Purpose: Force roaming to a target BSSID via `StationDebug`.
- Important symbols/configuration: Args are `[device] <mac>`; auto-discovers first `net.connman.iwd.StationDebug` if device omitted; strips `:` and sends `dbus.ByteArray.fromhex(mac)` to `Roam()`.
- Dependencies: `dbus-python`, iwd debug interface availability.
- Integration role: Debug/validation tool for roaming behavior and BSSID steering.
- Risks and study notes: Assumes MAC hex validity and correct length; depends on debug interface exposure (often build/runtime gated).

### `sources/base-system/iwd/test/get-diagnostics`
- Purpose: Print selected station diagnostic metrics with unit normalization.
- Important symbols/configuration: `unit_map` converts raw keys (`RxBitrate`, `TxBitrate`, etc.) into display strings; calls `StationDiagnostic.GetDiagnostics()`.
- Dependencies: `dbus-python`, `net.connman.iwd.StationDiagnostic`.
- Integration role: Read-only observability helper for link quality/perf debugging.
- Risks and study notes: Only prints keys listed in `unit_map`; other diagnostics are silently ignored.

### `sources/base-system/iwd/test/get-powered`
- Purpose: Read and print `Powered` property for a device.
- Important symbols/configuration: Uses `org.freedesktop.DBus.Properties.Get("net.connman.iwd.Device", "Powered")`.
- Dependencies: `dbus-python`, iwd DBus properties interface.
- Integration role: Power-state probe for test scripts and manual checks.
- Risks and study notes: Prints `%d` for boolean (0/1), which is functional but less explicit than True/False.

### `sources/base-system/iwd/test/list-devices`
- Purpose: Enumerate adapters/devices and station-ordered networks from iwd ObjectManager graph.
- Important symbols/configuration: Builds path tree with `namedtuple('Obj', ['interfaces', 'children'])`; inspects `Adapter`, `Device`, `Station`, `Network`; calls `Station.GetOrderedNetworks()`.
- Dependencies: `dbus-python`, `collections`, iwd ObjectManager.
- Integration role: Broad topology/introspection utility for adapter and network state auditing.
- Risks and study notes: Assumes `/net/connman/iwd` tree exists; large outputs can be noisy; no exception handling around dynamic object churn.

### `sources/base-system/iwd/test/list-known-networks`
- Purpose: List saved known networks and optionally forget one by `(Name, Type)`.
- Important symbols/configuration: Optional command form `forget <name> <type>`; uses `KnownNetwork.Forget()`.
- Dependencies: `dbus-python`, iwd `KnownNetwork`.
- Integration role: Credential/profile management test helper.
- Risks and study notes: Matching by `(Name, Type)` may affect multiple similarly named entries depending on backend semantics.

### `sources/base-system/iwd/test/monitor-ead`
- Purpose: Live monitor for `net.connman.ead` DBus object/property events.
- Important symbols/configuration: Type conversion helpers (`dbus2py`, `pretty`); `relevant_ifaces = ["net.connman.ead.Adapter"]`; listens to `PropertiesChanged` and ObjectManager add/remove.
- Dependencies: `dbus-python`, `dbus.mainloop.glib`, `GLib`, running `ead` service.
- Integration role: Generic event tap for EAD runtime behavior.
- Risks and study notes: No initial snapshot fetch, so output is event-driven only; byte array handling converts arrays-of-byte to string by char join.

### `sources/base-system/iwd/test/monitor-iwd`
- Purpose: Live monitor for selected iwd interfaces and property changes.
- Important symbols/configuration: Same conversion/pretty helpers as `monitor-ead`; curated `relevant_ifaces` list (Device/Adapter/Station/Network/etc.).
- Dependencies: `dbus-python`, GLib main loop, iwd service.
- Integration role: Core debugging stream for object lifecycle and state transitions across iwd modules.
- Risks and study notes: Like `monitor-ead`, no initial state dump; only future events are shown.

### `sources/base-system/iwd/test/scan-for-networks`
- Purpose: Trigger station scan.
- Important symbols/configuration: Takes `<device>` and calls `net.connman.iwd.Station.Scan()`.
- Dependencies: `dbus-python`, iwd Station interface.
- Integration role: Small primitive used with listing/monitoring scripts.
- Risks and study notes: Fire-and-forget with no completion feedback.

### `sources/base-system/iwd/test/set-mode`
- Purpose: Set device mode to `station`, `ap`, or `ad-hoc`.
- Important symbols/configuration: Validates mode against fixed list; uses `Properties.Set('net.connman.iwd.Device', 'Mode', mode)`.
- Dependencies: `dbus-python`, iwd properties interface.
- Integration role: Mode-switch helper for feature testing (AP/ad-hoc scenarios).
- Risks and study notes: No capability check before set (device may reject unsupported modes).

### `sources/base-system/iwd/test/set-powered`
- Purpose: Toggle device power state (`up`/`down`).
- Important symbols/configuration: Maps CLI token to `dbus.Boolean(1|0)` via `Properties.Set(..., "Powered", ...)`.
- Dependencies: `dbus-python`, iwd properties interface.
- Integration role: Operational control primitive for setup/teardown in manual tests.
- Risks and study notes: Minimal input validation; style inconsistencies (tabs, trailing semicolon) indicate utility-grade script quality.

### `sources/base-system/iwd/test/signal-agent`
- Purpose: Register a `SignalLevelAgent` and print signal level threshold callbacks.
- Important symbols/configuration: DBus service object path under `/test/agent/<ms-timestamp>`; methods `Release` and `Changed(path, level)`; default threshold range `[-60,-67,-75]`; `Station.RegisterSignalLevelAgent(...)`.
- Dependencies: `dbus-python`, `dbus.service`, GLib main loop, signal handling.
- Integration role: Agent-side test for iwd signal level notification mechanism.
- Risks and study notes: SIGINT exits without explicit unregister; relies on daemon cleanup semantics.

### `sources/base-system/iwd/test/simple-agent`
- Purpose: Interactive implementation of `net.connman.iwd.Agent` for credential prompts.
- Important symbols/configuration: Implements `RequestPassphrase`, `RequestPrivateKeyPassphrase`, `RequestUserNameAndPassword`, `Cancel`, `Release`; raises `net.connman.iwd.Error.Canceled`.
- Dependencies: `dbus-python`, `dbus.service`, GLib main loop, stdin interaction.
- Integration role: Manual auth agent for WPA/EAP flows and agent registration tests via `AgentManager.RegisterAgent`.
- Risks and study notes: `passphrase` field parsed from CLI but not actually used to auto-answer; broad `except` on registration hides failure reason.

### `sources/base-system/iwd/test/start-adhoc`
- Purpose: Start ad-hoc network (open or passphrase-protected).
- Important symbols/configuration: Sets device `Mode='ad-hoc'`; calls `AdHoc.StartOpen(ssid)` or `AdHoc.Start(ssid, passphrase)` based on arg count.
- Dependencies: `dbus-python`, iwd `AdHoc` and properties interfaces.
- Integration role: Quick-start utility for ad-hoc mode testing.
- Risks and study notes: No validation of SSID/passphrase constraints; mode switch and start are not transactionally guarded.

### `sources/base-system/iwd/test/wfd-source`
- Purpose: Full Wi-Fi Display source demo: GUI for P2P sink discovery/control + RTSP state machine + GStreamer screen streaming.
- Important symbols/configuration: 
  - `WFDRTSPServer` implements simplified WFD M1–M8/M16 negotiation, transport parsing, keepalive, stream control.
  - `WFDSource` GTK app tracks P2P devices/peers, selection, connect/disconnect, discovery, and runtime property panes.
  - Key DBus interfaces: `net.connman.iwd.p2p.Device/Peer/Display`, `SimpleConfiguration`, `ServiceManager`.
  - GStreamer pipeline built around `ximagesrc -> x264enc -> mpegtsmux -> rtpmp2tpay -> udpsink`.
- Dependencies: `dbus-python`, `gi` (`GLib`, `Gtk`, `Gdk`, `Pango`, `Gst`, `GObject`), sockets, optional `netifaces`, iwd P2P/WFD support, X11 and GStreamer plugins.
- Integration role: End-to-end integration testbed combining iwd signaling with media transport and tunable runtime controls.
- Risks and study notes:
  - Complex stateful code with many async paths (DBus + socket + GLib + Gst) is race-prone.
  - Contains likely defects/rough edges (e.g., undefined `basic_parmas` typo in EDID parser, malformed `Transport` `client_port` formatting, placeholder `parse_video_formats`, broad exception swallowing).
  - Good high-value file for protocol/state-machine study and bug-hunting.

### `sources/base-system/iwd/test/wps-cancel`
- Purpose: Cancel ongoing WPS session.
- Important symbols/configuration: Calls `net.connman.iwd.SimpleConfiguration.Cancel()` on `<device>`.
- Dependencies: `dbus-python`, iwd WSC interface.
- Integration role: Abort control for WPS workflows initiated by related scripts.
- Risks and study notes: No context checks (fails if no active WPS operation).

### `sources/base-system/iwd/test/wps-pin`
- Purpose: Start WPS PIN flow with provided PIN or generated one.
- Important symbols/configuration: Uses `SimpleConfiguration.GeneratePin()` when PIN omitted; starts with `StartPin(pin, timeout=125)`.
- Dependencies: `dbus-python`, iwd WSC interface.
- Integration role: Manual WPS enrollment test path.
- Risks and study notes: No PIN format validation client-side; timeout is hardcoded.

### `sources/base-system/iwd/test/wps-push-button`
- Purpose: Start WPS push-button configuration.
- Important symbols/configuration: Calls `SimpleConfiguration.PushButton()`.
- Dependencies: `dbus-python`, iwd WSC interface.
- Integration role: Simplest WPS initiation utility, often paired with `wps-cancel`.
- Risks and study notes: One-shot call without progress/status tracking.

