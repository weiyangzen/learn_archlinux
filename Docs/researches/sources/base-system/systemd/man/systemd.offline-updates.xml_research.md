# Research: sources/base-system/systemd/man/systemd.offline-updates.xml

Source group: `group-008455-a760ef420b07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/systemd.netdev.xml`

- **Purpose:** Reference for `.netdev` files used by `systemd-networkd` to create/manage virtual network devices.
- **Important symbols/configuration:**
  - File discovery/precedence across `/usr/lib`, `/usr/local/lib`, `/run`, `/etc`, plus masking with `/dev/null`.
  - Drop-ins: `foo.netdev.d/*.conf`.
  - Core sections: `[Match]`, `[NetDev]` (`Name=`, `Kind=` mandatory), and many kind-specific sections (`[Bridge]`, `[VLAN]`, `[Tunnel]`, `[WireGuard]`, `[Bond]`, `[VRF]`, etc.).
  - Extensive per-kind mandatory fields (e.g., `VLAN Id=`, `L2TP TunnelId=/PeerTunnelId=`, `HSR Ports=`, `WLAN PhysicalDevice=/Type=`).
- **Dependencies:**
  - Runtime: `systemd-networkd(8)`, `networkctl(1)`, matching `.network` files for many bindings.
  - Platform: kernel support for each netdev kind and related netlink attrs.
  - Cross-doc includes from `systemd.link.xml`, `version-info.xml`, and references to `machine-id`, `networkd.conf`, etc.
- **Integration role:** Central schema/contract for virtual link provisioning in systemd networking; paired with `.network` and `.link` docs for full interface lifecycle.
- **Risks/gotchas:**
  - Existing interface-kind mismatch is not replaced; can silently keep wrong device.
  - Some attributes are immutable post-creation (e.g., VLAN ID), requiring deletion + reload/restart.
  - Section/key applicability is strict by `Kind=`; invalid combos get ignored or fail.
  - Security-sensitive keys (WireGuard/MACsec keys) require file permission hygiene.
- **Study notes:** Focus first on precedence rules, mandatory fields per kind, and `.netdev`↔`.network` coupling (`Independent=` semantics appear in multiple tunnel-like kinds).

---

## `sources/base-system/systemd/man/systemd.nspawn.xml`

- **Purpose:** Defines `.nspawn` container settings files for persistent `systemd-nspawn` runtime configuration.
- **Important symbols/configuration:**
  - Search paths: `/etc/systemd/nspawn/`, `/run/systemd/nspawn/`, and alongside image/root dir.
  - Trust model: full effect in `/etc`/`/run`; untrusted colocated files have privileged options ignored.
  - Main sections:
    - `[Exec]`: `Boot=`, `ProcessTwo=`, `Parameters=`, capability knobs, user namespace controls, syscall/address-family filters, rlimits.
    - `[Files]`: read-only/volatile modes, bind/overlay/tmpfs/inaccessible, UID/GID ownership remap behavior.
    - `[Network]`: private netns, veth/bridge/zone/interface/macvlan/ipvlan/port forwarding.
- **Dependencies:**
  - Primary: `systemd-nspawn(1)`.
  - Related: `capabilities(7)`, `ip-netns(8)`, `systemd-nsresourced.service(8)`, various systemd unit docs.
- **Integration role:** Declarative alternative to long `systemd-nspawn` CLI invocations; consumed by `systemd-nspawn@.service` workflows.
- **Risks/gotchas:**
  - Conflicts: `Boot=` vs `ProcessTwo=`.
  - Namespace/network options are mutually exclusive in places (e.g., `NamespacePath=` vs other network options).
  - Privileged options are silently constrained by file location trust.
  - Capability/ambient-capability sets can weaken isolation if over-broad.
- **Study notes:** Build a matrix of “privileged” vs “always allowed” options and map each key to its CLI equivalent for operational debugging.

---

## `sources/base-system/systemd/man/systemd.offline-updates.xml`

- **Purpose:** Specifies the systemd design pattern for safe offline OS/package updates via `system-update.target`.
- **Important symbols/configuration:**
  - Trigger symlink: `/system-update` or `/etc/system-update` → update payload dir.
  - Boot redirection: `systemd-system-update-generator` repoints `default.target` to `system-update.target` for that boot.
  - Update service guidance: verify symlink ownership, perform update, always reboot, optionally snapshot/rollback.
  - Recommended unit directives include `DefaultDependencies=no`, ordering around `sysinit.target`, and `FailureAction=reboot`.
- **Dependencies:**
  - `systemd-system-update-generator(8)`, `system-update.target`, package-manager integration.
- **Integration role:** Coordination contract between package managers and early-boot systemd orchestration for conflict-free updates.
- **Risks/gotchas:**
  - Multiple update services may start; only symlink-owner service must act.
  - Not removing symlink early can cause reboot loops.
  - Parallel update execution is explicitly unsafe.
- **Study notes:** Treat this as a protocol: symlink ownership check + single-writer update service + guaranteed reboot path.

---

## `sources/base-system/systemd/man/systemd.path.xml`

- **Purpose:** Reference for `.path` units (path-based activation of units, typically services).
- **Important symbols/configuration:**
  - `[Path]` watch directives: `PathExists=`, `PathExistsGlob=`, `PathChanged=`, `PathModified=`, `DirectoryNotEmpty=`.
  - Target unit override: `Unit=`.
  - Directory prep: `MakeDirectory=`, `DirectoryMode=`.
  - Trigger throttling: `TriggerLimitIntervalSec=`, `TriggerLimitBurst=`.
- **Dependencies:**
  - `inotify(7)` backend; common unit semantics in `systemd.unit(5)`.
  - Implicit deps on underlying mount units and `Before=` activated unit.
- **Integration role:** Event bridge from filesystem changes to service activation.
- **Risks/gotchas:**
  - Inotify limitations: unreliable for remote/NFS-origin changes.
  - Hidden files generally ignored.
  - Busy loops possible when triggered service exits quickly; mitigated by trigger/start rate limits.
- **Study notes:** Distinguish `PathChanged=` (close-after-write) vs `PathModified=` (write-level sensitivity); tune both path trigger limits and service start limits together.

---

## `sources/base-system/systemd/man/systemd.pcrlock.xml`

- **Purpose:** Defines `*.pcrlock` and drop-in format for expected TPM2 PCR measurement prediction used by `systemd-pcrlock`.
- **Important symbols/configuration:**
  - JSON array format: subset of CEL-JSON; some fields ignored (`recnum`, `content`, `content_type`).
  - Search/merge locations across `/etc`, `/run`, `/var/lib`, `/usr/local/lib`, `/usr/lib`.
  - Ordering semantics: global lexicographic filename order; convention `NNN-component.pcrlock`.
  - Variant mechanism: `*.pcrlock.d/*.pcrlock` for alternative component measurements.
  - Enumerates well-known component files (`240-...` through `990-...`) and associated PCR phases.
- **Dependencies:**
  - `systemd-pcrlock(8)` and TPM measurement services (`systemd-pcrphase*`, `systemd-pcrmachine`, `systemd-pcrfs-root`).
  - TCG CEL-JSON conceptual format.
- **Integration role:** Policy/input layer for constructing TPM PCR lock expectations over boot chains and variants.
- **Risks/gotchas:**
  - Incorrect filename ordering can invalidate expected boot measurement sequence.
  - Missing variant coverage (e.g., kernel updates) can break unlock/attestation policies.
- **Study notes:** Model this as an ordered measurement DAG flattened by filename sort; verify coverage of every boot variant in production fleets.

---

## `sources/base-system/systemd/man/systemd.preset.xml`

- **Purpose:** Defines preset policy files controlling default enable/disable/ignore behavior for units via `systemctl preset`.
- **Important symbols/configuration:**
  - Locations for system/user/initrd preset scopes under `/etc`, `/run`, `/usr/local/lib`, `/usr/lib`.
  - Directive grammar: `enable`, `disable`, `ignore` + unit pattern; template `enable` may list instances.
  - Matching rule: first matching line wins.
  - Ordering/override: lexicographic file order globally; same-name override by directory priority (`/etc` > `/run` > `/usr*`).
  - First-boot behavior applies preset policy automatically.
- **Dependencies:**
  - `systemctl(1)`, `systemd(1)`, unit alias rules in `systemd.unit(5)`.
- **Integration role:** Separates packaging enablement mechanism from distribution/spin/site policy.
- **Risks/gotchas:**
  - “No preset files” defaults to enabling installed-by-default units; may surprise hardened environments.
  - Alias names should not be used in presets (must target real unit files).
  - Lexicographic precedence can invert intent if numbering is inconsistent.
- **Study notes:** For audits, always reconstruct effective policy by concatenating all preset files in resolved lexical order, then applying first-match resolution per unit.

