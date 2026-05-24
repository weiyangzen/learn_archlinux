# Research: sources/virtualization-containers/libvirt/docs/manpages/virt-qemu-sev-validate.rst

Source group: `group-029555-604eb18e4393`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/docs/manpages/index.rst`
- **Purpose:** Top-level manpage index grouping libvirt daemons/tools/keycode docs.
- **Important symbols/config:** Category split (`Common Daemons`, `Modular Driver daemons`, `Tools`, `Key codes`); links map `.rst` outputs to generated `.html`.
- **Dependencies:** Depends on all listed manpages existing/building.
- **Integration role:** Navigation hub for docs site/manpage HTML.
- **Risks:** Drift with `meson.build` can produce broken links or missing entries.
- **Study notes:** Treat as canonical taxonomy of libvirt CLI + daemon surface.

## `sources/virtualization-containers/libvirt/docs/manpages/libvirt-guests.rst`
- **Purpose:** Host lifecycle helper to suspend/shutdown guests at host stop and restore/start at boot.
- **Important symbols/config:** `URIS`, `ON_BOOT`, `START_DELAY`, `ON_SHUTDOWN`, `PARALLEL_SHUTDOWN`, `SHUTDOWN_TIMEOUT`, `BYPASS_CACHE`, `SYNC_TIME`, `PERSISTENT_ONLY`.
- **Dependencies:** systemd unit (`libvirt-guests.service`), `virsh`, libvirt daemons.
- **Integration role:** Bridges host init/shutdown with guest state management.
- **Risks:** `ON_SHUTDOWN=shutdown` + poor timeout may hang/kill workflows; transient vs persistent behavior can surprise operators.
- **Study notes:** Cross-check with `libvirtd` socket/service ordering notes.

## `sources/virtualization-containers/libvirt/docs/manpages/libvirtd.rst`
- **Purpose:** Monolithic libvirt management daemon reference.
- **Important symbols/config:** CLI flags (`--listen`, `--timeout`, etc.); socket activation vs traditional mode; config paths (`libvirtd.conf`, `qemu.conf`, `lxc.conf`, `libxl.conf`); TLS cert/key files.
- **Dependencies:** systemd sockets/services, TLS PKI files, driver-specific configs.
- **Integration role:** Legacy central daemon; still relevant for compatibility and deployments not fully modularized.
- **Risks:** Misusing `--listen` with socket activation; undefined XML guests lost across restart.
- **Study notes:** Key migration context: monolithic `libvirtd` vs modular daemons + `virtproxyd`.

## `sources/virtualization-containers/libvirt/docs/manpages/meson.build`
- **Purpose:** Build/install pipeline for manpages and HTML docs.
- **Important symbols/config:** `docs_man_files` manifest; feature gates (`conf.has('WITH_*')`); generated keycode/keyname docs via `custom_target`; RST templating via `configure_file`; conversions `rst2man`, `rst2html5`, XSLT pass (`xsltproc`).
- **Dependencies:** Meson, doc toolchain binaries, `keymap_gen_prog`, build-time feature flags.
- **Integration role:** Single source controlling which manpages ship and how placeholders (`@SYSCONFDIR@`, etc.) resolve.
- **Risks:** Manifest/index mismatch; conditional install can hide docs unexpectedly; XSLT block must stay synced with `docs/meson.build`.
- **Study notes:** This file is the real “truth” of doc publication, not just `.rst` presence.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-admin.rst`
- **Purpose:** Runtime daemon administration CLI (server/client limits, logging, threadpools, connections).
- **Important symbols/config:** Commands like `server-threadpool-set`, `server-clients-set`, `client-list`, `daemon-shutdown`; env vars (`VIRT_ADMIN_DEBUG`, `LIBVIRT_ADMIN_DEFAULT_URI`, etc.).
- **Dependencies:** Admin socket access to `libvirtd` or modular daemons; root for `/system` URIs.
- **Integration role:** Operational control plane for daemon internals without restart.
- **Risks:** Incorrect runtime tuning can throttle or destabilize service; typo risk (`daemon-log-outouts` appears as doc typo).
- **Study notes:** Distinguish from `virsh`: `virt-admin` is daemon-centric, not VM lifecycle-centric.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-host-validate.rst`
- **Purpose:** Validate host readiness for hypervisor drivers (`qemu`, `lxc`, `bhyve`).
- **Important symbols/config:** Optional HV type arg; `--quiet`; exit status semantics.
- **Dependencies:** Host kernel/cgroup/device/network state checks (implementation-side).
- **Integration role:** Preflight tool for deployments and CI diagnostics.
- **Risks:** Passing checks does not guarantee workload-specific compatibility.
- **Study notes:** Useful baseline before debugging guest launch failures.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-login-shell.rst`
- **Purpose:** setuid tool for entering per-user LXC containers.
- **Important symbols/config:** `/etc/libvirt/virt-login-shell.conf` options: `shell`, `auto_shell`, `allowed_users`; `-c` command execution mode.
- **Dependencies:** libvirt LXC stack, user/container naming convention, config allowlist.
- **Integration role:** User shell access path into managed containers.
- **Risks:** setuid + shell auto-detection pitfalls; recursion risk if host/container `/etc` shared.
- **Study notes:** Security posture depends heavily on strict `allowed_users` and container isolation.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-pki-query-dn.rst`
- **Purpose:** Extract cert DN from PEM for libvirt TLS allowlist use.
- **Important symbols/config:** Input `FILE`; output intended for `tls_allowed_dn_list` in `libvirtd.conf`.
- **Dependencies:** PEM certificate parsing.
- **Integration role:** PKI admin helper for remote access hardening.
- **Risks:** Wrong cert/file leads to broken auth policy entries.
- **Study notes:** Pair with `virt-pki-validate` during TLS setup.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-pki-validate.rst`
- **Purpose:** Validate CA/server/client PKI files for libvirt TLS.
- **Important symbols/config:** Modes `trust|server|client`; root recommended.
- **Dependencies:** Expected libvirt PKI file layout/permissions.
- **Integration role:** TLS sanity checker for both server and client endpoints.
- **Risks:** Validation scope is file presence/config, not full trust-chain policy quality.
- **Study notes:** Good automated gate after certificate rotation.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-qemu-qmp-proxy.rst`
- **Purpose:** Expose a UNIX-socket QMP proxy for a libvirt-managed QEMU guest.
- **Important symbols/config:** `DOMAIN`, `QMP-SOCKET-PATH`, `--connect`, `--verbose`; explicit taint warning.
- **Dependencies:** Running QEMU domain managed by libvirt; QMP protocol clients.
- **Integration role:** Interop bridge for tooling expecting direct QMP.
- **Risks:** State-changing QMP commands can desynchronize libvirt driver and risk corruption.
- **Study notes:** Operationally safest for read-only/inspection commands.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-qemu-run.rst`
- **Purpose:** Run standalone QEMU from libvirt XML using embedded driver, outside `libvirtd`.
- **Important symbols/config:** `GUEST-XML-FILE`, optional `--root`, `--secret`, `--verbose`.
- **Dependencies:** QEMU driver internals; XML compatibility; secret definitions.
- **Integration role:** Isolated/test execution mode decoupled from daemon-managed inventory.
- **Risks:** Ctrl-C causes immediate VM termination; experimental interface subject to change.
- **Study notes:** Useful for reproducible test harnesses where daemon state should stay untouched.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-qemu-sev-validate.rst`
- **Purpose:** Validate AMD SEV/SEV-ES launch measurement and optionally inject secrets.
- **Important symbols/config:** Extensive option families (guest state/config, libvirt connect/insecure, secret injection); explicit exit codes `1..6`; secure vs insecure trust model.
- **Dependencies:** SEV platform data, firmware/kernel artifacts, TIK/TEK materials, optional libvirt domain metadata.
- **Integration role:** Guest-owner attestation workflow, not host-operator convenience only.
- **Risks:** Local-host attestation untrusted unless `--insecure` for testing; many mismatch vectors (policy, firmware, keys, VMSA, CPU count).
- **Study notes:** “Common mistakes checklist” is critical operational knowledge; treat this as security-sensitive procedure doc.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-sanlock-cleanup.rst`
- **Purpose:** Remove stale sanlock resource lease files.
- **Important symbols/config:** No major options; simple cleanup command.
- **Dependencies:** sanlock lock-manager plugin artifacts.
- **Integration role:** Storage hygiene/space reclamation for lock leases.
- **Risks:** Must correctly identify “stale” resources; accidental cleanup logic bugs could impact locking guarantees.
- **Study notes:** Best understood alongside libvirt locking model docs.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-ssh-helper.rst`
- **Purpose:** Internal socket proxy helper for remote libvirt-over-SSH connections.
- **Important symbols/config:** `URI`, `--readonly`.
- **Dependencies:** Called by higher-level libvirt tooling, not intended for direct use.
- **Integration role:** Transport glue for remote client sessions.
- **Risks:** User-facing misuse; security depends on surrounding SSH/auth setup.
- **Study notes:** Documented mainly for completeness and packaging visibility.

## `sources/virtualization-containers/libvirt/docs/manpages/virt-xml-validate.rst`
- **Purpose:** Validate libvirt XML against named/inferred schemas.
- **Important symbols/config:** Schema names (`domain`, `network`, `storagevol`, `secret`, etc.); root-element inference.
- **Dependencies:** Installed libvirt schema definitions.
- **Integration role:** CI/lint gate for XML-based infrastructure definitions.
- **Risks:** Passing schema validation does not guarantee runtime semantic validity.
- **Study notes:** Broad schema inventory is useful map of libvirt object model.

## `sources/virtualization-containers/libvirt/docs/manpages/virtbhyved.rst`
- **Purpose:** Modular daemon for bhyve VM management.
- **Important symbols/config:** Standard daemon flags; config `virtbhyved.conf`; sockets `virtbhyved-*`.
- **Dependencies:** bhyve driver support; `virtproxyd` for remote/legacy clients.
- **Integration role:** Driver-scoped replacement for `libvirtd` bhyve functions.
- **Risks:** Restart generally safe but not ideal with active guests.
- **Study notes:** Pattern baseline for modular daemon docs.

## `sources/virtualization-containers/libvirt/docs/manpages/virtinterfaced.rst`
- **Purpose:** Modular daemon for host interface management.
- **Important symbols/config:** `virtinterfaced.conf`; socket activation vs traditional modes.
- **Dependencies:** interface driver feature; systemd on socket-activated hosts.
- **Integration role:** Isolates host NIC management APIs from monolith.
- **Risks:** Socket activation can make socket-related config options ineffective, causing operator confusion.
- **Study notes:** Same template as other modular daemon manpages.

## `sources/virtualization-containers/libvirt/docs/manpages/virtlockd.rst`
- **Purpose:** Central lock manager daemon for VM resources (disks, etc.).
- **Important symbols/config:** `SIGUSR1` re-exec for live upgrade; timeout semantics include “no active client or lock”.
- **Dependencies:** Called by `libvirtd`/drivers; lock manager plugin ecosystem.
- **Integration role:** Preserves lock continuity across `libvirtd` restarts.
- **Risks:** Lock service failure can block VM lifecycle ops; upgrade/reexec path is operationally critical.
- **Study notes:** Key reliability primitive in HA/storage-coordination scenarios.

## `sources/virtualization-containers/libvirt/docs/manpages/virtlogd.rst`
- **Purpose:** Central console log manager daemon.
- **Important symbols/config:** `SIGUSR1` re-exec; timeout on no active console logs.
- **Dependencies:** Invoked by daemon stack, not direct client usage.
- **Integration role:** Log continuity across main daemon restarts.
- **Risks:** Misconfiguration may lose expected console logging visibility.
- **Study notes:** Architectural twin of `virtlockd`, but for logs instead of locks.

## `sources/virtualization-containers/libvirt/docs/manpages/virtlxcd.rst`
- **Purpose:** Modular daemon for LXC container management.
- **Important symbols/config:** Requires root; reads `virtlxcd.conf` and `lxc.conf`; manages domain-aware timeout.
- **Dependencies:** LXC driver, systemd mode differences, `virtproxyd` for remote compatibility.
- **Integration role:** Splits container driver logic from monolithic daemon.
- **Risks:** Root requirement is strict; restart caution with active containers.
- **Study notes:** Includes driver-specific secondary config unlike many modular daemons.

## `sources/virtualization-containers/libvirt/docs/manpages/virtnetworkd.rst`
- **Purpose:** Modular daemon for virtual network management.
- **Important symbols/config:** `virtnetworkd.conf`; socket activation/traditional sections.
- **Dependencies:** network driver support, systemd socket units.
- **Integration role:** Dedicated network control component in modular architecture.
- **Risks:** Runtime restarts may still have side effects despite stated non-interruption.
- **Study notes:** Similar surface to `virtnwfilterd` but for virtual networks vs filters.

## `sources/virtualization-containers/libvirt/docs/manpages/virtnodedevd.rst`
- **Purpose:** Modular daemon for host device (nodedev) management.
- **Important symbols/config:** `virtnodedevd.conf`; standard daemon/socket paths.
- **Dependencies:** node device backend support.
- **Integration role:** Encapsulates host device enumeration/management APIs.
- **Risks:** Device hotplug state races around restart/reload likely implementation concern.
- **Study notes:** Pair with nodedev schema/tools for complete picture.

## `sources/virtualization-containers/libvirt/docs/manpages/virtnwfilterd.rst`
- **Purpose:** Modular daemon for network filter management.
- **Important symbols/config:** `virtnwfilterd.conf`; standard startup mode split.
- **Dependencies:** nwfilter feature support.
- **Integration role:** Separates firewall/filter rule management from core VM daemon.
- **Risks:** Mismanaged filter state can affect guest connectivity/security posture.
- **Study notes:** Closely coupled operationally with `virtnetworkd`.

## `sources/virtualization-containers/libvirt/docs/manpages/virtproxyd.rst`
- **Purpose:** Proxy daemon for legacy `libvirtd` socket compatibility and optional remote TCP/TLS ingress.
- **Important symbols/config:** Forwards RPC/events to modular daemons; socket activation units `virtproxyd-tls.socket` / `virtproxyd-tcp.socket`; explicit plain TCP insecurity warning.
- **Dependencies:** modular daemons backend, optional PKI files for TLS.
- **Integration role:** Compatibility and remote access front door in modular deployments.
- **Risks:** Enabling plain TCP is insecure; proxy restart requires client reconnect handling.
- **Study notes:** Critical migration bridge from monolithic endpoint expectations.

## `sources/virtualization-containers/libvirt/docs/manpages/virtqemud.rst`
- **Purpose:** Modular daemon for QEMU VM management.
- **Important symbols/config:** `virtqemud.conf` + `qemu.conf`; domain-aware timeout; UNIX sockets only locally.
- **Dependencies:** QEMU driver support, `virtproxyd` for remote compatibility.
- **Integration role:** Core VM management daemon in modular architecture.
- **Risks:** Config split (`virtqemud.conf` vs `qemu.conf`) can be misunderstood.
- **Study notes:** Central daemon for most libvirt VM workflows on Linux/QEMU stacks.

## `sources/virtualization-containers/libvirt/docs/manpages/virtsecretd.rst`
- **Purpose:** Modular daemon for secret data management.
- **Important symbols/config:** timeout considers “ephemeral secrets”; config `virtsecretd.conf`.
- **Dependencies:** secret driver feature.
- **Integration role:** Isolates secret lifecycle APIs from VM/network/storage daemons.
- **Risks:** Secret exposure risk if file/socket permissions are wrong.
- **Study notes:** Important when using encrypted storage or credential-bearing configs.

## `sources/virtualization-containers/libvirt/docs/manpages/virtstoraged.rst`
- **Purpose:** Modular daemon for storage pool/volume management.
- **Important symbols/config:** `virtstoraged.conf`; standard sockets and modes.
- **Dependencies:** storage driver support and backend tooling.
- **Integration role:** Dedicated storage control plane in modular libvirt.
- **Risks:** Storage operations are high impact; restart/reload timing can affect orchestration.
- **Study notes:** Combine with storage XML schemas and `virsh pool/vol` commands for full model.

## `sources/virtualization-containers/libvirt/docs/manpages/virtvboxd.rst`
- **Purpose:** Modular daemon for VirtualBox VM management.
- **Important symbols/config:** `virtvboxd.conf`; standard daemon options/sockets.
- **Dependencies:** VirtualBox driver feature (`WITH_VBOX` in build manifest).
- **Integration role:** Driver-specific endpoint under modular daemon pattern.
- **Risks:** Fewer deployments likely means less field coverage; verify feature maturity in target distro.
- **Study notes:** Good example of optional-driver docs gated by build config.

## `sources/virtualization-containers/libvirt/docs/manpages/virtvzd.rst`
- **Purpose:** Modular daemon for Virtuozzo/OpenVZ management.
- **Important symbols/config:** `virtvzd.conf`; standard startup/timeout semantics.
- **Dependencies:** VZ/OpenVZ driver support (`WITH_VZ`).
- **Integration role:** Driver-specific backend in modular architecture.
- **Risks:** Platform-specific assumptions; mismatch between Virtuozzo/OpenVZ naming may confuse operators.
- **Study notes:** Cross-reference with `drvopenvz` link in SEE ALSO.

## `sources/virtualization-containers/libvirt/docs/manpages/virtxend.rst`
- **Purpose:** Modular daemon for Xen management.
- **Important symbols/config:** Requires root; reads `virtxend.conf` + `libxl.conf`; domain-aware timeout.
- **Dependencies:** libxl/Xen driver support (`WITH_LIBXL`), `virtproxyd` for remote path.
- **Integration role:** Xen-focused replacement of monolithic Xen portions.
- **Risks:** Root-only operation and dual-config files can increase misconfiguration risk.
- **Study notes:** Mirrors `virtlxcd`/`virtqemud` pattern where driver-specific secondary config exists.

