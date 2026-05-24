# Research: sources/base-system/iwd/doc/access-point-diagnostic-api.txt

Source group: `group-003454-d30f0123298c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/doc/8021x-wired-testing.txt`
- **Purpose:** How to test 802.1X/EAP over a Linux `veth` pair using `hostapd` (authenticator) and `wpa_supplicant` (supplicant), optionally with netns isolation.
- **Important symbols/config:** `ip link add ... type veth`; hostapd `driver=wired`, `ieee8021x=1`, `eap_server=1`; wpa_supplicant `key_mgmt=IEEE8021X`, `eap=PEAP`, `phase2="auth=MSCHAPV2"`.
- **Dependencies:** Linux `iproute2`, `hostapd` built with `CONFIG_DRIVER_WIRED=y`, `wpa_supplicant`, cert/key files, EAP user file.
- **Integration role:** Developer test harness for wired EAP behavior without physical wired testbed.
- **Risks:** Using same cert for CA/server is explicitly “for simplicity” only; fragile path/cert setup; link state (`NO-CARRIER`) can mislead troubleshooting.
- **Study notes:** Good baseline for reproducing auth flows and adding debug (`-dd`, `-K`) before wireless-specific debugging.

### `sources/base-system/iwd/doc/access-point-api.txt`
- **Purpose:** D-Bus API for AP mode control and AP-side scan visibility.
- **Important symbols/config:** Interface `net.connman.iwd.AccessPoint` (experimental); methods `Start`, `Stop`, `StartProfile`, `Scan`, `GetOrderedNetworks`; properties `Started`, `Name`, `Scanning`, `Frequency`, cipher properties.
- **Dependencies:** Device must be in AP mode; profile files in `/var/lib/iwd/ap/<ssid>.ap` for `StartProfile`.
- **Integration role:** Primary control plane for AP lifecycle and AP telemetry exposed to clients.
- **Risks:** `Stop()` does not switch device mode back; many `Busy/AlreadyExists/NotFound` paths require robust client state handling.
- **Study notes:** Compare cipher-related properties with profile syntax consistency (`PairwiseCiphers`, `GroupCipher`).

### `sources/base-system/iwd/doc/access-point-diagnostic-api.txt`
- **Purpose:** Experimental per-client diagnostics for AP-connected stations.
- **Important symbols/config:** `GetDiagnostics()` returns array of dicts keyed by `Address`, optional RSSI/rates/MCS/modes/timers.
- **Dependencies:** AP mode and connected clients.
- **Integration role:** Observability endpoint for AP health/performance tooling.
- **Risks:** Optional fields are highly state/driver dependent; callers must handle sparse dictionaries.
- **Study notes:** Rate units are `100 kbit/s`; useful for correlating link adaptation issues.

### `sources/base-system/iwd/doc/adapter-api.txt`
- **Purpose:** D-Bus abstraction for physical adapter capabilities and power.
- **Important symbols/config:** `Powered`, `Name`, optional `Model`/`Vendor`, `SupportedModes` (`ad-hoc`, `station`, `ap`).
- **Dependencies:** Underlying hardware/driver capability reporting.
- **Integration role:** Capability discovery and top-level radio power control.
- **Risks:** Confusing adapter-level power with per-device mode/availability can cause incorrect UI logic.
- **Study notes:** `SupportedModes` constrains valid `Device.Mode` transitions.

### `sources/base-system/iwd/doc/adhoc-api.txt`
- **Purpose:** Experimental API for IBSS (Ad-Hoc) lifecycle.
- **Important symbols/config:** `Start(ssid, psk)`, `StartOpen(ssid)`, `Stop()`; properties `ConnectedPeers`, `Started`.
- **Dependencies:** Device in `ad-hoc` mode.
- **Integration role:** Enables non-infrastructure mesh-like peer networking via D-Bus.
- **Risks:** `Stop()` does not revert mode; `AlreadyExists/Busy` race conditions if clients assume idempotency.
- **Study notes:** Tracks peers by MAC only; app layer must map peers to higher-level identity if needed.

### `sources/base-system/iwd/doc/agent-api.txt`
- **Purpose:** Secret input and network-configuration handoff via agents.
- **Important symbols/config:** `AgentManager` registration APIs; `Agent` methods (`RequestPassphrase`, `RequestUserNameAndPassword`, etc.); `NetworkConfigurationAgent` methods (`ConfigureIPv4/IPv6`, cancel paths).
- **Dependencies:** D-Bus service implementing required interfaces; `EnableNetworkConfiguration` for network config agent support.
- **Integration role:** Core extensibility point for interactive auth and externalized IP configuration commit.
- **Risks:** Connection completion can block on agent replies/timeouts; many cancel/error reasons must be handled precisely.
- **Study notes:** `Configure*` receives full replacement config snapshots; unknown future keys should be tolerated.

### `sources/base-system/iwd/doc/automatic-net-selection.txt`
- **Purpose:** Documents auto-connect ranking factors.
- **Important symbols/config:** Inputs include signal, RSN vs legacy WPA, auth requirement, privacy capability bit, max rate, channel utilization, and connection history.
- **Dependencies:** Scan/BSS metadata plus known-network history.
- **Integration role:** Explains behavior behind station network ordering and auto-connect decisions.
- **Risks:** Networks never connected before are ignored for auto-connect, which can surprise users.
- **Study notes:** Ranking is multi-factor, not RSSI-only.

### `sources/base-system/iwd/doc/basic-service-set.txt`
- **Purpose:** Minimal D-Bus interface for BSS objects.
- **Important symbols/config:** `net.connman.iwd.BasicServiceSet` with readonly `Address`.
- **Dependencies:** Produced via scan/network objects.
- **Integration role:** Low-level per-BSSID identity used by higher APIs (`ExtendedServiceSet`, affinities).
- **Risks:** Very limited fields; consumers need other APIs for richer BSS context.
- **Study notes:** Object-path linkage matters more than property volume here.

### `sources/base-system/iwd/doc/code-coverage-testing.txt`
- **Purpose:** Procedure for gcov-based coverage in IWD.
- **Important symbols/config:** Configure flags `--enable-gcov --disable-optimization`; commands `make check`, optional `tools/test-runner`, `make gcov-report`, `make gcov-clean`.
- **Dependencies:** Build toolchain with gcov support.
- **Integration role:** Validation loop for unit/manual/autotest coverage measurement.
- **Risks:** Coverage from manual runs can be noisy; note typo “coveage” indicates doc polish gap.
- **Study notes:** Distinguish unit-only vs full-system/autotest coverage for interpretation.

### `sources/base-system/iwd/doc/coding-style.txt`
- **Purpose:** Project style rules (Linux kernel style + IWD-specific mandatory/optional conventions).
- **Important symbols/config:** Mandatory rules M1–M18 (spacing, wrapping, enums, logging, etc.), optional O1/O2; recommends `checkpatch.pl`.
- **Dependencies:** Kernel coding-style baseline and ELL logging APIs (`l_error`, `l_warn`, etc.).
- **Integration role:** Contributor quality gate and review baseline.
- **Risks:** Some rules are strict and nonstandard (e.g., no include guards for internal headers); mismatch can cause review churn.
- **Study notes:** M12 (no default for internal enums in switch) is key for compiler-assisted exhaustiveness.

### `sources/base-system/iwd/doc/daemon-api.txt`
- **Purpose:** Experimental daemon-global status/config API.
- **Important symbols/config:** `Daemon.GetInfo()` returns dict with `Version`, `StateDirectory`, `NetworkConfigurationEnabled`.
- **Dependencies:** D-Bus daemon object `/net/connman/iwd`.
- **Integration role:** Feature gating and runtime introspection for clients.
- **Risks:** Dict is extensible; clients must ignore unknown keys and not assume fixed schema.
- **Study notes:** Useful first call for capability/behavior branching.

### `sources/base-system/iwd/doc/device-api.txt`
- **Purpose:** Per-interface device control and mode switching.
- **Important symbols/config:** `Name`, `Address`, `Powered`, `Adapter`, `Mode` (`ad-hoc`, `station`, `ap`).
- **Dependencies:** Adapter capabilities and kernel netdev state.
- **Integration role:** Pivot API that controls which higher interfaces appear/disappear.
- **Risks:** Mode switch dynamically changes interface availability; stale object/interface assumptions are common client bug source.
- **Study notes:** Treat mode changes as topology changes in D-Bus object model.

### `sources/base-system/iwd/doc/device-provisioning-api.txt`
- **Purpose:** Experimental DPP provisioning APIs (URI-based and shared-code/PKEX flows).
- **Important symbols/config:** `DeviceProvisioning` (`StartEnrollee`, `StartConfigurator`, `ConfigureEnrollee`, `Stop`, `Started/Role/URI`); `SharedCodeDeviceProvisioning`; `SharedCodeAgent`.
- **Dependencies:** Station connectivity state (connected/disconnected constraints), DPP support, optional agent for automated shared-code retrieval.
- **Integration role:** Onboarding/provisioning automation for modern Wi-Fi credential bootstrapping.
- **Risks:** Many state-dependent failures (`NotConnected`, `Busy`, `NotSupported`); shared-code flows auto-timeout (2 min); API includes apparent typo namespace inconsistencies in some errors.
- **Study notes:** Shared-code `StartConfigurator(agent_path)` is designed for repeated automated enrollments, but still one enrollee per invocation.

### `sources/base-system/iwd/doc/features.txt`
- **Purpose:** High-level feature inventory for IWD, iwmon, and hwsim behavior.
- **Important symbols/config:** Scheduled scan ownership (`NL80211_ATTR_SOCKET_OWNER`), roaming features (preauth/FT/11k), supported EAP methods, SAE/OWE, AP/AdHoc notes, hwsim radio lifecycle flags/commands.
- **Dependencies:** Kernel/mac80211 capabilities, nl80211/hwsim support, hostapd ecosystem.
- **Integration role:** Capability map connecting protocol features to test/tool expectations.
- **Risks:** Some statements are version/capability dependent; “AP mode does not yet support EAP methods” is critical limitation.
- **Study notes:** Good orientation doc before reading APIs; clarifies many “why” constraints seen elsewhere.

### `sources/base-system/iwd/doc/hostapd.config`
- **Purpose:** Reference hostapd build config used by IWD test flows.
- **Important symbols/config:** Enables wired/nl80211 drivers, broad EAP suite, WPS, RADIUS server, 11r/11n/11ac/11ax, OWE, DPP, SAE, testing options.
- **Dependencies:** hostapd source/build deps (libnl, crypto/TLS libs).
- **Integration role:** Ensures test-runner/interop scenarios have required authenticator capabilities.
- **Risks:** Large feature surface increases build/link dependency burden and potential behavior variance across hostapd versions.
- **Study notes:** Any new test needing hostapd feature should update this file per test-runner docs.

### `sources/base-system/iwd/doc/hotspot.txt`
- **Purpose:** Hotspot 2.0/ANQP provisioning and operational notes.
- **Important symbols/config:** `[Hotspot]` keys `NAIRealmNames` (required) and `HESSID` (optional optimization); `DisableANQP=0` to enable ANQP.
- **Dependencies:** HS2.0-capable APs, kernel/mac80211 remain-on-channel notification support for reliable ANQP.
- **Integration role:** Explains provisioning requirements and scan/ANQP interaction policy.
- **Risks:** ANQP disabled by default here; without ANQP, HS2.0 connections generally need `HESSID`; off-channel contention can delay operations.
- **Study notes:** Useful to explain user-visible connection delays on hotspot networks.

### `sources/base-system/iwd/doc/hwsim-radio-api.txt`
- **Purpose:** Experimental D-Bus API to create/remove simulated radios/interfaces and inject frames.
- **Important symbols/config:** `RadioManager.CreateRadio(dict)` options (`Name`, `P2P`, disable lists, `NoVirtualInterface`); `Radio.Remove`; `Interface.SendFrame`.
- **Dependencies:** `net.connman.hwsim` simulator service and kernel hwsim support.
- **Integration role:** Foundation for synthetic topology creation in automated tests.
- **Risks:** Address semantics can differ between radio base addresses and interface traffic addresses; optional properties may be absent.
- **Study notes:** `NoVirtualInterface` is useful for custom interface orchestration scenarios.

### `sources/base-system/iwd/doc/hwsim-rules-api.txt`
- **Purpose:** Experimental rule engine for simulated wireless medium transformations.
- **Important symbols/config:** `RuleManager.AddRule`; rule match fields (`Source`, `Destination`, `Bidirectional`, `Frequency`), effect fields (`SignalStrength`, `Drop`, `Delay`), ordering via `Priority`.
- **Dependencies:** hwsim rule service and frame pipeline.
- **Integration role:** Deterministic fault/condition injection (loss, latency, RSSI shaping) for tests.
- **Risks:** Priority interactions can produce non-obvious composed effects; `Delay` has minimum 1ms for reliability.
- **Study notes:** Excellent for roaming/threshold tests by dynamically degrading RSSI.

### `sources/base-system/iwd/doc/knownnetwork-api.txt`
- **Purpose:** Persistent known-network object model and controls.
- **Important symbols/config:** `Forget()`; properties `Name`, `Type`, `Hidden`, optional `LastConnectedTime`, readwrite `AutoConnect`.
- **Dependencies:** IWD state directory persisted profiles/history.
- **Integration role:** User policy and lifecycle layer above transient `Network` scan objects.
- **Risks:** `Forget()` disconnects active connection immediately; `AutoConnect=false` can be mistaken for deletion.
- **Study notes:** Hidden network discoverability behavior is tied to existence of known object with `Hidden=true`.

### `sources/base-system/iwd/doc/main.conf`
- **Purpose:** Sample/default daemon config with commented guidance.
- **Important symbols/config:** `[General]` `EnableNetworkConfiguration`, `AddressRandomization`, `RoamThreshold{5G}`; `[Network]` `NameResolvingService`, `EnableIPv6`.
- **Dependencies:** External resolver integration (`systemd-resolved`/`resolvconf`) when network configuration is enabled.
- **Integration role:** Runtime behavior tuning for networking ownership, privacy, roaming.
- **Risks:** Misalignment between daemon config and client expectations (e.g., who does DHCP/DNS) causes hard-to-diagnose connection “success but no network” outcomes.
- **Study notes:** Treat as operational policy file; defaults here imply external network manager in many setups.

### `sources/base-system/iwd/doc/network-api.txt`
- **Purpose:** Per-network connect API and metadata.
- **Important symbols/config:** `Connect()` with rich error set; properties `Name`, `Connected`, `Device`, `Type`, optional `KnownNetwork`, `ExtendedServiceSet`.
- **Dependencies:** Station scans and provisioning/agent availability.
- **Integration role:** Main user action endpoint for connecting to SSID-level network abstraction.
- **Risks:** `Connected` includes “connecting” state (not only established); DHCP-enabled mode can make `Connect()` slow/time out.
- **Study notes:** WEP listed in `Type` but connect note says WEP connect unsupported; client UX should reflect that nuance.

### `sources/base-system/iwd/doc/p2p-api.txt`
- **Purpose:** Experimental P2P device discovery/control API.
- **Important symbols/config:** `GetPeers`, discovery reference counting (`RequestDiscovery`/`ReleaseDiscovery`), signal-level agent registration; properties `Enabled`, `Name`, `AvailableConnections`.
- **Dependencies:** P2P-capable hardware/driver and D-Bus clients coordinating discovery lifecycle.
- **Integration role:** Core P2P device manager for peer enumeration and resource gating.
- **Risks:** Forgetting `ReleaseDiscovery()` keeps adapter busy; only one signal-level agent at a time.
- **Study notes:** `AvailableConnections` is lower-bound semantics, not exact future capacity.

### `sources/base-system/iwd/doc/p2p-peer-api.txt`
- **Purpose:** Experimental per-peer object for P2P connection state and peer identity.
- **Important symbols/config:** `Disconnect()`; properties include `Address`, category/subcategory taxonomy, `Connected`, optional `ConnectedInterface`/`ConnectedIP`.
- **Dependencies:** Created by discovery from `p2p.Device`; connection establishment via `SimpleConfiguration` API.
- **Integration role:** Peer-centric interaction surface for UI and connection teardown.
- **Risks:** Rich device-type taxonomy may include unknowns; apps must not hard-fail on unrecognized categories.
- **Study notes:** Connection control is split: connect via WSC API, disconnect here.

### `sources/base-system/iwd/doc/p2p-service-api.txt`
- **Purpose:** Experimental manager for Wi-Fi Display (WFD) service registration and peer display capabilities.
- **Important symbols/config:** `RegisterDisplayService(a{sv})`, `UnregisterDisplayService`; peer `p2p.Display` properties (`Source`, `Sink`, `Port`, `HasAudio`, `HasUIBC`, `HasContentProtection`).
- **Dependencies:** P2P stack plus app-side WFD session implementation after link creation.
- **Integration role:** Advertise/validate WFD capabilities during P2P setup.
- **Risks:** Registration does not affect existing connections; dual-role conflict handling is strict (connection refusal conditions).
- **Study notes:** IWD handles discovery/validation, but application owns TCP/WFD negotiation/session lifecycle.

### `sources/base-system/iwd/doc/station-api.txt`
- **Purpose:** Primary station-mode API for scan/connectivity operations and signal callbacks.
- **Important symbols/config:** `Scan`, `Disconnect`, `GetOrderedNetworks`, `ConnectHiddenNetwork`, signal-level agent methods; properties `State`, `ConnectedNetwork`, `Scanning`, `ConnectedAccessPoint`, experimental `Affinities`.
- **Dependencies:** Station mode, known/provisioned networks, optional agents.
- **Integration role:** Main client-facing API for Wi-Fi UX and policy feedback.
- **Risks:** `Disconnect()` disables autoconnect for that device; hidden-network flow has many specific errors; only one signal-level agent.
- **Study notes:** `Affinities` can “lock” to current BSS by lowering roam aggressiveness until critical threshold.

### `sources/base-system/iwd/doc/station-debug-api.txt`
- **Purpose:** Experimental non-production debug hooks for forced connect/roam/scan and debug events.
- **Important symbols/config:** `ConnectBssid`, `Roam`, frequency-limited `Scan`, `GetNetworks()` detailed BSS metrics, signal `Event(name, data)`, writable `AutoConnect`.
- **Dependencies:** Internal scan database and debug-capable builds/usage context.
- **Integration role:** Developer diagnostics and deterministic test manipulation.
- **Risks:** Not for production; typo in error namespace (`net.connamn.iwd.Failed`) suggests doc/API stability caveats.
- **Study notes:** `GetNetworks()` is valuable for validating ranking and roam candidate internals.

### `sources/base-system/iwd/doc/station-diagnostic-api.txt`
- **Purpose:** Experimental station diagnostics snapshot.
- **Important symbols/config:** `GetDiagnostics()` returns dict with connection/BSS/security/rate/cipher/timer fields, many optional.
- **Dependencies:** Active station state; driver telemetry availability.
- **Integration role:** Low-level telemetry endpoint complementary to high-level station state.
- **Risks:** Field volatility and optionality make direct UI binding brittle.
- **Study notes:** Includes both instantaneous (`RSSI`) and averaged (`AverageRSSI`) signal quality.

### `sources/base-system/iwd/doc/test-runner.txt`
- **Purpose:** End-to-end guide for IWD automated test infrastructure (UML/QEMU, hwsim, hostapd, Python tests, optional hardware passthrough).
- **Important symbols/config:** Prerequisite matrix; kernel build flow (`ARCH=um`), `hw.conf` schema, `-k/-A/--hw/--shell` CLI, hostapd minimum commit guidance, optional oFono/phonesim setup.
- **Dependencies:** Large toolchain surface: kernel, qemu/uml, dbus, iw, python packages, hostapd, dhcpd/radvd, etc.
- **Integration role:** Canonical execution environment for regression/autotest suites.
- **Risks:** Environment complexity is high; version drift and missing firmware/regulatory DB commonly break runs.
- **Study notes:** `--shell` mode is key for fast interactive diagnosis without rerunning full Python tests.

### `sources/base-system/iwd/doc/wpa-auth.txt`
- **Purpose:** Conceptual/operational walkthrough of WPA/WPA2 auth+association and 4-way handshake internals.
- **Important symbols/config:** PMK/PTK derivation inputs; PTK split (KCK/KEK/TK, plus TKIP MIC keys); message flow checks (replay, nonce, MIC, RSN IE); example nl80211 key-install operations.
- **Dependencies:** 802.11/802.11i protocol semantics, EAPoL-Key handling, kernel key management.
- **Integration role:** Deep protocol reference to interpret connection logic and failures.
- **Risks:** Some wording is historical or broad; implementers must align with current specs and cipher constraints.
- **Study notes:** Strong reference for mapping logs/captures to handshake phase and key state transitions.

### `sources/base-system/iwd/doc/wsc-api.txt`
- **Purpose:** Simple Configuration (WSC/WPS) API for station provisioning and P2P connection trigger.
- **Important symbols/config:** `PushButton`, `GeneratePin`, `StartPin`, `Cancel`; object scope includes station device and P2P peer objects.
- **Dependencies:** WSC-capable peer/AP, device WSC configuration (including possible static PIN behavior).
- **Integration role:** Shared on-object API bridging infrastructure WPS onboarding and P2P setup flows.
- **Risks:** Session overlap and walk timer errors are common operational edge cases; methods are blocking until completion/abort.
- **Study notes:** Behavior depends on hosting object type, so callers must branch by object/interface context.

