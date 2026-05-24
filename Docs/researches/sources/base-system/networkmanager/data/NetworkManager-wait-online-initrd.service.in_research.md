# Research: sources/base-system/networkmanager/data/NetworkManager-wait-online-initrd.service.in

Source group: `group-003896-6f67fb82e77b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/data/84-nm-drivers.rules`
- Purpose: udev rule to populate `ID_NET_DRIVER` for net devices when udev did not already provide it.
- Important symbols/configuration: guards on `SUBSYSTEM=="net"` and `ACTION=="add|change|move"`; skips when `ENV{ID_NET_DRIVER}` or `DRIVERS` already exists; fallback command runs `ethtool -i $INTERFACE | sed` and writes `%c` into `ENV{ID_NET_DRIVER}`.
- Dependencies: udev rule engine, `/usr/sbin/ethtool`, `/bin/sh`, `/usr/bin/sed`.
- Integration role: enables later NM udev rules (for example unmanaged heuristics) to key off a reliable `ID_NET_DRIVER`.
- Risks: shell-out in udev path can fail/misbehave if tools are missing; parsing depends on `ethtool` output format.
- Study notes: this file is foundational for rule ordering; verify it executes before rules that match `ID_NET_DRIVER`.

### `sources/base-system/networkmanager/data/85-nm-unmanaged.rules`
- Purpose: marks specific interface classes as unmanaged by default (`ENV{NM_UNMANAGED}=1`).
- Important symbols/configuration: matches `vboxnet*`, VMware `00:50:56:*` + `vmnet*`, Parallels `00:1c:42:*` + `vnic*`, `ID_NET_DRIVER=="veth"` except `eth[0-9]*`, and `DEVTYPE=="gadget"`.
- Dependencies: udev properties (`INTERFACE`, `address`, `ID_NET_DRIVER`, `DEVTYPE`); benefits from previous driver-detection rule.
- Integration role: keeps NM away from virtual/container/gadget links that are usually externally orchestrated.
- Risks: name/prefix-based heuristics can false-positive/false-negative in unusual setups; veth exception for `eth*` is a policy tradeoff.
- Study notes: overriding behavior is intended via higher-priority files in `/etc/udev/rules.d`.

### `sources/base-system/networkmanager/data/90-nm-thunderbolt.rules`
- Purpose: handles Thunderbolt networking bring-up and default link-local behavior.
- Important symbols/configuration: on `SUBSYSTEM=="thunderbolt"` + `DEVTYPE=="thunderbolt_xdomain"`, runs `kmod load thunderbolt-net`; on `SUBSYSTEM=="net"` + `ID_NET_DRIVER=="thunderbolt-net"`, sets `NM_AUTO_DEFAULT_LINK_LOCAL_ONLY=1`.
- Dependencies: udev built-in `kmod`, thunderbolt subsystem events, `ID_NET_DRIVER`.
- Integration role: ensures module autoload and constrains auto-default config for Thunderbolt links.
- Risks: module load failures silently affect device readiness; policy assumes link-local-only is desired by default.
- Study notes: typo in comment (“he thunderbolt-net”) is harmless but confirms this is human-maintained policy text.

### `sources/base-system/networkmanager/data/NetworkManager-config-initrd.service.in`
- Purpose: initrd-time generator/configuration stage before NM/udev startup.
- Important symbols/configuration: oneshot service; clears `/run/NetworkManager/system-connections/*`; runs `nm-initrd-generator -- $(cat /proc/cmdline)`; post-step creates `/run/NetworkManager/initrd/neednet` if any connection file exists; applies hostname from `/run/NetworkManager/initrd/hostname`.
- Dependencies: systemd initrd environment, journald socket ordering, `nm-initrd-generator`, kernel cmdline, writable `/run`.
- Integration role: produces transient connection artifacts and gate file used by `NetworkManager-initrd.service`.
- Risks: shell snippets rely on glob/FS state; removing runtime connections is intentional but destructive within initrd scope.
- Study notes: `@libexecdir@` is Meson-substituted at build/install time.

### `sources/base-system/networkmanager/data/NetworkManager-dispatcher.service.in`
- Purpose: runs NM dispatcher daemon that executes network event scripts.
- Important symbols/configuration: `Type=dbus`, `BusName=org.freedesktop.nm_dispatcher`, `ExecStart=@libexecdir@/nm-dispatcher`, `KillMode=process`, optional debug env.
- Dependencies: D-Bus activation/name ownership, dispatcher binary.
- Integration role: provides event hook execution layer separate from core NM process.
- Risks: script ecosystem can introduce latency/side effects; `KillMode=process` allows spawned daemons to outlive dispatcher by design.
- Study notes: logging can be controlled either here or via NM logging domain (`DISPATCHER`).

### `sources/base-system/networkmanager/data/NetworkManager-initrd.service.in`
- Purpose: NM daemon unit for initrd only, started conditionally when early networking is needed.
- Important symbols/configuration: `AssertPathExists=/etc/initrd-release`; `ConditionPathExists=/run/NetworkManager/initrd/neednet`; `Type=dbus` with `BusName=org.freedesktop.NetworkManager`; `Environment=NM_CONFIG_ENABLE_TAG=initrd`; hardening (`ProtectSystem`, `ProtectHome`); `KillMode=process`.
- Dependencies: config-initrd unit, dbus, udev trigger, presence of system-connections.
- Integration role: early-boot networking path separate from regular rootfs NM unit.
- Risks: condition gating may skip initrd networking unexpectedly if marker files are absent; hardening may constrain unusual plugins/scripts.
- Study notes: includes three `ConditionPathExistsGlob` checks to detect connection profiles across `/usr/lib`, `/run`, `/etc`.

### `sources/base-system/networkmanager/data/NetworkManager-ovs.conf`
- Purpose: systemd drop-in to order NM after Open vSwitch.
- Important symbols/configuration: single directive `After=openvswitch.service`.
- Dependencies: only relevant when OVS service exists and `enable_ovs` install path is enabled.
- Integration role: avoids startup race where NM manages OVS-dependent connections before OVS is up.
- Risks: ordering only, no requirement; OVS not starting still leaves NM running.
- Study notes: installed under `NetworkManager.service.d/` by Meson when `enable_ovs` is true.

### `sources/base-system/networkmanager/data/NetworkManager-wait-online-initrd.service.in`
- Purpose: initrd wait-online barrier tied to NM startup completion semantics.
- Important symbols/configuration: oneshot `nm-online -s -q`; `Requires/After=NetworkManager-initrd.service`; `Before=network-online.target`; `ConditionPathExists=/run/NetworkManager/initrd/neednet`; `NM_ONLINE_TIMEOUT=3600`.
- Dependencies: NM initrd service, `nm-online` binary, network-online target users.
- Integration role: blocks dependent initrd stages until NM reports startup settled.
- Risks: very long timeout can hide hangs and extend boot delays significantly.
- Study notes: comments clarify this is not link-up-only; it waits for NM “startup complete” state logic.

### `sources/base-system/networkmanager/data/NetworkManager-wait-online.service.in`
- Purpose: normal-rootfs wait-online service for units needing settled networking.
- Important symbols/configuration: oneshot `nm-online -s -q`; `Requires/After=NetworkManager.service`; `Before=network-online.target`; default `NM_ONLINE_TIMEOUT=60`; `WantedBy=network-online.target`.
- Dependencies: main NM service and `nm-online`.
- Integration role: canonical bridge from NM readiness model to systemd `network-online.target`.
- Risks: misconfigured autoconnect profiles can make this timeout hit and delay boot.
- Study notes: comments explicitly recommend fixing network config instead of just lowering timeout.

### `sources/base-system/networkmanager/data/NetworkManager.service.in`
- Purpose: primary systemd service unit for NetworkManager daemon.
- Important symbols/configuration: D-Bus service (`BusName=org.freedesktop.NetworkManager`), `ExecStart=... --no-daemon`, `Restart=on-failure`, `TimeoutStartSec=600`, `KillMode=process`, `CapabilityBoundingSet=...`, hardening flags, `LimitNOFILE=65536`, install aliases to dispatcher and wait-online via `Also=`.
- Dependencies: dbus, network-pre target ordering, optional distro legacy network service ordering token `@DISTRO_NETWORK_SERVICE@`.
- Integration role: central orchestrator of host networking lifecycle under systemd.
- Risks: broad capability set is security-sensitive; long startup timeout can mask slow-path issues; `KillMode=process` preserves child processes intentionally.
- Study notes: `ExecReload` uses D-Bus `Reload` call instead of signal-based reload.

### `sources/base-system/networkmanager/data/meson.build`
- Purpose: build/install orchestration for `data/` artifacts (units, udev rules, polkit files, firewalld zone, example config).
- Important symbols/configuration: `configure_file` for `*.service.in` and `server.conf.in`; service validation test via `src/tests/check-systemd-unit.sh`; conditional installs via `install_systemdunitdir`, `install_udevdir`, `enable_ovs`, `enable_polkit`, `enable_firewalld_zone`; optional polkit JS rule generation when `polkit_noauth_group != ''`.
- Dependencies: Meson, i18n merge for policy, systemd/udev/polkit/firewalld install dirs and feature toggles.
- Integration role: binds source templates to distro-specific paths and compile-time options.
- Risks: feature-flag combinations can omit expected runtime files; placeholder substitutions must align with packaging environment.
- Study notes: good entry point for mapping which runtime files are optional vs always installed.

### `sources/base-system/networkmanager/data/nm-priv-helper.service.in`
- Purpose: systemd unit for privileged helper used by NM for capability separation.
- Important symbols/configuration: D-Bus service `org.freedesktop.nm_priv_helper`; strict sandbox defaults (`Private*`, `Protect*`, `SystemCallFilter` denies many classes, `NoNewPrivileges=true`); then explicit grants (`CapabilityBoundingSet=CAP_DAC_OVERRIDE`, `RestrictAddressFamilies=AF_UNIX`, `PrivateUsers=no`, `SystemCallFilter=@resources`).
- Dependencies: D-Bus, helper binary, trust boundary with main NM process name owner.
- Integration role: reduces privileges in main daemon by offloading specific elevated operations.
- Risks: security posture depends on both dbus auth checks and service sandbox correctness; override snippets could weaken protections.
- Study notes: unit intentionally contains “restrict then grant” pattern; evaluate final merged systemd properties when auditing.

### `sources/base-system/networkmanager/data/nm-shared.xml`
- Purpose: firewalld zone definition used by NM for connection sharing defaults.
- Important symbols/configuration: zone `target="ACCEPT"` with high-priority `<reject/>` rule (`priority='32767'`), allows `icmp`, `ipv6-icmp`, services `dhcp`, `dns`, `ssh`.
- Dependencies: firewalld zone loader; installed only when `enable_firewalld_zone`.
- Integration role: baseline firewall behavior for NM shared connections without explicit zone.
- Risks: permissiveness/ordering semantics are subtle; allowing `ssh` may be broader than some environments want.
- Study notes: file warns updates may change behavior unless locally overridden.

### `sources/base-system/networkmanager/data/org.freedesktop.NetworkManager.policy.in`
- Purpose: Polkit policy catalog for NM D-Bus actions and defaults.
- Important symbols/configuration: action IDs for toggles (`enable-disable-*`), control (`network-control`, `wifi.scan`), settings modification (`modify.own/system/hostname/global-dns`), checkpoint rollback, etc.; default authorizations include `yes`, `no`, `auth_admin`, `auth_admin_keep`, `auth_self_keep`.
- Dependencies: polkit policy engine and translated metadata via Meson `i18n.merge_file`.
- Integration role: defines baseline authorization model consumed by desktops/CLI clients via polkit prompts.
- Risks: permissive defaults on active local sessions are intentional but security-relevant; downstream overrides can materially change trust model.
- Study notes: this is template input (`.in`) but mostly static content.

### `sources/base-system/networkmanager/data/org.freedesktop.NetworkManager.rules.in`
- Purpose: optional Polkit JavaScript rule to bypass password for a configured group on one action.
- Important symbols/configuration: checks `action.id == "org.freedesktop.NetworkManager.settings.modify.system"`, `subject.isInGroup("@NM_POLKIT_NOAUTH_GROUP@")`, and `subject.local`; returns `polkit.Result.YES`.
- Dependencies: polkit JS rules support; Meson substitution of `@NM_POLKIT_NOAUTH_GROUP@`; only generated when group option is non-empty.
- Integration role: compatibility feature for environments expecting local group-based no-auth system-connection edits.
- Risks: materially reduces authentication requirements; local-console check mitigates but does not remove policy risk.
- Study notes: comments explicitly discourage enabling except backward-compat cases.

### `sources/base-system/networkmanager/data/server.conf.in`
- Purpose: sample config snippet for “traditional UNIX server” behavior.
- Important symbols/configuration: `[main]` with `no-auto-default=*` (disable fallback DHCP/SLAAC auto-config on unmatched ethernet) and `ignore-carrier=*` (allow static activation without carrier).
- Dependencies: NM config parser; effective when placed under `@sysconfdir@/NetworkManager/conf.d`.
- Integration role: documented opt-in profile changing default desktop-oriented autoconfiguration behavior.
- Risks: disabling auto-default can leave interfaces unconfigured unexpectedly; ignore-carrier can activate profiles on disconnected links.
- Study notes: installed as example under docs path, not active by default.

