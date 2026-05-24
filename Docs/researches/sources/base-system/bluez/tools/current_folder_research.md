# Folder Research: sources/base-system/bluez/tools

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 84
- Recursive files: 149
- Direct child folders: 3

## Direct Child Folders

- `sources/base-system/bluez/tools/mesh`
- `sources/base-system/bluez/tools/mesh-gatt`
- `sources/base-system/bluez/tools/parser`

## Direct File Signals

### `sources/base-system/bluez/tools/3dsp.c`

- Status: `OK`
- `3dsp` is a BlueZ profile test tool for Bluetooth 3D Synchronization Profile roles: `display` and `glasses`. It drives controller behavior directly through HCI commands/events.
- - Role switches: `-D/--display`, `-G/--glasses`, optional raw mode `-r`.

### `sources/base-system/bluez/tools/6lowpan-tester.c`

- Status: `OK`
- Automated test program for BlueZ 6LoWPAN kernel integration using `tester` framework and HCI emulation.
- - Core structs: `test_data`, `client_data`.

### `sources/base-system/bluez/tools/advtest.c`

- Status: `OK`
- `advtest` validates LE privacy/advertising behavior by configuring one controller as advertiser and another as scanner, and includes RSI generation utility from a SIRK.
- - Privacy constants: `ADV_IRK`, `SCAN_IRK`, peer address defaults.

### `sources/base-system/bluez/tools/avinfo.c`

- Status: `OK`
- `avinfo` connects to remote AVDTP endpoint and prints discovered stream endpoints and capabilities, including rich A2DP codec parsing.
- - AVDTP primitives: `AVDTP_DISCOVER`, `AVDTP_GET_CAPABILITIES`, `AVDTP_PSM=25`.

### `sources/base-system/bluez/tools/avtest.c`

- Status: `OK`
- `avtest` is an AVDTP/AVCTP protocol exerciser that can emulate accept/reject server behavior or send crafted client commands (including invalid/fragmented cases).
- - Protocol tables: AVDTP command/message IDs, AVCTP header and control constants.

### `sources/base-system/bluez/tools/bcmfw.c`

- Status: `OK`
- `bcmfw` is a Broadcom firmware file analyzer that parses command records and prints opcode/length details.
- - Parsing loop: `analyze_memory()` reads `(opcode, plen)` triplets.

### `sources/base-system/bluez/tools/bdaddr.c`

- Status: `OK`
- `bdaddr` reads and optionally changes controller BD_ADDR using vendor-specific HCI commands by manufacturer ID.
- - Vendor command handlers: Ericsson, CSR, TI, Broadcom, Zeevo, Marvell, ST.

### `sources/base-system/bluez/tools/bluemoon.c`

- Status: `OK`
- `bluemoon` is an Intel controller configuration/firmware utility supporting version queries, manufacturer mode operations, BD data/address tasks, firmware loading, and offline firmware image analysis.
- - Intel vendor opcodes: `CMD_READ_VERSION`, `CMD_MANUFACTURER_MODE`, `CMD_MEMORY_WRITE`, etc.

### `sources/base-system/bluez/tools/bluetooth-logger.service.in`

- Status: `OK`
- Template for systemd unit running BlueZ monitor logger (`btmon-logger`) to persist HCI logs.
- - `ExecStart=@PKGLIBEXECDIR@/btmon-logger -p -b /var/log/bluetooth/hci.log`

### `sources/base-system/bluez/tools/bluetooth-player.c`

- Status: `OK`
- Small CLI shell wrapper for BlueZ player client submenu over system D-Bus.
- - Prompt: `"[bluetooth-player]> "`.

### `sources/base-system/bluez/tools/bnep-tester.c`

- Status: `OK`
- Minimal automated test harness for BNEP socket availability with powered emulated BR/EDR controller.
- - Test lifecycle: mgmt pre-setup, HCI emulation, power-on callback, teardown.

### `sources/base-system/bluez/tools/bneptest.c`

- Status: `OK`
- Interactive BNEP client/server test utility supporting setup negotiation, control frame injection, and generic/compressed frame transmission.
- - Modes: `MODE_LISTEN`, `MODE_CONNECT`.

### `sources/base-system/bluez/tools/btattach.c`

- Status: `OK`
- `btattach` attaches serial Bluetooth controllers (Primary/AMP) to kernel HCI UART line discipline with selectable protocol and baud rate.
- - Serial setup: `open_serial()` configures raw termios and `N_HCI` line discipline.

### `sources/base-system/bluez/tools/btconfig.c`

- Status: `OK`
- Lightweight Bluetooth configuration utility scaffold that opens mgmt socket and runs signal-driven mainloop.
- - Global `mgmt` object from `mgmt_new_default()`.

### `sources/base-system/bluez/tools/btgatt-client.c`

- Status: `OK`
- Interactive LE GATT client over ATT fixed channel with command-driven discovery/read/write/notify/security operations.
- - Core object: `struct client` (`bt_att`, `gatt_db`, `bt_gatt_client`, reliable session id).

### `sources/base-system/bluez/tools/btgatt-server.c`

- Status: `OK`
- Interactive LE GATT server sample with dynamic GAP name characteristic, GATT Service Changed support, and optional Heart Rate service simulation.
- - Core object: `struct server` (ATT/GATT/db handles plus HR and Service Changed state).

### `sources/base-system/bluez/tools/btinfo.c`

- Status: `OK`
- `btinfo` fetches local controller information through raw or user-channel HCI access and exposes command-based info routines (currently `local`).
- - Command table: `local -> cmd_local()`.

### `sources/base-system/bluez/tools/btiotest.c`

- Status: `OK`
- General-purpose `btio` transport test utility for L2CAP, RFCOMM, SCO, and ISO connect/listen scenarios with configurable security, defer/accept/reject behavior, and disconnect timers.
- - Connection wrappers: `l2cap_connect/listen`, `rfcomm_connect/listen`, `sco_connect/listen`, `iso_connect/listen`.

### `sources/base-system/bluez/tools/btmgmt.c`

- Status: `OK`
- CLI shell entrypoint that wires BlueZ management submenu into shared shell framework.
- - Option support: `--index` passed through `bt_shell_opt`.

### `sources/base-system/bluez/tools/btmon-logger.c`

- Status: `OK`
- `btmon-logger` is a monitor-channel trace recorder. It opens `HCI_CHANNEL_MONITOR`, receives monitor frames, and writes them in BlueZ btsnoop format with optional rotation.
- - `struct monitor_hdr`: packed monitor header (`opcode`, `index`, `len`) parsed from monitor socket payloads.

### `sources/base-system/bluez/tools/btproxy.c`

- Status: `OK`
- `btproxy` bridges HCI packet streams between a host-side endpoint (TCP/Unix/vhci) and a real controller user channel. It supports server and client/redirect modes plus optional ECC capability emulation.
- - `struct proxy`: duplex buffers/state for host<->device forwarding (`host_fd`, `dev_fd`, packet accumulators, shutdown flags).

### `sources/base-system/bluez/tools/btsnoop.c`

- Status: `OK`
- `btsnoop` is an offline trace utility for BlueZ snoop files. It merges multiple captures and extracts targeted payloads (EIR, LE advertising data, SDP test vectors).
- - File format structs: `btsnoop_hdr`, `btsnoop_pkt` (big-endian fields).

### `sources/base-system/bluez/tools/check-selftest.c`

- Status: `OK`
- Tiny polling helper that prints kernel Bluetooth selftest status from debugfs nodes (`selftest_ecdh`, `selftest_smp`).
- - `check_result(name, pathname)`: retries `stat()` up to 50 times with 25ms sleeps, then reads one line and prints it.

### `sources/base-system/bluez/tools/ciptool.c`

- Status: `OK`
- Legacy CMTP/CIP command-line controller for discovering, creating, listing, and removing Bluetooth CMTP (Common ISDN Access Profile) connections.
- - Signal handling via `__io_canceled` for loopback session termination.

### `sources/base-system/bluez/tools/cltest.c`

- Status: `OK`
- Controller-to-controller connectionless L2CAP datagram test. It auto-selects two primary controllers, enables target scan, sends one packet, and prints received datagram metadata.
- - `find_controllers()`: enumerates HCI devices and picks source/destination addresses.

### `sources/base-system/bluez/tools/create-image.c`

- Status: `OK`
- Build utility that generates a minimal `newc` CPIO image, primarily packaging `tools/test-runner` as `/init` and appending `TRAILER!!!`.
- - `HDR_FMT` + `HDR_MAGIC` (`070701`) implement cpio newc header formatting.

### `sources/base-system/bluez/tools/eddystone.c`

- Status: `OK`
- Low Energy Eddystone advertisement demo utility using direct HCI user channel commands.
- - `start_eddystone()`: reset + read local features -> verify LE support.

### `sources/base-system/bluez/tools/example.psr`

- Status: `OK`
- Example CSR PSR-style key-value configuration snippet used as reference input (not executable code).
- - Contains six PSKEY assignments such as:

### `sources/base-system/bluez/tools/gap-tester.c`

- Status: `OK`
- Minimal BlueZ GAP test harness that verifies adapter discovery against an emulated controller using D-Bus and `hciemu`.
- - Global test state: `dbus_conn`, `dbus_client`, `adapter_proxy`, `hciemu_stack`.

### `sources/base-system/bluez/tools/gatt-service.c`

- Status: `OK`
- D-Bus GATT server example registering three custom services/characteristics/descriptors and exposing read/write operations through BlueZ `GattManager1`.
- - Interfaces: `GATT_SERVICE_IFACE`, `GATT_CHR_IFACE`, `GATT_DESCRIPTOR_IFACE`, manager `org.bluez.GattManager1`.

### `sources/base-system/bluez/tools/hci-tester.c`

- Status: `OK`
- Comprehensive HCI conformance/regression test executable built on BlueZ `tester` framework, covering core commands, LE crypto/ECC, inquiry, BR/EDR connection flow, and advertising-state reset behavior.
- - `struct user_data`: per-test channels for upper tester (IUT) and lower tester.

### `sources/base-system/bluez/tools/hciattach.c`

- Status: `OK`
- Primary UART bring-up utility for classic BlueZ HCI line discipline attachment (`N_HCI`), with broad vendor/device initialization support and daemonizable runtime.
- - `struct uart_t`: per-device profile (type IDs, protocol, init/switch speed, flow flags, PM mode, init/post hooks).

### `sources/base-system/bluez/tools/hciattach.h`

- Status: `OK`
- Shared interface header for `hciattach` and vendor-specific companion modules.
- - Line discipline/protocol constants:

### `sources/base-system/bluez/tools/hciattach_ath3k.c`

- Status: `OK`
- Atheros AR3k UART initialization module handling patch/config download, optional BDADDR programming, controller baud switching, and optional post-init power management command.
- - Firmware path constant: `FW_PATH "/lib/firmware/ar3k/"`.

### `sources/base-system/bluez/tools/hciattach_bcm43xx.c`

- Status: `OK`
- Broadcom BCM43xx UART attach backend: resets chip, identifies chip via local name, locates `.hcd` patch, downloads firmware, optionally sets BDADDR, and sets operational baud rate.
- - Firmware extension constant `FW_EXT ".hcd"`.

### `sources/base-system/bluez/tools/hciattach_intel.c`

- Status: `OK`
- Intel UART attach backend for patch sequencing (`.bseq`) and baud-rate migration with RTS toggling.
- - Patch location constants:

### `sources/base-system/bluez/tools/hciattach_qualcomm.c`

- Status: `OK`
- Qualcomm UART backend that probes controller identity, derives firmware filename from vendor response bytes, streams firmware commands, and resets the controller.
- - `read_command_complete()` validates vendor/event sequence after each firmware command write.

### `sources/base-system/bluez/tools/hciattach_st.c`

- Status: `OK`
- ST-specific helper module for STLC2500/BGB2xx initialization and firmware/settings file transfer.
- - `do_command()`: generic command transport and response parser for command-complete packets.

### `sources/base-system/bluez/tools/hciattach_ti.c`

- Status: `OK`
- Texas Instruments BRF/TI connectivity backend that executes `.bts` action scripts to configure firmware, serial parameters, optional deep-sleep command sequencing, and post-attach continuation over HCI socket.
- - BTS format structures: `bts_header`, `bts_action`, action-specific payload structs.

### `sources/base-system/bluez/tools/hciattach_tialt.c`

- Status: `OK`
- Alternative TI initialization backend that uploads a legacy `.bin` firmware command stream and attempts UART speed switch.
- - `read_command_complete()`: strict command-complete validator for expected opcode.

### `sources/base-system/bluez/tools/hciconfig.c`

- Status: `OK`
- `hciconfig` is a classic BlueZ controller configuration CLI for BR/EDR and partial LE control. It lists HCI devices, prints runtime/controller metadata, and applies adapter-level settings through kernel HCI ioctls and...
- - Global state: `static struct hci_dev_info di; static int all;`.

### `sources/base-system/bluez/tools/hcieventmask.c`

- Status: `OK`
- Small helper that computes and prints a recommended classic HCI event mask command based on controller version/features.
- - Seed event mask: `uint8_t events[8] = { ff ff ff ff ff 1f 00 00 }`.

### `sources/base-system/bluez/tools/hcisecfilter.c`

- Status: `OK`
- Utility that prints precomposed packet/event/command filter masks intended for a restricted "security-like" HCI command surface.
- - Builds and prints:

### `sources/base-system/bluez/tools/hcitool.c`

- Status: `OK`
- `hcitool` is the broad legacy Swiss-army CLI for HCI operations: discovery, connection management, link metrics, arbitrary command injection, and several LE workflows (scan, connect, accept/resolving list operations).
- - Command registry: large `command[]` dispatch table (`dev`, `scan`, `info`, `cmd`, `cc/dc`, `rssi`, `lescan`, `lecc`, `lecup`, etc.).

### `sources/base-system/bluez/tools/hex2hcd.c`

- Status: `OK`
- Converts Broadcom `.hex` firmware (Intel HEX records) into `.hcd` command streams and can also generate a version lookup table from firmware filenames.
- - Core parser: `process_record(...)`.

### `sources/base-system/bluez/tools/hid2hci.c`

- Status: `OK`
- Mode-switch utility for combo devices that boot as HID but can be switched to Bluetooth HCI mode (and partially back), using vendor/device-specific transport methods.
- - Modes: `enum mode { HCI, HID }`.

### `sources/base-system/bluez/tools/hid2hci.rules`

- Status: `OK`
- udev rule set that auto-triggers `hid2hci` for known Dell, Logitech, and CSR device signatures so Bluetooth radios move from HID-facing mode to HCI-usable mode.
- - Early guards:

### `sources/base-system/bluez/tools/hwdb.c`

- Status: `OK`
- Generates systemd hardware database style entries mapping Bluetooth company IDs (and a tiny product override table) to human-readable vendor/product names.
- - `product_table[]` contains explicit product-name exceptions keyed by `(vendor, product)`.

### `sources/base-system/bluez/tools/ibeacon.c`

- Status: `OK`
- Test tool that programs a controller to broadcast a static-format Apple iBeacon-style LE advertisement over an HCI user channel, with controlled startup/shutdown sequence.
- - Runtime globals: `urandom_fd`, `struct bt_hci *hci_dev`.

### `sources/base-system/bluez/tools/ioctl-tester.c`

- Status: `OK`
- Automated BlueZ test program validating Linux Bluetooth HCI ioctl behavior against an emulated controller (`hciemu`) and mgmt event orchestration.
- - Core test context: `struct test_data` (socket fd, hciemu handles, mgmt channels, condition counter, etc.).

### `sources/base-system/bluez/tools/iso-tester.c`

- Status: `OK`
- `iso-tester.c` is BlueZ’s large ISO socket integration test harness. It validates unicast CIS and broadcast BIS behavior against an emulated controller stack (`hciemu`/`bthost`) and Linux Bluetooth socket APIs (`BTPRO...
- - QoS construction macros:

### `sources/base-system/bluez/tools/isotest.c`

- Status: `OK`
- `isotest.c` is a manual/CLI ISO exerciser (not the automated tester framework). It can run sender, receiver, dump, reconnect, multiple-connect, and silent-connect flows for unicast or broadcast ISO sockets.
- - Runtime modes enum: `SEND`, `RECV`, `RECONNECT`, `MULTY`, `DUMP`, `CONNECT`.

### `sources/base-system/bluez/tools/l2cap-tester.c`

- Status: `OK`
- `l2cap-tester.c` is BlueZ’s automated L2CAP socket regression suite. It validates BR/EDR, LE, LE 5.2 PHY modes, and Enhanced Credit-Based Flow Control behaviors through emulated HCI peers and mgmt orchestration.
- - Core state types:

### `sources/base-system/bluez/tools/l2ping.c`

- Status: `OK`
- `l2ping.c` is a small CLI utility that sends L2CAP Echo Request/Response packets to measure reachability and round-trip timing, similar to ICMP ping but over Bluetooth L2CAP.
- - Global defaults:

### `sources/base-system/bluez/tools/l2test.c`

- Status: `OK`
- `l2test` is a low-level BlueZ L2CAP test tool for BR/EDR and LE sockets. It supports active and passive traffic tests, reconnect loops, duplex send/receive, packet dump mode, L2CAP info requests, and pairing triggers.
- - Mode enum: `SEND`, `RECV`, `RECONNECT`, `MULTY`, `DUMP`, `CONNECT`, `CRECV`, `LSEND`, `SENDDUMP`, `LSENDDUMP`, `LSENDRECV`, `CSENDRECV`, `INFOREQ`, `PAIRING`.

### `sources/base-system/bluez/tools/magic.btsnoop`

- Status: `OK`
- `magic.btsnoop` is a `file(1)` magic definition for identifying BTSnoop capture files and printing their version/type metadata.
- - Signature check at offset `0`: `btsnoop\0`.

### `sources/base-system/bluez/tools/mesh-cfgclient.c`

- Status: `OK`
- Interactive mesh configuration client/provisioner for `bluetooth-meshd` over D-Bus. It handles network creation/attach, unprovisioned scanning, provisioning/reprovisioning, local key/subnet management, remote node imp...
- - Core state structs: `meshcfg_app`, `meshcfg_node`, `unprov_device`, `generic_request`, `scan_data`.

### `sources/base-system/bluez/tools/mesh-cfgtest.c`

- Status: `OK`
- Automated mesh configuration integration test harness using `ell` tester + D-Bus. It spins up `bluetooth-meshd`, constructs client/server app objects, performs startup provisioning/key bootstrap, then validates config...
- - Primary app models: `client_app` and `server_app` with element/model layouts.

### `sources/base-system/bluez/tools/mesh-tester.c`

- Status: `OK`
- Controller/management API test program for mesh-related mgmt operations using BlueZ emulation (`hciemu`, `bthost`). It validates mgmt command responses, events, and expected HCI command side effects.
- - Central runtime struct: `test_data` (mgmt handles, expected settings, hciemu instance, condition counters).

### `sources/base-system/bluez/tools/meshctl.c`

- Status: `OK`
- Interactive CLI for BlueZ mesh over GATT proxy/provisioning. It manages adapters/devices over BlueZ D-Bus, discovers mesh services, provisions nodes, opens proxy sessions, and exposes operator commands for connect/dis...
- - Core state:

### `sources/base-system/bluez/tools/mgmt-tester.c`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bluez/tools/mgmt-tester.c`

### `sources/base-system/bluez/tools/missing.h`

- Status: `OK`
- Small portability shim: provides `basename(const char *path)` when the platform headers do not declare it.
- - Guarded by `#if !HAVE_DECL_BASENAME`.

### `sources/base-system/bluez/tools/mpris-proxy.c`

- Status: `OK`
- `mpris-proxy` bridges BlueZ media player interfaces (`org.bluez.Media*`) to MPRIS interfaces (`org.mpris.MediaPlayer2*`). It exposes each Bluetooth media player as an MPRIS player on the session bus and optionally exp...
- - Global state: `adapter`, `client`, `obex_client`, `players`, `transports`, `obex_sessions`.

### `sources/base-system/bluez/tools/mpris-proxy.service.in`

- Status: `OK`
- Systemd user-unit template to run `mpris-proxy` as a simple service.
- - `ExecStart=@PKGBINDIR@/mpris-proxy` (substituted at build/install time).

### `sources/base-system/bluez/tools/nokfw.c`

- Status: `OK`
- Offline Nokia Bluetooth firmware analyzer that parses packetized binary blobs and prints decoded command summaries.
- - Packet model:

### `sources/base-system/bluez/tools/obex-client-tool.c`

- Status: `OK`
- Interactive OBEX client test utility supporting UNIX socket or Bluetooth transports and basic OBEX operations (`connect`, `put`, `get`).
- - Runtime state: `GMainLoop *main_loop`, `GObex *obex`.

### `sources/base-system/bluez/tools/obex-server-tool.c`

- Status: `OK`
- Simple OBEX server test tool handling incoming `CONNECT`, `PUT`, and `GET` requests over UNIX or Bluetooth transports.
- - Global state: `main_loop`, `clients` (list of active `GObex` instances).

### `sources/base-system/bluez/tools/obexctl.c`

- Status: `OK`
- Interactive control shell for BlueZ OBEX daemon (`org.bluez.obex`) supporting session management and profile-specific operations (OPP, FTP, PBAP, MAP).
- - Core lists/proxies: `sessions`, `transfers`, `opps`, `ftps`, `pbaps`, `maps`, `msgs`, plus `default_session` and `client` proxy.

### `sources/base-system/bluez/tools/oobtest.c`

- Status: `OK`
- Out-of-band pairing test harness that configures two controllers via BlueZ management interface and drives BR/EDR or LE pairing with configurable OOB data modes.
- - Feature toggles: `use_bredr`, `use_le`, `use_sc`, `use_sconly`, `use_legacy`, `use_random`, `use_privacy`, `use_debug`, `use_cross`.

### `sources/base-system/bluez/tools/parse_companies.pl`

- Status: `OK`
- Perl helper script that extracts Bluetooth company identifiers from HTML and emits C `switch` case lines mapping numeric IDs to company names.
- - `%known_entities`: small HTML entity conversion table.

### `sources/base-system/bluez/tools/rctest.c`

- Status: `OK`
- Legacy RFCOMM throughput/connectivity test program supporting multiple active and passive traffic modes for manual stress testing.
- - Test modes enum: `SEND`, `RECV`, `RECONNECT`, `MULTY`, `DUMP`, `CONNECT`, `CRECV`, `LSEND`, `AUTO`.

### `sources/base-system/bluez/tools/rfcomm-tester.c`

- Status: `OK`
- Automated RFCOMM socket integration tests built on BlueZ emulation framework (`hciemu`, `bthost`, shared tester harness).
- - `struct test_data`: per-test context (mgmt, emu instance, IO watch IDs, transfer counters).

### `sources/base-system/bluez/tools/rfcomm.c`

- Status: `OK`
- User utility for RFCOMM TTY lifecycle management and live connections (`bind/create`, `release`, `show`, `connect`, `listen`, `watch`).
- - Command table `command[]` maps aliases and handlers.

### `sources/base-system/bluez/tools/rtlfw.c`

- Status: `OK`
- Realtek Bluetooth firmware config analyzer that parses config blobs and prints entry offsets/payloads.
- - Signature constant: `CONFIG_MAGIC = 0x8723ab55`.

### `sources/base-system/bluez/tools/sco-tester.c`

- Status: `OK`
- Implements automated SCO (Synchronous Connection-Oriented) test coverage for BlueZ tooling, focused on validating control/data-path behavior through scripted test cases rather than manual socket interaction.
- - Test-case table driven structure (pattern used across BlueZ `*-tester.c` tools).

### `sources/base-system/bluez/tools/scotest.c`

- Status: `OK`
- Provides a manual SCO test utility for interactive validation of SCO link behavior (server/client style operation, socket establishment, and payload flow checks).
- - Command-line argument parsing for role/mode and peer addressing.

### `sources/base-system/bluez/tools/sdptool.c`

- Status: `OK`
- Implements the BlueZ SDP command-line client for browsing, querying, and publishing Bluetooth Service Discovery Protocol records.
- - Large command-dispatch table mapping subcommands (browse/search/add/del-style flows) to handlers.

### `sources/base-system/bluez/tools/seq2bseq.c`

- Status: `OK`
- Converts sequence-oriented input data into BlueZ-oriented binary sequence output (utility transformation tool used in protocol/testing workflows).
- - Input parser for source sequence format and token interpretation.

### `sources/base-system/bluez/tools/smp-tester.c`

- Status: `OK`
- Defines automated tests for Bluetooth Security Manager Protocol behavior, targeting pairing/security procedure correctness and regression detection.
- - Table-driven SMP test scenarios with expected outcomes for each pairing/security path.

### `sources/base-system/bluez/tools/test-runner.c`

- Status: `OK`
- Implements a generic test execution coordinator used by BlueZ tooling to register, schedule, and report structured test cases.
- - Core test registration/execution structures (case metadata, callbacks, status tracking).

- ... 4 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
