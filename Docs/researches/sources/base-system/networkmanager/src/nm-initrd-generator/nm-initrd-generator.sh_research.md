# Research: sources/base-system/networkmanager/src/nm-initrd-generator/nm-initrd-generator.sh

Source group: `group-004094-71e24519ab50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/nm-initrd-generator/README.md`
- **Purpose:** Defines `nm-initrd-generator` as an initrd-time CLI that translates kernel cmdline networking options into NetworkManager config before NM starts.
- **Important config surface:** Points to `man 8 nm-initrd-generator` and `man 7 dracut.cmdline` as the canonical option/behavior contracts.
- **Integration role:** Clarifies lifecycle: invoked by dracut in initrd, then exits after generating config (not a long-running daemon).
- **Risk:** README is intentionally minimal; most behavior is in code/manpages, so drift risk is documentation incompleteness.
- **Study notes:** Treat this file as scope declaration; actual semantics live in parser code (`nmi-cmdline-reader.c`) and generated file writers (`nm-initrd-generator.c`).

## `sources/base-system/networkmanager/src/nm-initrd-generator/meson.build`
- **Purpose:** Build wiring for `nm-initrd-generator` and helper static lib `nmi-core`.
- **Important symbols/configuration:**
  - `libnmi_core` static library bundles readers: cmdline, DT, iBFT, NBFT.
  - `executable('nm-initrd-generator', ...)` links many internal NM libs (`libnm_core_impl`, `libnm_platform`, `libnm_crypto`, etc.).
  - Installs binary to `nm_libexecdir`.
  - Conditionally installs `nm-initrd-generator.sh` into `systemd_systemdsystemgeneratordir` when `install_systemdgeneratordir` is enabled.
- **Dependencies:** Heavy reliance on internal NetworkManager components and linker script settings.
- **Integration role:** Connects parser modules into one initrd generator binary and optionally systemd generator hook.
- **Risk:** Feature/packaging differences depend on Meson options (e.g., whether systemd generator script is installed).

## `sources/base-system/networkmanager/src/nm-initrd-generator/nm-initrd-generator.c`
- **Purpose:** Main entrypoint; parses CLI/kernel args, invokes cmdline reader, emits NM connection keyfiles plus runtime config snippets and optional hostname file.
- **Important symbols/configuration:**
  - Defaults: `DEFAULT_SYSFS_DIR=/sys`, initrd data dir `NMRUNDIR/initrd`, run config dir `NMRUNDIR/conf.d`.
  - Options: `--connections-dir`, `--persistent-connections-dir`, `--initrd-data-dir`, `--sysfs-dir`, `--run-config-dir`, `--stdout`.
  - Always generates carrier-timeout config (`15-carrier-timeout.conf`), with default 10s if not specified.
  - Optional DNS configs from parsed cmdline: `16-global-dns.conf`, `16-dns-backend.conf`.
  - `output_conn()` normalizes each connection, tags `user.origin=nm-initrd-generator`, writes mode `0600`.
- **Dependencies:** GLib/GKeyFile, NM keyfile writer, NM config constants, `nmi_cmdline_reader_parse()`.
- **Integration role:** Final assembly/writer layer between parsed model and filesystem artifacts used by early NetworkManager.
- **Risks:**
  - Error path in `output_conn` prints `error->message`; assumes error is always set on failure paths.
  - Behavior split between stdout mode and filesystem mode can hide write-permission issues during dry runs.
- **Study notes:** Most policy decisions are delegated to parser; this file is mainly orchestration + serialization.

## `sources/base-system/networkmanager/src/nm-initrd-generator/nm-initrd-generator.h`
- **Purpose:** Shared interface/constants for generator and reader modules.
- **Important symbols/configuration:**
  - Timeouts/priorities: `NMI_WAIT_DEVICE_TIMEOUT_MSEC`, `NMI_IP_REQUIRED_TIMEOUT_MSEC`, cmdline vs firmware autoconnect priorities.
  - Inline helper `get_ip_address_family()` wraps NM inet parsers with/without prefix support.
  - Public reader APIs: iBFT read/update, DT parse, NBFT parse, cmdline parse.
- **Dependencies:** NM core headers/types (`NMConnection`, utils), AF family parsing.
- **Integration role:** Contract boundary between `nm-initrd-generator.c` and all reader implementations.
- **Risk:** Inline parse helper returns `AF_UNSPEC` for any parse failure; callers must consistently handle ambiguity.
- **Study notes:** Good map of module responsibilities and data flow.

## `sources/base-system/networkmanager/src/nm-initrd-generator/nm-initrd-generator.sh`
- **Purpose:** systemd generator script to mask/enable the correct NM units depending on initrd vs host context.
- **Important symbols/configuration:**
  - `initrd_units`: `NetworkManager-config-initrd.service`, `NetworkManager-initrd.service`, `NetworkManager-wait-online-initrd.service`.
  - `host_units`: host NM service/dispatcher/wait-online units.
  - Branches on `SYSTEMD_IN_INITRD`.
- **Dependencies:** systemd generator invocation contract (`$1` target dir), filesystem symlinks to `/dev/null` and `/usr/lib/systemd/system/*`.
- **Integration role:** Prevents bus-name conflict (`org.freedesktop.NetworkManager`) by masking one side; wires initrd units into `initrd.target.wants` and `network-online.target.wants`.
- **Risks:**
  - Assumes unit files are in `/usr/lib/systemd/system`.
  - Ignores symlink errors (`2>/dev/null`) which can hide partial setup.
- **Study notes:** Operationally critical for clean NM handoff between initrd and real root.

## `sources/base-system/networkmanager/src/nm-initrd-generator/nmi-cmdline-reader.c`
- **Purpose:** Core parser converting dracut/kernel cmdline tokens into a set of `NMConnection` objects plus global outputs (hostname, carrier timeout, DNS backend/mode, global DNS list).
- **Important symbols/configuration:**
  - `Reader` state tracks connection hash/order, VLAN parents, explicit-IP markers, bootdev/default connection, znet mappings, DHCP/DNS knobs.
  - `reader_create_connection()` seeds default IPv4/IPv6 DHCP-ish settings, autoconnect policy, timeout fields.
  - Supported tags include `ip=`, `rd.route=`, `bridge=`, `bond=`, `team=`, `vlan=`, `ib.pkey=`, `bootdev=`, `nameserver=`, `rd.znet*`, `rd.ethtool`, `rd.net.dhcp.*`, `rd.net.dns*`, `BOOTIF`, `rd.neednet`.
  - Firmware merge paths: iBFT (`nmi_ibft_*`), DT (`nmi_dt_reader_parse`), NBFT (`nmi_nbft_reader_parse`) with gating (`rd.nvmf.nonbft`, dracut NBFT marker).
  - Final normalization scrub (`_normalize_conn`) clears DHCP-only fields when methods are static/disabled.
- **Dependencies:** Broad NM internals (settings APIs, inet parsing, routes, validation helpers), GLib containers.
- **Integration role:** Main policy engine of the generator; upstream of file emission in `nm-initrd-generator.c`.
- **Risks:**
  - Parser is dense and stateful; subtle ordering/precedence interactions are easy to regress.
  - Unknown/invalid tokens are often downgraded to warnings and defaults (`auto`), which may mask misconfiguration.
  - Some options are explicitly unimplemented/ignored (`peer` handling etc.).
- **Study notes:** Focus on precedence rules: explicit `ip=` vs defaults, `neednet` forcing fallback connection, BOOTIF/bootdev selection, VLAN parent IP disabling.

## `sources/base-system/networkmanager/src/nm-initrd-generator/nmi-dt-reader.c`
- **Purpose:** Reads Open Firmware / device-tree boot networking data from sysfs and builds one firmware-priority `NMConnection`.
- **Important symbols/configuration:**
  - Reads from `.../firmware/devicetree/base/chosen` plus bootpath device properties.
  - Handles BOOTP/DHCP vs static config (`client-ip`, `gateway-ip`, `netmask-ip` or tokenized bootpath args).
  - Applies optional wired properties: speed, duplex, MAC/cloned MAC.
  - Connection ID: `"OpenFirmware Connection"`, autoconnect priority firmware.
- **Dependencies:** GLib file I/O, NM IP parsing and setting APIs.
- **Integration role:** Additional firmware source merged by cmdline reader (`reader_read_all_connections_from_fw`).
- **Risks:**
  - **Probable bug:** `dt_get_hwaddr_property()` formats MAC with `buf[4]` twice, likely missing `buf[5]`.
  - Complex token parsing from bootpath extensions can be firmware-specific and fragile.
- **Study notes:** Verify behavior against OF specs cited in comments; especially static-prefix derivation fallback paths.

## `sources/base-system/networkmanager/src/nm-initrd-generator/nmi-ibft-reader.c`
- **Purpose:** Imports iBFT NIC blocks from sysfs and maps each block into NM connection settings (wired or VLAN + IP config).
- **Important symbols/configuration:**
  - `nmi_ibft_read()` scans `/sys/firmware/ibft`, optionally `modprobe iscsi_ibft` if missing.
  - `nmi_ibft_update_connection_from_nic()` composes VLAN/wired/IP/connection settings then normalizes.
  - `ip_setting_add_from_block()` interprets iBFT `origin` to choose DHCP/manual semantics for v4/v6.
  - Deterministic UUID generation via `nm_uuid_generate_from_strings_old(...)`.
- **Dependencies:** sysfs, GLib dirs/files, NM setting APIs, platform helper for modprobe.
- **Integration role:** Used both for full import and per-connection augmentation when `ip=...:ibft` or iscsi flags are present.
- **Risks:**
  - Firmware data quality issues (missing/invalid MAC/IP/prefix) can invalidate generated connections.
  - Runtime side effect: module loading attempt in initrd path.
- **Study notes:** iBFT VLAN semantics differ (VLAN ID `0` means “no VLAN” here).

## `sources/base-system/networkmanager/src/nm-initrd-generator/nmi-nbft-reader.c`
- **Purpose:** Optional NBFT (NVMe Boot Firmware Table) importer creating NM connections from NBFT HFI descriptors.
- **Important symbols/configuration:**
  - Compiled only under `WITH_NBFT`; otherwise stub returns `NULL`.
  - Dynamically loads `libnvme.so.1` and resolves `nvme_nbft_read/free` (with `dlvsym` versioning when available).
  - Parses ACPI tables under `/sys/firmware/acpi/tables/NBFT*`.
  - Supports only `transport == "tcp"`.
  - Handles VLAN HFIs by creating/using a parent wired connection with IP disabled and separate VLAN connection.
  - DHCP detection combines override flag, IP origin, and DHCP-server presence.
- **Dependencies:** `libnvme`, `dlopen`/`dlsym`, NM settings APIs.
- **Integration role:** Added in cmdline parser unless dracut already handled NBFT or `rd.nvmf.nonbft` disables it.
- **Risks:**
  - Silent feature loss when libnvme or symbols are unavailable at runtime.
  - Firmware inconsistencies handled with fallbacks (e.g., IPv6 prefix `0` -> `/64`), which may not match operator intent.
- **Study notes:** Good example of runtime-optional feature gating + graceful degradation path.

