# Research: sources/base-system/networkmanager/man/NetworkManager-wait-online.service.xml

Source group: `group-003914-3083a4ffecb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/man/NetworkManager-dispatcher.xml`
- **Purpose:** Man page for the D-Bus-activated dispatcher service that executes admin scripts on NetworkManager lifecycle events.
- **Important symbols/config:** Script roots `/{etc,usr/lib}/NetworkManager/dispatcher.d`; action-specific dirs `pre-up.d`, `pre-down.d`, `no-wait.d`; actions (`up/down`, `vpn-*`, `dhcp*-change`, `dns-change`, `device-add/delete`, etc.); env vars (`NM_DISPATCHER_ACTION`, `CONNECTION_*`, `DEVICE_*`, `IP4_*`, `IP6_*`, `DHCP*_*`, `CONNECTIVITY_STATE`).
- **Dependencies:** NetworkManager D-Bus events, filesystem permissions/ownership rules for executable scripts, runtime files like `/run/NetworkManager/resolv.conf`.
- **Integration role:** Primary extension hook for site-local automation around link/VPN/DNS/connectivity transitions and generic device handlers.
- **Risks:** Blocking behavior for `pre-up`/`pre-down`; queued events may execute after state changed; strict script permission requirements; `device-add/delete` stdout parsing limits (8 KiB/64 lines) can silently drop data; possible reader confusion from hostname arg wording in different paragraphs.
- **Study notes:** Cross-check with real dispatcher scripts (`90-*` style) and `DISPATCH` logging domain behavior in `NetworkManager.conf`.

### `sources/base-system/networkmanager/man/NetworkManager-wait-online.service.xml`
- **Purpose:** Documents how `NetworkManager-wait-online.service` gates `network-online.target`.
- **Important symbols/config:** Startup-complete semantics; dependency on profile/device activation state; relevant settings like `connection.autoconnect-retries`, `ipv4/ipv6.may-fail`, `required-timeout`, `dhcp-timeout`, `ra-timeout`, `connection.wait-*`, `[device*].carrier-wait-timeout`.
- **Dependencies:** systemd target ordering (`After=network-online.target` consumers), NM D-Bus startup status, dispatcher `pre-up` scripts.
- **Integration role:** Boot-time coordination layer for services requiring early network availability.
- **Risks:** Boot delays from bad profile/device config (non-autoconnect bridge/bond ports, long carrier wait, Wi-Fi scan latency); overuse can mask services that should be network-reactive instead.
- **Study notes:** Pair with `nm-online -s` behavior and inspect which local units require `network-online.target`.

### `sources/base-system/networkmanager/man/NetworkManager.conf.xml`
- **Purpose:** Canonical reference for daemon configuration format, precedence, and option semantics.
- **Important symbols/config:** Load order `/usr/lib` -> `/run` -> main conf -> `/etc` shadowing rules -> `/var/lib/NetworkManager/NetworkManager-intern.conf` last; sections (`main`, `keyfile`, `ifupdown`, `logging`, `connection*`, `device*`, `connectivity`, `global-dns*`, `.config`); large set of defaults and deprecations; device/connection match spec grammars.
- **Dependencies:** Runtime D-Bus reload/SIGHUP behavior, DNS backends (`dnsmasq`, `systemd-resolved`, `dnsconfd`), policykit, firewall tools, plugin availability.
- **Integration role:** Central policy surface controlling activation behavior, DNS, logging, connectivity checks, defaults for per-profile properties, and per-device policy.
- **Risks:** Precedence misunderstandings (especially intern.conf overriding user config); deprecated keys still present; DNS mode/`rc-manager` mismatches can break resolver expectations; overly broad `unmanaged-devices` can make recovery hard.
- **Study notes:** Build a precedence matrix for this repo’s target distro; verify any generated snippets that rely on `.config enable=` predicates.

### `sources/base-system/networkmanager/man/NetworkManager.xml`
- **Purpose:** Top-level daemon man page: process role, CLI options, signal behavior, udev interactions, debugging guidance.
- **Important symbols/config:** CLI flags (`--config`, `--plugins`, `--log-level`, `--print-config`, `--configure-and-quit initrd`); udev props (`NM_UNMANAGED`, `ID_NET_MANAGED_BY`, `NM_AUTO_DEFAULT_LINK_LOCAL_ONLY`); signals (`SIGHUP`, `SIGUSR1`, reserved `SIGUSR2`); machine identity files (`/var/lib/NetworkManager/secret_key`, `/etc/machine-id`).
- **Dependencies:** D-Bus, PolicyKit, syslog/journald, udev, connection profiles and plugins.
- **Integration role:** Entry reference tying together config, dispatcher, wait-online, and operational troubleshooting.
- **Risks:** Signal use can have side effects (e.g., DNS plugin restart on SIGHUP); identity-file handling mistakes can impact stable identifiers across clone/restore workflows.
- **Study notes:** Align operational runbooks with the documented difference between config reload vs connection reload.

### `sources/base-system/networkmanager/man/common.ent.in`
- **Purpose:** DocBook entity template for substituting build-time constants into manpage sources/XSL.
- **Important symbols/config:** `NM_VERSION`, path entities (`sysconfdir`, `nmrundir`, `nmstatedir`), default text entities for auth/logging/dhcp/rc-manager/wifi backend, enabled DHCP clients.
- **Dependencies:** Meson `configure_file()` with `data_conf`; referenced by XML and XSL via `common.ent`.
- **Integration role:** Single substitution point ensuring docs reflect build configuration and defaults.
- **Risks:** Missing/misaligned substitutions create inaccurate or broken generated docs.
- **Study notes:** Confirm `data_conf` definitions match package build options for reproducible docs.

### `sources/base-system/networkmanager/man/meson.build`
- **Purpose:** Build/install orchestration for manpages, including generated introspection docs.
- **Important symbols/config:** `mans`, conditional additions (`enable_ovs`, `enable_nm_cloud_setup`), `introspection_mans`, `common_ent_file`, `xsltproc_options`, DocBook XSL URL, generation pipeline for `nm-settings-*`.
- **Dependencies:** Meson features (`enable_introspection`, `enable_docs`, `enable_man`, `enable_ifcfg_rh`), `xsltproc`, Python merge script `tools/generate-docs-nm-settings-docs-merge.py`, metadata XML inputs.
- **Integration role:** Connects static XML/XSL sources to installed man artifacts, with fallback to prebuilt pages when introspection build path unavailable.
- **Risks:** Network URL for DocBook stylesheet can be brittle in restricted builds despite `--nonet`; fallback branch may hide generation drift if prebuilt mans are stale.
- **Study notes:** Verify CI/build env has deterministic DocBook XSL availability and consistent introspection toggles.

### `sources/base-system/networkmanager/man/nm-cloud-setup.xml`
- **Purpose:** Operational manual for auto-configuring cloud VM networking through metadata services.
- **Important symbols/config:** Binary `/usr/libexec/nm-cloud-setup`; env flags `NM_CLOUD_SETUP_{AZURE,EC2,GCP,ALIYUN,OCI}` and `NM_CLOUD_SETUP_LOG`; service/timer/dispatcher interactions; user-data opt-out `org.freedesktop.nm-cloud-setup.skip=yes`.
- **Dependencies:** Active base connectivity to metadata endpoints, NetworkManager runtime reconfiguration (`nmcli device modify`-like), systemd unit/timer.
- **Integration role:** Optional cloud augmentation layer for multi-IP/multi-NIC scenarios not solved by plain DHCP.
- **Risks:** Metadata dependence and provider-specific assumptions; runtime-only (non-persistent) changes can surprise operators; policy-routing rules/tables complexity (30200/30400 family) increases debugging cost.
- **Study notes:** Compare provider logic for route/rule synthesis; validate idempotence and rollback behavior on disconnect/reconnect.

### `sources/base-system/networkmanager/man/nm-initrd-generator.xml`
- **Purpose:** Documents early-boot generator that translates kernel cmdline network options into initrd NM configs.
- **Important symbols/config:** Options for output dirs (`--connections-dir`, `--run-config-dir`, etc.), recognized cmdline keys (`ip`, `rd.route`, `rd.net.*`, `bridge/bond/vlan/team`, `BOOTIF`, etc.), behavioral differences vs dracut network-legacy.
- **Dependencies:** dracut cmdline conventions, initrd NetworkManager instance, sysfs and generated config directories.
- **Integration role:** Bootstraps network in initramfs for root-on-network and similar early networking needs.
- **Risks:** Silent ignore of unrecognized options can hide misconfig; malformed options only emit errors but exit status stays 0 (per docs), which may complicate automation checks.
- **Study notes:** Audit which `rd.net.*` options are actually consumed in target initrd pipelines.

### `sources/base-system/networkmanager/man/nm-online.xml`
- **Purpose:** CLI utility man page for waiting on NM online/startup state.
- **Important symbols/config:** Flags `--wait-for-startup`, `--timeout`, `--exit`, `--quiet`; env `NM_ONLINE_TIMEOUT`; exit codes `0/1/2`.
- **Dependencies:** Running NetworkManager and its reported state machine; used by wait-online service.
- **Integration role:** Thin synchronization probe in scripts/services, especially boot gating.
- **Risks:** “Online” semantics depend on profile settings (`ipv4/ipv6.may-fail`), so callers may over-assume full reachability.
- **Study notes:** Prefer explicit service dependencies or health checks when application-level readiness differs from NM startup-complete.

### `sources/base-system/networkmanager/man/nm-openvswitch.xml`
- **Purpose:** Capability/limitation overview of NetworkManager’s Open vSwitch support.
- **Important symbols/config:** OVSDB-direct model; bridge/port/interface object hierarchy; VLAN via `ovs-port.tag`; bonding via multi-interface ports; known removal limitations when last NM-owned object disappears.
- **Dependencies:** Single OVSDB instance via UNIX socket; `nmcli` OVS connection types; external OVS tooling for advanced use.
- **Integration role:** Documents NM’s bounded OVS integration and expected operator model.
- **Risks:** Users may expect `ovs-vsctl` abstractions not provided; lifecycle edge cases can remove bridge/port objects unexpectedly.
- **Study notes:** For complex OVS deployments, treat NM docs as “basic mode” and defer advanced orchestration to native OVS toolchain.

### `sources/base-system/networkmanager/man/nm-settings-dbus.xsl`
- **Purpose:** XSL template generating `nm-settings-dbus(5)` from structured `nm-setting-docs` input.
- **Important symbols/config:** Templates for `nm-setting-docs`, `setting`, `property`, `description`; generated property anchor IDs `nm-settings-dbus.property.<setting>.<name>`; secret-flag cross-link insertion.
- **Dependencies:** `common.ent` entity values, DocBook output pipeline, upstream metadata XML schema (`nm-setting-docs`).
- **Integration role:** Documentation generation layer for D-Bus property reference.
- **Risks:** Assumes stable input schema attributes (`@name`, `@type`, `@default`); schema drift can degrade generated tables silently.
- **Study notes:** Validate output IDs/anchors against consumers that deep-link into manpage properties.

### `sources/base-system/networkmanager/man/nm-settings-ifcfg-rh.xsl`
- **Purpose:** XSL generator for `nm-settings-ifcfg-rh(5)` mapping NM properties to legacy ifcfg-rh variables.
- **Important symbols/config:** Unsupported-setting filter list; conditional sections for DCB notes and final unsupported summary; `string-emphasize-all` helper to mark `(+)` extensions; secret flag guidance (`_FLAGS` values).
- **Dependencies:** `nm-setting-docs` input with `@variable`, `@default`, `@format`, `@example`, `@values`; DocBook tooling.
- **Integration role:** Bridge documentation between modern NM model and RHEL/Fedora legacy scripts format.
- **Risks:** Hardcoded unsupported list can stale as capabilities change; schema assumptions in attributes may break row rendering.
- **Study notes:** Compare generated unsupported list against actual plugin runtime support/deprecation state.

### `sources/base-system/networkmanager/man/nm-settings-keyfile.xsl`
- **Purpose:** XSL generator for `nm-settings-keyfile(5)` documenting keyfile plugin mapping/format exceptions.
- **Important symbols/config:** Alias explanations (`ethernet`, `wifi`, `wifi-security`); per-setting tables (`Property`, `Keyfile Variable`, `Format`, `Description`); secret-flags numeric semantics (0/1/2/4 bitmask).
- **Dependencies:** `nm-setting-docs` metadata and `common.ent`; DocBook toolchain.
- **Integration role:** Authoritative human-facing mapping for on-disk keyfile profile editing/debugging.
- **Risks:** Manual edits to keyfiles remain error-prone; generated docs depend on metadata completeness for complex list formats.
- **Study notes:** Correlate with actual parser behavior for indexed list keys (`address1`, `route1`, etc.) during round-trip edits.

### `sources/base-system/networkmanager/man/nm-settings-nmcli.xsl`
- **Purpose:** XSL generator for `nm-settings-nmcli(5)` describing property syntax as expected by `nmcli`.
- **Important symbols/config:** Setting/property templates with aliases and optional rename logic (`@rename`); generated anchors `nm-settings-nmcli.property.<setting>.<name>`; inclusion of docbook-rich descriptions when present; flags/values/special-values blocks.
- **Dependencies:** `nm-setting-docs` input schema, `common.ent`, DocBook generation.
- **Integration role:** Core CLI-facing settings reference aligning nmcli UX with underlying profile model.
- **Risks:** Rename/alias logic can produce mismatched docs if metadata is inconsistent; mixed `description` vs `description-docbook` paths require stable content structure.
- **Study notes:** Spot-check generated property names against `nmcli connection modify` acceptance for renamed fields.

