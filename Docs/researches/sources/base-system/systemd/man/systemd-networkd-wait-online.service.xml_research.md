# Research: sources/base-system/systemd/man/systemd-networkd-wait-online.service.xml

Source group: `group-008449-bb6384cc5334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/systemd-journal-remote.service.xml`
- Purpose: Documents `systemd-journal-remote` and socket-activated service for receiving Journal Export Format streams over raw/HTTP/HTTPS and writing journal files.
- Important symbols/configuration: active sources (`SOURCES`, `--url=`, `--getter=`), passive sources (`--listen-raw/http/https`, `$LISTEN_FDS`), TLS options (`--key=`, `--cert=`, `--trust=`, `--gnutls-log=`), sink control (`--output=`, `--split-mode`, `--compress`, `--seal`, size limits).
- Dependencies/integration: tightly coupled with `systemd-journal-remote.socket`, `journal-remote.conf`, `systemd-journal-gatewayd`; uses socket activation conventions.
- Risks: disabling trust (`--trust=all`) weakens security; active mode requires explicit output filename and limited split behavior; mixed multi-stream interleaving can complicate forensic ordering.
- Study notes: default listen port is `19532`; default output root is `/var/log/journal/remote/`; only `POST /upload` with `application/vnd.fdo.journal` is accepted for HTTP(S).

### `sources/base-system/systemd/man/systemd-journal-upload.service.xml`
- Purpose: Documents uploader that streams local journal entries to a remote HTTP(S) endpoint.
- Important symbols/configuration: mandatory destination (`--url=` or `URL=` in `journal-upload.conf`), journal selection filters (`--system`, `--user`, `--merge`, `--namespace=`, `--directory=`, `--file=`, cursor options), resumable state (`--save-state`), TLS controls (`--key=`, `--cert=`, `--trust=`).
- Dependencies/integration: pairs with `systemd-journal-remote`; behavior mirrors many `journalctl` selectors; uses `journal-upload.conf`.
- Risks: `--trust=-/all` disables certificate verification; disabling client cert checks via `--key=-`/`--cert=-` reduces mutual auth; incorrect cursor/state handling may skip or duplicate uploads.
- Study notes: defaults to HTTPS and port `19532`; long example explains PKI bootstrap with OpenSSL.

### `sources/base-system/systemd/man/systemd-journald.service.xml`
- Purpose: Core logging daemon man page covering data sources, storage modes, namespaces, signals, access control, and files.
- Important symbols/configuration: sources include kmsg/syslog/native API/stdout-stderr/audit; storage via `Storage=` (`/run/log/journal` vs `/var/log/journal`), namespace model via `systemd-journald@.service` and `LogNamespace=`, signals (`SIGUSR1`, `SIGUSR2`, `SIGRTMIN+1`, `SIGHUP`), kernel cmdline overrides for forwarding/levels.
- Dependencies/integration: central dependency for virtually all units; integrates with `journalctl`, `sd-journal`, `systemd.exec`, ACL/group model (`systemd-journal`).
- Risks: stopping (not restarting) journald breaks stream FDs and yields `EPIPE`; namespace isolation can hide logs unintentionally; mis-set forwarding/level options can lose observability.
- Study notes: boot starts volatile then flushes to persistent via `systemd-journal-flush.service`; per-user journal ACL behavior is explicitly documented.

### `sources/base-system/systemd/man/systemd-keyutil.xml`
- Purpose: Utility for private key/certificate validation and transformations (public cert/key extraction, PKCS#7 generation).
- Important symbols/configuration: commands `validate`, `extract-public`, `extract-certificate`, `pkcs7`; source selectors `--private-key-source=`, `--certificate-source=` with file/provider/engine style inputs; PKCS#7 inputs `--signature`, `--content`, `--hash-algorithm`, `--output`.
- Dependencies/integration: built around OpenSSL/provider ecosystems; related to `systemd-sbsign` and `systemd-measure`.
- Risks: URI/provider semantics are subtle; wrong hash algorithm mismatches signatures; PIN caching side effects (kernel keyring lifetime/type env vars) impact security posture.
- Study notes: useful bridge when keys/certs live on hardware tokens and need exported artifacts.

### `sources/base-system/systemd/man/systemd-localed.service.xml`
- Purpose: D-Bus activated locale/keymap management daemon.
- Important symbols/configuration: exposes locale, console keymap, and X11 keymap changes; client is `localectl`.
- Dependencies/integration: API docs via `org.freedesktop.locale1` and logging control API; auto-activates and exits when idle.
- Risks: changes are system-wide; API permissioning/polkit policy (implied) is operationally important.
- Study notes: concise service-manpage mostly defers to D-Bus interface and config file manpages.

### `sources/base-system/systemd/man/systemd-logind.service.xml`
- Purpose: Login/session manager for users, seats, power actions, inhibitors, and runtime user services.
- Important symbols/configuration: per-user slice/session scopes, `user@.service` spawning, session ID behavior, shutdown/sleep inhibitor handling, key handling, scheduled shutdown, Varlink shutdown API (`io.systemd.Shutdown`), `SIGHUP` reload.
- Dependencies/integration: session registration via `pam_systemd`; policy via polkit; APIs via `org.freedesktop.login1`, `sd-login`, Varlink endpoint.
- Risks: inhibitor bypass (`skipInhibitors`) is powerful; misconfiguration affects suspend/power behavior and multi-seat access control.
- Study notes: service spans authentication/session lifecycle and power-control control plane.

### `sources/base-system/systemd/man/systemd-loop@.service.xml`
- Purpose: Template unit to attach disk image paths as loop devices.
- Important symbols/configuration: escaped instance path; recommends `systemd-escape --path`; executes `systemd-dissect --attach --quiet --loop-ref-auto`.
- Dependencies/integration: plugs into boot-time unit activation and image tooling (`systemd-dissect`, `systemd-import-generator`).
- Risks: incorrect escaping or wrong image path causes failed unit instantiation.
- Study notes: thin wrapper service; behavior delegated to `systemd-dissect`.

### `sources/base-system/systemd/man/systemd-machine-id-commit.service.xml`
- Purpose: Early-boot service that persists a transient `/etc/machine-id` mounted from tmpfs to disk.
- Important symbols/configuration: runs after `local-fs.target`, calls `systemd-machine-id-setup --commit`.
- Dependencies/integration: relies on writable `/etc`; linked to transient-machine-id boot flow.
- Risks: if commit path fails on mutable/immutable boundary, identity persistence may remain transient.
- Study notes: designed for read-only `/etc` boots that become writable later.

### `sources/base-system/systemd/man/systemd-machine-id-setup.xml`
- Purpose: Initializes or commits machine ID.
- Important symbols/configuration: initialization precedence (`/run/machine-id` → D-Bus ID → credential `system.machine_id` → VM/container UUID → random), options `--root`, `--image`, `--commit`, `--print`.
- Dependencies/integration: used by installers and `systemd-machine-id-commit.service`; ties into `machine-id(5)` and `systemd-firstboot`.
- Risks: uniqueness depends on source quality (notably VM/container UUID inputs); chroot/`--root` changes source-selection behavior.
- Study notes: `--commit` is a no-op unless `/etc/machine-id` is a transient mount and `/etc` is writable.

### `sources/base-system/systemd/man/systemd-machined.service.xml`
- Purpose: Registry and management surface for OS containers and VMs (not app sandboxes).
- Important symbols/configuration: machine registration/introspection, D-Bus + Varlink + C API (`sd-login`), optional SSH/address extensions in Varlink.
- Dependencies/integration: enables `-M` operations across many systemd tools, `machinectl`, `nss-mymachines`, container manager integration docs.
- Risks: conceptual misuse for sandbox containers; stale/misregistered machines affect visibility and remote operations.
- Study notes: key integration hub for “machine-aware” tooling across process lists, bus access, and name resolution.

### `sources/base-system/systemd/man/systemd-makefs@.service.xml`
- Purpose: On-demand filesystem/swap creation and filesystem growth service templates tied to fstab options.
- Important symbols/configuration: implements `x-systemd.makefs` / `x-systemd.growfs`; helpers `systemd-makefs`, `systemd-growfs`; mkfs/mkswap dispatching; ioctl-based grow support for select FS types.
- Dependencies/integration: driven by `systemd.mount`/`systemd-fstab-generator`; uses per-FS mkfs tools.
- Risks: makefs runs only after checking for existing content, but destructive potential remains if device assumptions are wrong; growfs failure yields warning (may hide capacity issues).
- Study notes: supported grow list is explicit (ext4/btrfs/xfs/dm-crypt path).

### `sources/base-system/systemd/man/systemd-measure.xml`
- Purpose: Experimental tool to calculate/sign expected TPM2 PCR11 values for UKI boots.
- Important symbols/configuration: verbs `status`, `calculate`, `sign`, `policy-digest`; UKI component inputs (`--linux`, `--initrd`, `--cmdline`, etc.), signing key/cert options, TPM selection (`--tpm2-device`), phase scoping (`--phase`), merge (`--append`), bank selection (`--bank`).
- Dependencies/integration: designed for `ukify`; relates to `systemd-stub`, `systemd-cryptenroll`, `systemd-cryptsetup`, `systemd-creds`.
- Risks: key-role confusion (`--pcrpkey` vs `--public-key`) can produce invalid policy workflows; SHA1 bank may fail under stricter OS crypto policies.
- Study notes: even signing requires TPM presence; man page stresses interface may still change.

### `sources/base-system/systemd/man/systemd-modules-load.service.xml`
- Purpose: Early boot static kernel module loader.
- Important symbols/configuration: config in `modules-load.d`; kernel cmdline `modules_load=` and initrd-only `rd.modules_load=`.
- Dependencies/integration: needs kmod support (`conditional='HAVE_KMOD'`); runs early in boot with `/usr`, `/etc`, `/run` inputs.
- Risks: forcing modules can break boot or increase attack surface; cmdline overrides can cause environment-specific drift.
- Study notes: straightforward service; policy is mainly in `modules-load.d(5)`.

### `sources/base-system/systemd/man/systemd-mount.xml`
- Purpose: Creates/destroys transient `.mount`/`.automount` units (and `tmpfs`) via systemd job queue.
- Important symbols/configuration: modes for mount/list/umount/tmpfs; discovery/probing (`--discover`), automount controls (`--automount`, `--timeout-idle-sec`), device binding (`--bind-device`), unit properties (`--property`, `--automount-property`), collection (`--collect`), canonicalization control.
- Dependencies/integration: interacts with `systemctl`, mount units, udev metadata (`SYSTEMD_MOUNT_OPTIONS`, `SYSTEMD_MOUNT_WHERE`), remote manager options (`-H`, `-M`).
- Risks: canonicalization off can fail on symlink/`..`/`UUID=` paths; removable-device heuristics imply automount/timeout semantics that may surprise operators.
- Study notes: `systemd-umount` is alias to `systemd-mount --umount`; supports multi-target unmount syntax.

### `sources/base-system/systemd/man/systemd-mountfsd.service.xml`
- Purpose: Varlink daemon that dissects trusted disk images and returns mount FDs (`fsmount`) to clients.
- Important symbols/configuration: trust model based on trusted directories or verity+signed metadata; service `io.systemd.MountFileSystem`; automatic fsck and namespace allowlisting via `systemd-nsresourced`.
- Dependencies/integration: uses Discoverable Partitions model, kernel fs mount FD semantics, Varlink IPC.
- Risks: trust boundary is path/signature-dependent; misplacement of images outside trusted/signature-verified paths blocks usage.
- Study notes: marked as `ENABLE_MOUNTFSD`; designed for FD-based mount delegation rather than direct path mounts.

### `sources/base-system/systemd/man/systemd-mstack.xml`
- Purpose: Tool/helper for inspecting, mounting, and unmounting `.mstack` mount stack directories.
- Important symbols/configuration: commands `--mount`, `--umount`, default info mode; convenience `-M`/`-U`; options `--read-only`, `--mkdir`, `--rmdir`; can be invoked as `mount.mstack` helper.
- Dependencies/integration: integrates with util-linux external helper path (`/sbin/mount.mstack`) and `/etc/fstab` via pseudo FS type `mstack`.
- Risks: unmount requires recursive handling when stack creates multiple mounts; mount helper context may hide stack complexity.
- Study notes: bridges systemd stack format with standard `mount` UX.

### `sources/base-system/systemd/man/systemd-mute-console.xml`
- Purpose: Temporarily suppresses kernel log and PID1 status chatter on console.
- Important symbols/configuration: flags `--kernel=` and `--pid1=` (default true); tool sends `READY=1` and unmutes on `SIGINT`/`SIGTERM`; also available via service/socket.
- Dependencies/integration: uses `sd_notify`; useful for interactive console tools.
- Risks: muting can hide important diagnostic output during critical operations.
- Study notes: utility is operational polish for scripted console workflows.

### `sources/base-system/systemd/man/systemd-network-generator.service.xml`
- Purpose: Service that converts kernel cmdline networking parameters into runtime `networkd`/`udevd` config files.
- Important symbols/configuration: parses `ip=`, `nameserver=`, `rd.route=`, `ifname=`, `net.ifname_policy=`, `vlan=`, `bond=`, `bridge=`, `BOOTIF=`/`rd.bootif=`, and credential-fed `network.*` blobs.
- Dependencies/integration: writes to `/run/systemd/network`; consumed by `systemd-networkd` and link handling by `systemd-udevd`.
- Risks: generated files are world-readable, so credentials must not include secrets; cmdline mistakes can produce fragile boot networking.
- Study notes: explicitly not a `systemd.generator(7)` generator despite name.

### `sources/base-system/systemd/man/systemd-networkd-wait-online.service.xml`
- Purpose: Oneshot gate that waits until selected/all networkd-managed links satisfy online criteria.
- Important symbols/configuration: interface selection with per-interface min/max operstate, global `--operational-state`, family gating (`--ipv4`/`--ipv6`), DNS reachability (`--dns`), partial success mode (`--any`), timeout (`--timeout`, default 120s).
- Dependencies/integration: used by generic service and templated per-interface unit; tied to `.network` properties (`RequiredForOnline=`, `RequiredFamilyForOnline=`).
- Risks: over-strict criteria can delay boot; under-strict (`--any`) may green-light too early for service dependencies.
- Study notes: default behavior is “all managed links configured/failed and at least one online.”

### `sources/base-system/systemd/man/systemd-networkd.service.xml`
- Purpose: Main network manager for link detection, virtual netdev creation, and address/route configuration.
- Important symbols/configuration: reads `.link`, `.netdev`, `.network` from `/usr/lib`, `/run`, `/etc`; unmatched links ignored unless managed by matching rules; `Unmanaged=yes` opt-out.
- Dependencies/integration: cooperates with `systemd-udevd` for low-level link traits/SR-IOV; runtime control via `networkctl`; API via `org.freedesktop.network1`.
- Risks: restart does not remove removed-config netdevs, causing stale virtual links; route/address flushing behavior can disrupt externally preconfigured interfaces if not configured carefully.
- Study notes: explicitly designed to preserve connectivity across restart/initrd transition.

### `sources/base-system/systemd/man/systemd-notify.xml`
- Purpose: CLI wrapper for `sd_notify()` protocol, for readiness/status/reload/stop signaling and advanced FD-store interactions.
- Important symbols/configuration: readiness/reload/stop shortcuts, sender identity control (`--pid=`, `--uid=`), async toggle (`--no-block`), command chaining (`--exec`), fd passing (`--fd`, `--fdname`), receiver mode (`--fork`), environment assignments `VAR=VALUE`.
- Dependencies/integration: requires unit `NotifyAccess=` compatibility; interacts with `Type=notify`/`notify-reload` services and `FileDescriptorStoreMax=`.
- Risks: attribution race if sender exits quickly (especially with `--no-block`); privileged `--pid=` can bypass expected notify-access boundaries.
- Study notes: key operational tool for shell-based daemons and transitional wrappers.

