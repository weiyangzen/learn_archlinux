# Research: sources/virtualization-containers/libvirt/tools/libvirt-login-shell.sysusers.conf

Source group: `group-032286-f6c247dcc7ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tools/libvirt-guests.service.in`
- **Purpose:** systemd unit wrapping guest suspend/resume lifecycle across host shutdown/boot.
- **Important config:** `EnvironmentFile=-@initconfdir@/libvirt-guests`, `ExecStart/ExecStop` call `libvirt-guests.sh`; `TimeoutStopSec=0` allows unbounded shutdown wait.
- **Dependencies:** ordered after network/time sync and multiple libvirt daemon sockets (`libvirtd.socket`, `virtqemud.socket`, etc.); requires `virt-guest-shutdown.target`.
- **Integration role:** installed when `WITH_LIBVIRTD` + `init_script == systemd` in Meson.
- **Risks/study notes:** indefinite stop can stall shutdown if script hangs; mixed daemon socket ordering reflects modular libvirt daemons.

### `sources/virtualization-containers/libvirt/tools/libvirt-guests.sh.in`
- **Purpose:** core policy script for saving/resuming or shutting down guests during host stop/start.
- **Important symbols/config:** `URIS`, `ON_BOOT`, `ON_SHUTDOWN`, `SHUTDOWN_TIMEOUT`, `PARALLEL_SHUTDOWN`, `BYPASS_CACHE`, `SYNC_TIME`, `PERSISTENT_ONLY`; state files `LISTFILE` and lock file.
- **Dependencies:** `virsh`, gettext shell helpers, optional distro init `functions`; reads `@initconfdir@/libvirt-guests`.
- **Integration role:** invoked by service unit and legacy init semantics (`start|stop|status|shutdown`); caches guest UUIDs at stop and replays at start.
- **Risks/study notes:** heavy shell parsing/word-splitting sensitivity; parallel shutdown loop complexity; behavior differs for transient vs persistent guests and timeout=0.

### `sources/virtualization-containers/libvirt/tools/libvirt-login-shell.sysusers.conf`
- **Purpose:** declares system group for login shell feature.
- **Important config:** `g virtlogin -` (create group `virtlogin` with default GID policy).
- **Dependencies:** consumed by systemd-sysusers tooling at install/provision time.
- **Integration role:** installed/renamed by Meson when `WITH_LOGIN_SHELL`.
- **Risks/study notes:** packaging/runtime relies on sysusers support; mismatch with setgid expectations would break access model.

### `sources/virtualization-containers/libvirt/tools/libvirt_recover_xattrs.sh`
- **Purpose:** emergency maintenance utility to remove libvirt security xattrs/refcounts.
- **Important symbols/config:** options `-q/-n/-u`; `XATTR_PREFIX` per OS; checks running domains unless `-u`.
- **Dependencies:** root privileges, `virsh`, `getfattr`, `setfattr`; targets qemu/lxc system URIs.
- **Integration role:** standalone admin repair script, not part of normal virsh flow.
- **Risks/study notes:** destructive if mis-scoped (especially `/` default); shell quoting and parsing of filenames is fragile for unusual paths.

### `sources/virtualization-containers/libvirt/tools/libvirt_win_icon_16x16.ico`
- **Purpose:** Windows virsh executable icon asset (16x16 variant).
- **Important symbols/config:** binary `.ico` payload, no source-level symbols.
- **Dependencies:** referenced via `virsh_win_icon.rc` and Meson `windres.compile_resources`.
- **Integration role:** contributes to Windows resource bundle for `virsh`.
- **Risks/study notes:** visual clarity at small size is critical; binary asset updates should preserve format compatibility/licensing provenance.

### `sources/virtualization-containers/libvirt/tools/libvirt_win_icon_32x32.ico`
- **Purpose:** Windows virsh icon asset (32x32).
- **Important symbols/config:** binary icon frame.
- **Dependencies:** used by resource compiler path on Windows.
- **Integration role:** Meson comments indicate Windows often picks first `<=32x32`; this size is especially important for legibility.
- **Risks/study notes:** ordering in `.rc` matters for runtime selection.

### `sources/virtualization-containers/libvirt/tools/libvirt_win_icon_48x48.ico`
- **Purpose:** Windows virsh icon asset (48x48).
- **Dependencies/integration:** compiled into `virsh` resources on Windows builds.
- **Risks/study notes:** larger icon improves high-DPI contexts but must stay consistent with other sizes.

### `sources/virtualization-containers/libvirt/tools/libvirt_win_icon_64x64.ico`
- **Purpose:** Windows virsh icon asset (64x64).
- **Dependencies/integration:** included in `windres` resource set from Meson.
- **Risks/study notes:** binary-only artifact; maintain synchronized style with smaller icon variants.

### `sources/virtualization-containers/libvirt/tools/meson.build`
- **Purpose:** build orchestration for libvirt CLI/tools binaries, scripts, resources, and optional subcomponents.
- **Important symbols/config:** `tools_dep`, `libvirt_shell_lib`, feature gates (`WITH_*`), `tools_conf`, Windows icon resource logic, install paths/rpaths.
- **Dependencies:** links against libvirt core/admin/lxc/qemu libs plus glib/libxml/readline/gnutls/etc based on target.
- **Integration role:** central wiring for `virsh`, `virt-admin`, validation tools, login shell helpers, guest service scripts, and completion/nss/wireshark subdirs.
- **Risks/study notes:** feature-flag interactions are broad; setuid login-shell constraints are explicitly documented and security-sensitive.

### `sources/virtualization-containers/libvirt/tools/virsh-backup.c`
- **Purpose:** implements virsh backup commands (`backup-begin`, `backup-dumpxml`) for live domain disk backup workflows.
- **Important symbols/config:** `cmdBackupBegin`, `cmdBackupDumpXML`, flags `VIR_DOMAIN_BACKUP_BEGIN_*`, XML file loading with `virFileReadAll`.
- **Dependencies:** virsh option parsing helpers, libvirt backup APIs (`virDomainBackupBegin`, `virDomainBackupGetXMLDesc`), XML post-filtering via `virshDumpXML`.
- **Integration role:** command table `backupCmds[]` consumed by main virsh command registration.
- **Risks/study notes:** backup/checkpoint XML size bounded by `VSH_MAX_XML_FILE`; default `<domainbackup/>` path depends on daemon-side defaults.

### `sources/virtualization-containers/libvirt/tools/virsh-backup.h`
- **Purpose:** export header for backup command set.
- **Important symbols:** `extern const vshCmdDef backupCmds[];`
- **Dependencies/integration:** included where virsh aggregates command groups.
- **Risks/study notes:** minimal surface; compatibility depends on `vshCmdDef` stability.

### `sources/virtualization-containers/libvirt/tools/virsh-checkpoint.c`
- **Purpose:** full checkpoint command implementation (create/create-as/edit/info/list/dumpxml/parent/delete).
- **Important symbols/config:** helpers `virshCheckpointCreate`, `virshLookupCheckpoint`, `virshCheckpointListCollect`; heavy use of `VIR_DOMAIN_CHECKPOINT_*` flags; tree/tabular output paths.
- **Dependencies:** libvirt checkpoint APIs, XML parsing/xpath (`libxml2`, `virXML*`, `virXPath*`), virsh table/tree/edit utilities.
- **Integration role:** provides `checkpointCmds[]`, including completer integration and command option constraints (`VSH_EXCLUSIVE_OPTIONS*`).
- **Risks/study notes:** many mode combinations and filters; edit path prevents rename by cleanup-delete pattern; list path reparses XML for creation time/parent (potentially expensive on large sets).

### `sources/virtualization-containers/libvirt/tools/virsh-checkpoint.h`
- **Purpose:** export header for checkpoint command set.
- **Important symbols:** `extern const vshCmdDef checkpointCmds[];`
- **Integration role:** consumed by virsh command registry.
- **Risks/study notes:** interface-only file.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-checkpoint.c`
- **Purpose:** completion callback to list checkpoint names for a selected domain.
- **Important symbols:** `virshCheckpointNameCompleter`.
- **Dependencies:** active libvirt connection, domain lookup from current command context, `virDomainListAllCheckpoints`.
- **Integration role:** hooked into checkpoint command options (`checkpointname`, `from`).
- **Risks/study notes:** returns NULL on many error paths (silently no completion); memory cleanup is careful but depends on `ncheckpoints` consistency.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-checkpoint.h`
- **Purpose:** declaration of checkpoint completer API.
- **Important symbols:** `virshCheckpointNameCompleter(...)`.
- **Integration role:** included via `virsh-completer.h`.
- **Risks/study notes:** none beyond standard ABI coupling.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-domain.c`
- **Purpose:** large set of domain-related completion providers (names, UUIDs, disks, NICs, vCPUs, iothreads, enums, keycodes, etc.).
- **Important symbols/config:** many `virshDomain*Completer` functions; flag checks via `virCheckFlags`; XML/XPath-driven extraction and comma-list completions.
- **Dependencies:** libvirt domain/node APIs, guest-agent APIs, XML helpers, bitmap/keycode tables, various virsh utility helpers.
- **Integration role:** foundational completion layer used across many virsh domain commands.
- **Risks/study notes:** numerous dynamic queries can be expensive/fragile when domain XML differs; several completers depend on command option names matching exactly (`cpulist`, `path`, `migrate-disks`, etc.).

### `sources/virtualization-containers/libvirt/tools/virsh-completer-domain.h`
- **Purpose:** declaration hub for all domain completer callbacks and related flags.
- **Important symbols:** function prototypes plus `VIRSH_DOMAIN_INTERFACE_COMPLETER_MAC`.
- **Integration role:** consumed by command modules and umbrella `virsh-completer.h`.
- **Risks/study notes:** header breadth makes API drift visible quickly during refactors.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-host.c`
- **Purpose:** host-level completions (hugepage sizes, NUMA cell IDs, node CPUs, suspend targets, virt types, arch, CPU models).
- **Important symbols:** `virshAllocpagesPagesizeCompleter`, `virshCPUModelCompleter`, `virshPagesizeNodeToString`.
- **Dependencies:** host capabilities XML, domain capabilities XML, enum completion helpers, unit scaling/pretty-capacity helpers.
- **Integration role:** backs host commands and option validation UX.
- **Risks/study notes:** XML path assumptions depend on daemon capability schema; parsing failures collapse completion.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-host.h`
- **Purpose:** declarations for host completers.
- **Important symbols:** prototypes for pagesize/cell/cpu/arch/model completers.
- **Integration role:** included by virsh completer aggregator.
- **Risks/study notes:** interface-only.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-interface.c`
- **Purpose:** completion for host interface names and MAC addresses.
- **Important symbols:** shared helper `virshInterfaceStringHelper`, callbacks `virshInterfaceNameCompleter` and `virshInterfaceMacCompleter`.
- **Dependencies:** `virConnectListAllInterfaces`, `virInterfaceGetName`, `virInterfaceGetMACString`.
- **Integration role:** used by interface command options.
- **Risks/study notes:** straightforward pattern; errors return NULL without user-facing diagnostics.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-interface.h`
- **Purpose:** interface completer declarations.
- **Important symbols:** `virshInterfaceNameCompleter`, `virshInterfaceMacCompleter`.
- **Integration role:** pulled into global completer header.
- **Risks/study notes:** none notable.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-network.c`
- **Purpose:** network-related completions (network names/UUIDs, event names, port UUIDs, DHCP MACs, update commands/sections).
- **Important symbols:** `virshNetworkNameCompleter`, `virshNetworkPortUUIDCompleter`, `virshNetworkUpdate*Completer`.
- **Dependencies:** libvirt network APIs plus virsh network event callback table.
- **Integration role:** used by virsh network and network-port command families.
- **Risks/study notes:** event/update enum alignment must stay consistent with libvirt constants.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-network.h`
- **Purpose:** declarations for network completer callbacks.
- **Important symbols:** function prototypes for all network completion types.
- **Integration role:** included by aggregate completer header.
- **Risks/study notes:** minimal.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-nodedev.c`
- **Purpose:** node-device completions (device names, event names, capability filters, PCI backend choices).
- **Important symbols:** `virshNodeDeviceNameCompleter`, `virshNodeDeviceCapabilityNameCompleter`.
- **Dependencies:** node device listing APIs, capability enums, node device event callbacks.
- **Integration role:** powers `nodedev-*` command option completion.
- **Risks/study notes:** capability comma-completion depends on exact option key `cap`.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-nodedev.h`
- **Purpose:** nodedev completer declarations.
- **Important symbols:** prototypes incl. `virshNodeDevicePCIBackendCompleter`.
- **Integration role:** included in common completer header.
- **Risks/study notes:** interface-only.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-nwfilter.c`
- **Purpose:** completion for nwfilter names and binding port device names.
- **Important symbols:** `virshNWFilterNameCompleter`, `virshNWFilterBindingNameCompleter`.
- **Dependencies:** libvirt nwfilter and nwfilter-binding list APIs.
- **Integration role:** supports nwfilter command UX.
- **Risks/study notes:** relies on live connection and permissions to enumerate filters/bindings.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-nwfilter.h`
- **Purpose:** nwfilter completer declarations.
- **Important symbols:** two completion function prototypes.
- **Integration role:** aggregate inclusion through `virsh-completer.h`.
- **Risks/study notes:** minimal.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-pool.c`
- **Purpose:** storage pool completions (names, pool events, pool type enums with optional comma-list behavior).
- **Important symbols/config:** `VIRSH_POOL_TYPE_COMPLETER_COMMA`, `virshPoolTypeCompleter`.
- **Dependencies:** libvirt storage pool APIs, pool event callback table, enum helpers.
- **Integration role:** used by pool management commands.
- **Risks/study notes:** correctness depends on enum-to-string mapping completeness.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-pool.h`
- **Purpose:** pool completer declarations and flag enum.
- **Important symbols:** `VIRSH_POOL_TYPE_COMPLETER_COMMA`.
- **Integration role:** referenced by pool commands and global completer include.
- **Risks/study notes:** small API surface.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-secret.c`
- **Purpose:** secret command completions (UUIDs, secret event names).
- **Important symbols:** `virshSecretUUIDCompleter`, `virshSecretEventNameCompleter`.
- **Dependencies:** `virConnectListAllSecrets`, `virSecretGetUUIDString`, secret event callbacks.
- **Integration role:** supports `secret-*` commands.
- **Risks/study notes:** UUID collection aborts gracefully on lookup failures.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-secret.h`
- **Purpose:** secret completer declarations.
- **Important symbols:** UUID/event completer prototypes.
- **Integration role:** included in global completer umbrella.
- **Risks/study notes:** none notable.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-snapshot.c`
- **Purpose:** snapshot-name completion per selected domain.
- **Important symbols:** `virshSnapshotNameCompleter`.
- **Dependencies:** domain lookup, `virDomainListAllSnapshots`.
- **Integration role:** used by snapshot commands requiring snapshot identifiers.
- **Risks/study notes:** similar pattern to checkpoint completer; errors yield empty completion.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-snapshot.h`
- **Purpose:** snapshot completer declaration.
- **Important symbols:** `virshSnapshotNameCompleter`.
- **Integration role:** aggregated by `virsh-completer.h`.
- **Risks/study notes:** interface-only.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-volume.c`
- **Purpose:** storage volume completions by pool/name/key/wipe algorithm.
- **Important symbols:** `virshStorageVolNameCompleter`, `virshStorageVolKeyCompleter`, `virshStorageVolWipeAlgorithmCompleter`.
- **Dependencies:** pool selection APIs, volume listing APIs, storage pool list collection helper, enum completer.
- **Integration role:** supports `vol-*` and related storage operations.
- **Risks/study notes:** key completer walks all active pools and can be expensive on large installations.

### `sources/virtualization-containers/libvirt/tools/virsh-completer-volume.h`
- **Purpose:** declarations for volume completers.
- **Important symbols:** name/key/wipe algorithm prototypes.
- **Integration role:** exported through `virsh-completer.h`.
- **Risks/study notes:** minimal.

### `sources/virtualization-containers/libvirt/tools/virsh-completer.h`
- **Purpose:** umbrella header aggregating all virsh completer modules.
- **Important symbols:** includes `vsh-completer.h` plus all typed completer headers.
- **Dependencies:** acts as compile-time integration point across completion subsystems.
- **Integration role:** simplifies inclusion for command modules that need completer APIs.
- **Risks/study notes:** any missing include here can break command option completer resolution.

### `sources/virtualization-containers/libvirt/tools/virsh-console.c`
- **Purpose:** non-Windows interactive console bridge between terminal and libvirt domain console stream.
- **Important symbols/config:** `virConsole` object, buffer structs, event callbacks (`virConsoleEventOn*`), `virConsoleShutdown`, `virshRunConsole`; escape handling via `CONTROL()` and `priv->escapeChar`.
- **Dependencies:** POSIX I/O/signals/termios, libvirt stream/event APIs, virObject/virCond threading primitives, virsh TTY helpers.
- **Integration role:** invoked by virsh console command path to manage bidirectional async I/O and lifecycle.
- **Risks/study notes:** raw TTY and signal restoration are critical; event-driven buffer management must avoid races/leaks on shutdown/error edges.

### `sources/virtualization-containers/libvirt/tools/virsh-console.h`
- **Purpose:** declaration of console runner API for non-Windows builds.
- **Important symbols:** `int virshRunConsole(...)`.
- **Dependencies/integration:** consumed by virsh domain command module that launches console.
- **Risks/study notes:** compile-guarded by `#ifndef WIN32`; callers must handle unavailable feature on Windows.

### `sources/virtualization-containers/libvirt/tools/virsh-domain-event.c`
- **Purpose:** implements `virsh event` and `virsh await` for domain event monitoring/awaiting with typed formatting and filtering.
- **Important symbols/config:** large event enum/string maps, callback table `virshDomainEventCallbacks[]`, `cmdEvent`, `cmdAwait`, await `conditions[]` (`domain-inactive`, `guest-agent-available`), synchronization structs for deregistration.
- **Dependencies:** libvirt domain event register/deregister APIs, virsh event loop (`vshEventStart/Wait/Done/Cleanup`), typed param/XML helpers, mutex/cond primitives.
- **Integration role:** provides `domEventCmds[]`; also exposes event-name completers and prints normalized event diagnostics.
- **Risks/study notes:** compatibility behavior intentionally tolerates partial registration on older servers when `--all`; cleanup waits for async unregister callback to avoid races.

### `sources/virtualization-containers/libvirt/tools/virsh-domain-event.h`
- **Purpose:** export header for domain event command group.
- **Important symbols:** `extern const vshCmdDef domEventCmds[];`
- **Integration role:** included by virsh command registration units.
- **Risks/study notes:** thin declaration layer only.

