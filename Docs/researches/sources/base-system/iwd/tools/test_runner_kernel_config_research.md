# Research: sources/base-system/iwd/tools/test_runner_kernel_config

Source group: `group-003470-c8428a4ec7ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/tools/hw.conf`
- **Purpose:** Example hardware mapping for test environments using physical adapters instead of pure `mac80211_hwsim`.
- **Important config:** `[PCIAdapters]` and `[USBAdapters]` map placeholder keys (`rad0`, `rad1`, …) to PCI BDF (`05:00.0`) or USB bus/address (`1,5`).
- **Dependencies:** Consumed by test tooling (`run-tests`/`runner.py`) when `--hw` is used.
- **Integration role:** Bridges logical test radio names to host-passthrough devices for QEMU/hardware-backed test runs.
- **Risks:** Comments explicitly note PCI passthrough is host-kernel/boot-config sensitive; mismatched mappings can silently target wrong adapters.
- **Study notes:** `rad#` labels are logical placeholders only; they do not represent kernel phy names.

### `sources/base-system/iwd/tools/hwsim-dbus.conf`
- **Purpose:** D-Bus policy file for the `hwsim` simulation daemon service.
- **Important config:** Grants `root` ownership/sending to `net.connman.hwsim`; allows `wheel` group to send; denies default context.
- **Dependencies:** System bus config inclusion and D-Bus daemon policy loading.
- **Integration role:** Security gate for clients controlling simulated radios/rules via D-Bus.
- **Risks:** If deployed too broadly, members of `wheel` can influence simulation behavior; if missing, daemon API may be unreachable.
- **Study notes:** File assumes base `system.conf` denies all and this file “punches holes”.

### `sources/base-system/iwd/tools/hwsim.c`
- **Purpose:** Main userspace wireless simulation utility/daemon for `MAC80211_HWSIM`; supports CLI radio management and long-running D-Bus-controlled simulation medium.
- **Important symbols/config:**
- `HWSIM_SERVICE` and interfaces: `.RadioManager`, `.Radio`, `.Interface`, `.RuleManager`, `.Rule`.
- Netlink command/attribute enums for hwsim family (`HWSIM_CMD_*`, `HWSIM_ATTR_*`).
- `struct hwsim_rule` controls drop/delay/signal/prefix/match filtering.
- `struct radio_info_rec` / `struct interface_info_rec` caches radio/interface state and D-Bus object paths.
- CLI actions: list/create/destroy or daemon mode (`ACTION_*`), plus iftype/cipher disable options.
- **Dependencies:** ELL (`l_genl`, `l_dbus`, queues, main loop), nl80211/mac80211_hwsim kernel APIs, rtnetlink, iwd internal helpers (`util`, `storage`, `mpdu`, `crypto`, `nl80211util/cmd`), sysfs reads under `/sys/class/ieee80211`.
- **Integration role:**
- Registers as hwsim transmission medium (`HWSIM_CMD_REGISTER`) unless `--no-register`.
- Mirrors kernel radio/interface lifecycle to D-Bus objects and property updates.
- Intercepts/forwards frames, applies rule engine, emits TX status/ACK behavior.
- Provides external control plane: create/destroy radios, send custom frames, add/remove/tune rules.
- **Risks:**
- Heavy reliance on kernel attribute shapes and sysfs format (address/index parsing).
- Uses static buffers for object paths; thread safety assumes single-threaded loop.
- Rule interactions can be subtle (bidirectional matching, `match_times`, ACK-drop logic).
- Error handling sometimes logs and continues; partial state divergence is possible.
- **Study notes:**
- `process_frame()` + `process_rules()` is the core medium simulation logic.
- D-Bus object tree is rooted at `/`, with radios `/radio<ID>`, interfaces `/radio<ID>/<ifindex>`, rules `/rule<ID>`.
- Understand startup phases: family discovery → radio dump → interface dump → notifier registration.

### `sources/base-system/iwd/tools/hwsim.rst`
- **Purpose:** Minimal manpage for `hwsim`.
- **Important config/symbols:** Documents only `-v/--version` and `-h/--help`.
- **Dependencies:** Built/install docs tooling for manpages.
- **Integration role:** User-facing documentation entry point.
- **Risks:** Substantially incomplete relative to actual CLI in `hwsim.c` (missing create/list/destroy and tuning options).
- **Study notes:** Treat as stale/underspecified; code is authoritative for current behavior.

### `sources/base-system/iwd/tools/ios_convert.py`
- **Purpose:** Converts iOS mobileconfig/CMS payloads into IWD `.8021x`/hotspot provisioning files.
- **Important symbols/config:**
- `Network` class captures parsed EAP/hotspot attributes.
- `process_eap_config`, `process_payload*` extract XML plist keys.
- `write_network()` emits `[Security]`, optional `[Hotspot]`, `[EAPoL]`, and embedded CA block.
- `find_root_ca()` parses cert chains and resolves root CA from chain/system.
- CLI flags: `--input` DER mobileconfig or `--xml`, `--iwd-out`, `--user`, `--passwd`, `--verbose`.
- **Dependencies:** `openssl` CLI (`cms`, `verify`, `x509`), Python `ElementTree`, filesystem paths (`/var/lib/iwd`, `/etc/ssl/certs`, `/tmp`).
- **Integration role:** Provisioning migration tool for enterprise/hotspot credentials into IWD format.
- **Risks:**
- Writes sensitive credentials optionally in plaintext.
- Uses fixed temp filenames in `/tmp` (`intermediate*.pem`, `certchain.crt`) with race/collision/security concerns.
- Parsing assumes specific plist key order/presence; limited EAP coverage (TTLS/PEAP only).
- Minimal subprocess error checking; abrupt `exit()` calls in helpers.
- **Study notes:** Good candidate for hardening via `tempfile`, structured plist parsing, and stricter openssl return-code handling.

### `sources/base-system/iwd/tools/iwd-decrypt-profile.c`
- **Purpose:** CLI utility to decrypt encrypted IWD network profile files using passphrase or key file.
- **Important symbols/config:** `secret_from_file()`, `storage_init()`, `__storage_decrypt()`, `storage_network_ssid_from_path()`, options `--pass/--file/--infile/--outfile/--name`.
- **Dependencies:** ELL settings API, iwd storage/common internals, POSIX file/mmap APIs.
- **Integration role:** Offline troubleshooting/migration/inspection tool for encrypted profile data.
- **Risks:**
- `getopt_long` short option string appears inconsistent with options requiring args (potential parsing bug/confusion).
- Output file open flags omit truncation/exclusive semantics; may preserve stale trailing content in existing files.
- Secrets passed via argv can leak through process listings.
- **Study notes:** Validate CLI behavior empirically; prefer `--file` over `--pass` for operational hygiene.

### `sources/base-system/iwd/tools/probe-req.c`
- **Purpose:** Sends a crafted broadcast Wi-Fi Probe Request frame through nl80211 from a selected station interface.
- **Important symbols/config:** static `probe_req_body` (SSID `DIRECT-`, WPS/P2P IEs), interface discovery callbacks, optional frequency argument.
- **Dependencies:** ELL generic netlink, nl80211 attrs/commands, socket/ioctl for `IFF_UP` checks, MPDU structures.
- **Integration role:** Low-level frame injection utility for testing scan/probe behavior.
- **Risks:**
- Hardcoded frame contents may be non-generic and possibly outdated for modern interoperability tests.
- Chooses first UP station interface; deterministic only within current interface ordering.
- Minimal validation of regulatory/channel constraints beyond kernel response.
- **Study notes:** Core flow is `NL80211_CMD_GET_INTERFACE` dump → choose interface → `NL80211_CMD_FRAME` send.

### `sources/base-system/iwd/tools/run-iwd.sh`
- **Purpose:** Launches `./src/iwd` under `systemd-run` with hardened unit properties and D-Bus service semantics.
- **Important config:** sandboxing/protection flags (`NoNewPrivileges`, `ProtectSystem=strict`, `DevicePolicy=closed`, rfkill allowlist, state/config dirs), `BusName=net.connman.iwd`.
- **Dependencies:** systemd runtime (`systemd-run`), local `./src/iwd`.
- **Integration role:** Developer/test convenience wrapper approximating service-manager constraints.
- **Risks:** Uses `$*` unquoted (argument splitting/globbing risk); hardcoded unit name may collide with existing `iwd.service`.
- **Study notes:** Prefer `"$@"` for robust argv forwarding.

### `sources/base-system/iwd/tools/run-tests`
- **Purpose:** Main Python orchestrator for IWD autotests/unit tests, including environment setup, process lifecycle, namespaces, radio/AP setup, and result reporting.
- **Important symbols/config:**
- `TestContext` central state object.
- `Radio`/`VirtualRadio`, `Hostapd` abstractions, namespace-aware process setup.
- Test pipeline: `pre_test()` → multiprocessing `start_test()` → `post_test()`.
- Result model `SimpleResult`, table output, optional PASS/FAIL file.
- **Dependencies:** `runner.py`, `utils.py` (`Process`, `Namespace`), D-Bus GLib loop, host tools (`iw`, `hostapd`, `wpa_supplicant`, `ofonod`, `phonesim`, `git`, etc.).
- **Integration role:** End-to-end harness that binds kernel/radio simulation, daemon processes, and Python tests.
- **Risks:**
- Large mutable global state (`config`, `intf_id`) and side effects in `/tmp`.
- Cleanup is best-effort; leaked files/processes can impact later tests.
- Uses direct shell commands and broad exception handling; failures may become non-local.
- **Study notes:** Understand `--hw` path vs virtual radios; that split changes how radios and configs are mapped.

### `sources/base-system/iwd/tools/runner.py`
- **Purpose:** Runner backend selection and VM/UML bootstrapping for tests, including mount setup and argument transport into guest/init context.
- **Important symbols/config:**
- Parser stack (`RunnerCoreArgParse`, `RunnerArgParse`), `RunnerNamespace.to_cmd()`.
- `Runner` factory returns `QemuRunner` or `UmlRunner`.
- Mount/device tables and low-level `libc.mount` wrapper.
- QEMU/UML command-line construction, passthrough logic, timeout defaults.
- **Dependencies:** Host binaries (`qemu-system-x86_64`, UML kernel), filesystem layout, `ctypes` libc calls, kernel features (9p/hostfs, hwsim).
- **Integration role:** Infrastructure layer that creates isolated execution environment for `run-tests`.
- **Risks:**
- Complex privileged operations (mounts, reboot calls, vfio passthrough).
- Environment/CLI propagation via `to_cmd()` string can be brittle for special characters.
- Security assumptions around mounting host paths into guest.
- **Study notes:** Distinguish host-side lifecycle (`start`) from guest-side `prepare_environment()` behavior.

### `sources/base-system/iwd/tools/test-runner`
- **Purpose:** Minimal entrypoint script that instantiates `Runner` and calls `start()`.
- **Important symbols/config:** `Runner().start()`.
- **Dependencies:** `runner.py`.
- **Integration role:** Thin launcher for selected backend.
- **Risks:** None significant beyond inherited runner behavior.
- **Study notes:** Useful as canonical executable shim in toolchains.

### `sources/base-system/iwd/tools/test_runner_kernel_config`
- **Purpose:** Shell helper to enable kernel config options required for IWD test execution (wireless stack, crypto, UML/QEMU support).
- **Important config:** Enables `CFG80211`, `MAC80211_HWSIM`, crypto primitives, RNG, `HOSTFS`, `UML_TIME_TRAVEL_SUPPORT`, and disables signed-regdb requirement.
- **Dependencies:** Kernel `scripts/config`.
- **Integration role:** Prepares kernel features expected by `runner.py`/`run-tests`.
- **Risks:** Assumes target tree and symbols exist; forcing options may conflict with distro/kernel policy.
- **Study notes:** Good checklist when debugging missing-kernel-feature test failures.

### `sources/base-system/iwd/tools/utils.py`
- **Purpose:** Shared runtime utilities for test harness: process wrapper with async log capture, namespace management, ad-hoc D-Bus setup, and simple metrics charting.
- **Important symbols/config:**
- `Process` subclass of `subprocess.Popen` with GLib IO watch, verbose/log routing, namespace execution, service/socket waits.
- `Namespace` class creates netns, launches dbus-daemon per namespace, starts iwd with test env vars.
- `dbus_config` allows anonymous broad access for isolated test buses.
- `BarChart` for memory trend display.
- **Dependencies:** GLib main loop, Python `dbus`, `ip netns`, `dbus-daemon`, runner argument parser.
- **Integration role:** Operational substrate used heavily by `run-tests` and related helpers.
- **Risks:**
- Broad D-Bus policy is intentionally permissive; unsafe outside isolated test contexts.
- Process lifecycle and IO hooks are complex; missed cleanup can leak watchers/files.
- `_append_outfile()` path handling is unconventional and can produce odd path joins.
- **Study notes:** Key to understanding harness behavior is `Process.process_io()` and `Namespace.non_block_wait()` interaction with GLib event loop.

