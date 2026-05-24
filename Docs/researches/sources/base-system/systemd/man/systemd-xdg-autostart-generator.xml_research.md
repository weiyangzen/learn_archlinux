# Research: sources/base-system/systemd/man/systemd-xdg-autostart-generator.xml

Source group: `group-008453-28fdc92e6fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/systemd-udevd.service.xml`
- **Purpose:** Documents `systemd-udevd` (device event daemon) plus control/kernel/varlink sockets.
- **Important symbols/config:** CLI (`--children-max`, `--exec-delay`, `--event-timeout`, `--timeout-signal`, `--resolve-names`), `udev.conf`, `udevadm control`, many kernel cmdline keys (`udev.*`, `rd.udev.*`, `net.ifnames`, `net.naming_scheme`, `net.ifname_policy`).
- **Dependencies:** Kernel uevents, udev rules (`udev(7)`), optional `systemd-network-generator.service` for `net.ifname_policy`.
- **Integration role:** Central bridge between kernel device discovery and systemd unit/device behavior.
- **Risks:** Mis-set timeouts/signals can kill long init paths; naming-policy overrides can destabilize interface names across kernel changes; `resolve-names=never` forces root ownership.
- **Study notes:** Precedence is explicitly layered (config file, CLI, kernel cmdline, runtime control), and `rd.` scope matters for initrd behavior.

### `sources/base-system/systemd/man/systemd-update-done.service.xml`
- **Purpose:** Marks `/etc` and `/var` as updated relative to `/usr` after offline `/usr` updates.
- **Important symbols/config:** Stamp files `/etc/.updated`, `/var/.updated`; `ConditionNeedsUpdate=` semantics; option `--root=`.
- **Dependencies:** `systemd.unit(5)`, kernel cmdline override `systemd.condition_needs_update=`.
- **Integration role:** End marker in first boot after vendor image update; downstream units should run before it when they need migration.
- **Risks:** If `/usr` mtime isn’t advanced, update detection logic breaks; kernel override can hold condition across reboot cycles.
- **Study notes:** Timestamp is stored both as mtime and file content for FS precision portability.

### `sources/base-system/systemd/man/systemd-update-utmp.service.xml`
- **Purpose:** Writes reboot/shutdown entries to utmp/wtmp and audit logs.
- **Important symbols/config:** Minimal interface; compile-time conditional `ENABLE_UTMP`.
- **Dependencies:** utmp/wtmp stack, audit subsystem.
- **Integration role:** Boot/shutdown accounting and audit traceability.
- **Risks:** On systems without UTMP support this path is absent; security/audit tooling may rely on it.
- **Study notes:** Very small man page; behavior is primarily in implementation/unit ordering elsewhere.

### `sources/base-system/systemd/man/systemd-user-sessions.service.xml`
- **Purpose:** Enables logins after boot and blocks new logins during shutdown via `pam_nologin`.
- **Important symbols/config:** Operates on `/run/nologin`; conditional `HAVE_PAM`.
- **Dependencies:** PAM module `pam_nologin`, login stack.
- **Integration role:** Session gating around system lifecycle.
- **Risks:** Ordering mistakes could allow early login or block too long at shutdown.
- **Study notes:** Ties closely to `systemd-logind` and overall boot target sequencing.

### `sources/base-system/systemd/man/systemd-userdbd.service.xml`
- **Purpose:** Multiplexes user/group record queries across JSON providers and NSS compatibility sources.
- **Important symbols/config:** Varlink services `io.systemd.Multiplexer`, `io.systemd.NameServiceSwitch`, `io.systemd.DropIn`; drop-in dirs (`/etc/userdb`, `/run/userdb`, `/run/host/userdb`, `/usr/lib/userdb`).
- **Dependencies:** Varlink API, `nss-systemd`, classic NSS/glibc records, `userdbctl`.
- **Integration role:** Unified identity backend for modern JSON records plus legacy passwd/group.
- **Risks:** Multiple sources can create precedence/debug complexity; stale/inconsistent drop-ins can cause identity surprises.
- **Study notes:** It is both Varlink server and client, fan-out querying providers in parallel.

### `sources/base-system/systemd/man/systemd-validatefs@.service.xml`
- **Purpose:** Validates mount constraints from filesystem xattrs against runtime mount context.
- **Important symbols/config:** Xattrs `user.validatefs.mount_point`, `.gpt_label`, `.gpt_type_uuid`; option `--root=` (`auto` initrd-aware).
- **Dependencies:** `systemd-gpt-auto-generator`, `systemd-fstab-generator` (`x-systemd.validatefs`), `systemd-repart` (`AddValidateFS=`).
- **Integration role:** Protects against GPT metadata spoofing by checking trusted FS metadata.
- **Risks:** Validation failure triggers immediate reboot; wrong xattrs can brick boot path.
- **Study notes:** Especially relevant for verity/repart pipelines where partition context must be constrained.

### `sources/base-system/systemd/man/systemd-vconsole-setup.service.xml`
- **Purpose:** Applies virtual console keymap/font settings.
- **Important symbols/config:** Reads `vconsole.conf`, can target all VTs or one TTY; credentials (`vconsole.keymap*`, `vconsole.font*`); firmware keymap fallback via EFI `LoaderKeyboardLayout`.
- **Dependencies:** Called from udev VT init and `systemd-localed`; uses `loadkeys` and `setfont`.
- **Integration role:** Console localization/input consistency across boot/runtime changes.
- **Risks:** Precedence chain (kernel cmdline/config/credentials/firmware) can be confusing; missing font/keymap assets degrade UX.
- **Study notes:** `firstboot.keymap` and runtime `vconsole.keymap` differ in persistence model.

### `sources/base-system/systemd/man/systemd-veritysetup-generator.xml`
- **Purpose:** Converts verity kernel cmdline + optional `veritytab` into `systemd-veritysetup@.service` units.
- **Important symbols/config:** Keys `systemd.verity=`, `veritytab=`, `roothash`, `systemd.verity_root_*`, `*_options`, and `/usr` counterparts.
- **Dependencies:** `systemd.generator(7)`, dm-verity userspace/kernel, `systemd-veritysetup@`.
- **Integration role:** Early-boot declarative verity wiring for root and `/usr`.
- **Risks:** Wrong hash/device/options prevent boot; only supports two core devices (root and `/usr`) in this path.
- **Study notes:** Device auto-derivation from `roothash` is a key design point.

### `sources/base-system/systemd/man/systemd-veritysetup@.service.xml`
- **Purpose:** Per-device service that attaches/detaches dm-verity volumes.
- **Important symbols/config:** `systemd-veritysetup` commands: `attach volume datadevice hashdevice roothash [options...]`, `detach`, `help`.
- **Dependencies:** Generated/instantiated by `systemd-veritysetup-generator`; dm-verity kernel support.
- **Integration role:** Execution layer for verity mapping lifecycle.
- **Risks:** Bad parameters can fail root chain bring-up; detach misuse can remove active mappings.
- **Study notes:** Man page is intentionally concise; generator docs carry most configuration surface.

### `sources/base-system/systemd/man/systemd-vmspawn.xml`
- **Purpose:** Launches full VMs from directory/image roots with deep systemd integration.
- **Important symbols/config:** Large option surface: image/disk, CPU/RAM, firmware/secure boot/CoCo (`sev-snp`), networking, console modes, credentials, bind mounts/drives/volumes, `--bind-user*`, journal forwarding, SSH key handling.
- **Dependencies:** QEMU/KVM, optional VSOCK, `swtpm`, machined, storage providers, boot loader spec support.
- **Integration role:** systemd-native VM runner analogous to `nspawn` but virtualization-based.
- **Risks:** Security-sensitive defaults/overrides (credentials over cmdline fallback, host user binding, TPM/NVRAM state persistence); many option interactions (`--ephemeral` incompatibilities, CoCo constraints).
- **Study notes:** Read by option group; prioritize host config + firmware/boot path + identity/credential handling for practical use.

### `sources/base-system/systemd/man/systemd-volatile-root.service.xml`
- **Purpose:** In initrd, replaces root with tmpfs and bind-mounts `/usr` read-only to create stateless system root.
- **Important symbols/config:** Triggered by `systemd.volatile=yes`; explicitly not used for `systemd.volatile=state`.
- **Dependencies:** Initrd flow, root pivot/transition logic.
- **Integration role:** Boot-time mode switch for fully volatile root semantics.
- **Risks:** Persistent state under `/etc` and `/var` is lost at shutdown; unsuitable if services assume durable root writes.
- **Study notes:** Complements `systemd-fstab-generator`/kernel cmdline policy in stateless setups.

### `sources/base-system/systemd/man/systemd-vpick.xml`
- **Purpose:** Resolves `.v/` versioned directories to selected/newest artifact path.
- **Important symbols/config:** Selection controls: `--basename`, `-V` version, `-A` arch, `--suffix`, `--type`, `--print`, `--resolve`.
- **Dependencies:** `systemd.v(7)` naming/sorting rules.
- **Integration role:** CLI for deterministic versioned artifact selection (images, trees, etc.).
- **Risks:** Missing `--suffix`/pattern context yields unexpected matches; architecture filtering can exclude candidates.
- **Study notes:** Triple-underscore path form auto-encodes lookup metadata and reduces manual flags.

### `sources/base-system/systemd/man/systemd-xdg-autostart-generator.xml`
- **Purpose:** Converts XDG autostart desktop entries into user `.service` units.
- **Important symbols/config:** Handles `Hidden`, `OnlyShowIn/NotShowIn`, `TryExec`, GNOME/KDE condition extensions; target `xdg-desktop-autostart.target`.
- **Dependencies:** `systemd.generator(7)`, DE helper condition binaries.
- **Integration role:** Lets DEs delegate app autostart orchestration to systemd user manager.
- **Risks:** External condition helpers must no-op outside their DE; otherwise apps may be wrongly suppressed.
- **Study notes:** Generation may add multiple `ExecCondition=` lines to model XDG/DE semantics.

### `sources/base-system/systemd/man/systemd.automount.xml`
- **Purpose:** Defines `.automount` units for on-demand and parallelized mount activation.
- **Important symbols/config:** `[Automount]` keys `Where=`, `ExtraOptions=`, `DirectoryMode=`, `TimeoutIdleSec=`.
- **Dependencies:** Matching `.mount` unit required; optional fstab-generated definitions.
- **Integration role:** Decouples mount trigger from mount execution and shutdown behavior.
- **Risks:** Don’t add mount/network ordering dependencies here (`After=network-online.target`) to avoid cycles; nested automounts are discouraged.
- **Study notes:** Unit name/path escaping constraints are strict; no templating for automount units.

### `sources/base-system/systemd/man/systemd.device.xml`
- **Purpose:** Describes device units derived from udev/sysfs; no dedicated `[Device]` section.
- **Important symbols/config:** Udev properties `SYSTEMD_WANTS`, `SYSTEMD_USER_WANTS`, `SYSTEMD_ALIAS`, `SYSTEMD_READY`, model fields.
- **Dependencies:** Requires `systemd-udevd` and `TAG+="systemd"` for unit materialization.
- **Integration role:** Device-to-unit dependency anchor for mounts/swaps/sockets and custom activation.
- **Risks:** In containers/no-udevd environments device units may not exist; `SYSTEMD_WANTS` only triggers on first activation edge.
- **Study notes:** Template wants with empty instance get instantiated from escaped sysfs path.

### `sources/base-system/systemd/man/systemd.dns-delegate.xml`
- **Purpose:** Config files mapping domains to specific DNS servers for resolved.
- **Important symbols/config:** `[Delegate]` keys `DNS=`, `Domains=`, `DefaultRoute=`, `FirewallMark=`.
- **Dependencies:** `systemd-resolved.service`, `resolved.conf` syntax compatibility.
- **Integration role:** Adds explicit DNS routing scopes beyond interface/global defaults.
- **Risks:** Misrouting can shadow intended resolvers; firewall marks require coordinated policy routing/firewall rules.
- **Study notes:** File search path supports `/etc`, `/run`, `/usr/local/lib`, `/usr/lib`.

### `sources/base-system/systemd/man/systemd.dnssd.xml`
- **Purpose:** Describes `.dnssd` service advertisement configs for mDNS/DNS-SD via resolved.
- **Important symbols/config:** `[Service]` keys `Name`, `Type`, `SubType`, `Port`, `Priority`, `Weight`, `TxtText`, `TxtData`; specifier expansion in `Name=`.
- **Dependencies:** `systemd-resolved`, multicast DNS enabled on interfaces.
- **Integration role:** Declarative local service discovery publishing.
- **Risks:** Incorrect TXT/base64 formatting or naming may break discovery interoperability.
- **Study notes:** Layering/override model mirrors other systemd config dirs plus per-file `.dnssd.d/*.conf` drop-ins.

### `sources/base-system/systemd/man/systemd.environment-generator.xml`
- **Purpose:** Defines environment generators that mutate manager environment early and on reload.
- **Important symbols/config:** Generator dirs for system/user managers; sequential alphanumeric execution where each output affects later generators.
- **Dependencies:** `daemon-reload` lifecycle; separate from unit generators.
- **Integration role:** Early environment composition before units start.
- **Risks:** Ordering-sensitive behavior; `/run` overrides `/etc` for generator binaries (different from many unit precedence intuitions).
- **Study notes:** Prefer numeric prefixes and minimal side effects; generators are per-manager-instance.

### `sources/base-system/systemd/man/systemd.generator.xml`
- **Purpose:** Core contract for unit generators (dynamic unit/symlink/drop-in creation at boot/reload).
- **Important symbols/config:** 3 output dirs (`normal`, `early`, `late`) with different precedence; key env vars (`SYSTEMD_SCOPE`, `SYSTEMD_IN_INITRD`, virtualization/credentials context).
- **Dependencies:** Unit load path semantics, daemon-reload/reexec lifecycle.
- **Integration role:** Bridge from non-native config/runtime context (e.g., kernel cmdline, fstab) into native units.
- **Risks:** Generators run very early/parallel/sandboxed; writing outside output dirs or relying on services is invalid.
- **Study notes:** Recommended default target is `argv[1]` (`normal-dir`) to preserve native config precedence.

### `sources/base-system/systemd/man/systemd.image-filter.xml`
- **Purpose:** Defines per-partition label glob filters for DDI partition selection.
- **Important symbols/config:** Filter grammar `partition-id=glob` joined by `:`; identifiers include `root/usr/home/.../verity` variants.
- **Dependencies:** Discoverable Partitions Specification; consumers like `systemd-gpt-auto-generator` (`systemd.image_filter=`).
- **Integration role:** Narrows which discovered partitions are considered for mounting.
- **Risks:** Overly strict patterns can hide needed partitions; no filter means broad inclusion except `_empty` labels.
- **Study notes:** Complements (not replaces) image policy; filter is label matching, not cryptographic/security policy.

### `sources/base-system/systemd/man/systemd.image-policy.xml`
- **Purpose:** Policy language for acceptable partition presence/protection/fs type when dissecting DDI images.
- **Important symbols/config:** Per-partition flags (`unprotected`, `verity`, `signed`, `encrypted`, `unused`, `absent`), fs flags (`ext4`, `erofs`, etc.), GPT flag constraints (`read-only-*`, `growfs-*`), specials `*`, `-`, `~`.
- **Dependencies:** Discoverable Partitions Spec; consumed by tools/generators supporting `--image-policy`/`systemd.image_policy=`.
- **Integration role:** Admission/control plane for image partition trust requirements.
- **Risks:** Mis-specified defaults can silently exclude needed partitions or weaken guarantees.
- **Study notes:** Policy constrains what may be used, not how a component uses accepted partitions.

### `sources/base-system/systemd/man/systemd.journal-fields.xml`
- **Purpose:** Canonical reference for structured journal fields (user, trusted, kernel, object, address metadata).
- **Important symbols/config:** Core user fields (`MESSAGE`, `PRIORITY`, `MESSAGE_ID`, etc.), trusted `_` fields, transport markers, object attribution (`OBJECT_*`), address pseudo-fields (`__CURSOR`, timestamps, seqnums).
- **Dependencies:** `systemd-journald`, clients (`sd_journal_send`, `journalctl`), syslog/native transports.
- **Integration role:** Shared schema contract for logging producers/consumers, filtering, diagnostics.
- **Risks:** Confusing trusted `_` vs user fields can cause false trust assumptions; multi-valued fields only valid in specific cases.
- **Study notes:** Very useful for query design and correlation (`_SYSTEMD_INVOCATION_ID`, `_STREAM_ID`, transport/scope fields).

### `sources/base-system/systemd/man/systemd.kill.xml`
- **Purpose:** Shared kill/shutdown semantics for service/socket/mount/swap/scope units.
- **Important symbols/config:** `KillMode`, `KillSignal`, `RestartKillSignal`, `SendSIGHUP`, `SendSIGKILL`, `FinalKillSignal`, `WatchdogSignal`.
- **Dependencies:** Interacts with `TimeoutStopSec`, main/control-group process tracking.
- **Integration role:** Defines lifecycle termination guarantees and escalation behavior.
- **Risks:** `KillMode=process|none` can leak processes outside manager lifecycle; disabling `SendSIGKILL` may block restarts if leftover processes remain.
- **Study notes:** Default model is graceful signal then escalation; `FinalKillSignal` can be tuned for coredump-based debugging.

