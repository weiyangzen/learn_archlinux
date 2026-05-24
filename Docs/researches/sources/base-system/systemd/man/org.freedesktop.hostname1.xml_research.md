# Research: sources/base-system/systemd/man/org.freedesktop.hostname1.xml

Source group: `group-008437-778d1e37289d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/org.freedesktop.home1.xml`
- **Purpose:** Defines D-Bus API for `systemd-homed` (`org.freedesktop.home1`) to manage home areas and user records.
- **Important symbols/config:** Compile guard `ENABLE_HOMED`; manager interface `org.freedesktop.home1.Manager`; per-home interface `org.freedesktop.home1.Home`; `SD_HOMED_UPDATE_OFFLINE` flag for `UpdateHomeEx()/UpdateEx()`.
- **Dependencies:** JSON User Records and blob directories (`systemd.io/USER_RECORD*`), polkit/privilege annotations (`@org.freedesktop.systemd1.Privileged("true")`), FD-passing methods (`a{sh}`, `h`).
- **Integration role:** Core account/home lifecycle API (register/create/activate/auth/update/resize/lock/reference/signing keys), with manager-level calls and object-level equivalents.
- **Risks:** Many calls are synchronous and potentially long-running; secret payload handling is security-critical; reference-counted activation depends on correct FD lifecycle; `*_Ex` flags currently mostly reserved (must pass `0` except documented bits).
- **Study notes:** History tracks API growth (v256/v258); useful pattern: manager methods for name-based calls, home object methods once object path is known.

## `sources/base-system/systemd/man/org.freedesktop.hostname1.xml`
- **Purpose:** Documents `systemd-hostnamed` D-Bus API for hostname and machine metadata.
- **Important symbols/config:** Compile guard `ENABLE_HOSTNAMED`; interface `org.freedesktop.hostname1`; mutable setters (`SetHostname`, `SetStaticHostname`, `SetPrettyHostname`, `SetTags`, etc.); wide property surface (OS/kernel/hardware/firmware IDs).
- **Dependencies:** `/etc/hostname`, `/etc/machine-info`, `os-release`, `/proc/sys/kernel/hostname`, DMI sysfs nodes; polkit actions for setters and UUID/serial access.
- **Integration role:** Canonical remote control/readout endpoint for hostname+identity; bridges local files/syscalls to D-Bus clients.
- **Risks:** Property change signals are daemon-mediated (direct file edits do not emit signals); static vs transient hostname precedence can surprise clients; tag validation constraints are strict.
- **Study notes:** Strong semantics section explains fallback logic and hostname conversion guidance; version history shows many properties added after v251.

## `sources/base-system/systemd/man/org.freedesktop.import1.xml`
- **Purpose:** Defines `systemd-importd` API for image import/export/pull workflows.
- **Important symbols/config:** Compile guard `ENABLE_IMPORTD`; manager `org.freedesktop.import1.Manager`; transfer object `org.freedesktop.import1.Transfer`; async lifecycle via `TransferNew/TransferRemoved`; `*_Ex` variants use class+flags.
- **Dependencies:** Compression tools/formats (`gzip/zstd/bzip2/xz`), verification (`SHA256SUM`, optional GPG), image classes (`machine/portable/sysext/confext`), FD passing for streams.
- **Integration role:** Async backend used by `importctl`; complements `systemd-machined` image management.
- **Risks:** Progress availability depends on source type (file vs pipe/socket); many flags reserved and must be zero unless defined; OCI pull local-name behavior differs (mstack-based layout).
- **Study notes:** Transfer object provides both polling (`Progress`) and event-driven (`ProgressUpdate`, `LogMessage`) tracking; cancellation available via manager or object.

## `sources/base-system/systemd/man/org.freedesktop.locale1.xml`
- **Purpose:** Documents `systemd-localed` API for system locale and keyboard settings.
- **Important symbols/config:** Compile guard `ENABLE_LOCALED`; interface `org.freedesktop.locale1`; methods `SetLocale`, `SetVConsoleKeyboard`, `SetX11Keyboard`; `convert` and `interactive` booleans.
- **Dependencies:** polkit authorization; persistent config files (`/etc/locale.conf`-style semantics and keyboard settings via localed-managed files); X11/vconsole mapping logic.
- **Integration role:** Central privileged gateway for locale/keymap changes for UI tools (`localectl`, desktop installers, control panels).
- **Risks:** Locale changes don’t retroactively affect already-running daemons; conversion between console/X11 keymaps is approximate (“nearest” mapping).
- **Study notes:** This file also provides shared `versioning` section via XInclude, reused by other D-Bus manpages.

## `sources/base-system/systemd/man/org.freedesktop.login1.xml`
- **Purpose:** Large API contract for `systemd-logind`: sessions, seats, users, inhibitors, and power/sleep orchestration.
- **Important symbols/config:** Compile guard `ENABLE_LOGIND`; interfaces `Manager`, `Seat`, `User`, `Session`; extensive power methods including `*WithFlags`; inhibitor modes (`block`, `delay`, `block-weak`); many state properties.
- **Dependencies:** PAM (`pam_systemd`) for session creation, polkit for privileged operations, cgroups/systemd units, VT/TTY/device mediation, boot loader integration.
- **Integration role:** System-wide authority for login/session lifecycle and user-facing power management; key IPC point for DEs, display managers, and seat/session controllers.
- **Risks:** Very broad API with privilege-sensitive paths; several properties marked “not documented” in comments (documentation drift risk); signal/property timing semantics matter (`PrepareFor*`, device pause/resume ordering).
- **Study notes:** Must distinguish manager-level operations from per-session/seat/user object methods; history section is important for feature gating by systemd version.

## `sources/base-system/systemd/man/org.freedesktop.machine1.xml`
- **Purpose:** Defines `systemd-machined` API for VM/container registration, introspection, and image operations.
- **Important symbols/config:** Compile guard `ENABLE_MACHINED`; interfaces `Manager` and `Machine`; creation/registration variants (`Create*`, `Register*`, `*Ex`, `*WithNetwork`); pool/image quota controls.
- **Dependencies:** systemd scopes/transient units, `nss-mymachines`, namespace-aware UID/GID mapping, FD-passing for PTY/shell/copy/root-directory operations.
- **Integration role:** Registry/control plane for local machines and their images; used by tools like `machinectl`, and related to `importd` for image lifecycle.
- **Risks:** Multiple methods explicitly marked “not documented” (API doc completeness gap); naming/UUID constraints affect interoperability; privileged file and mount operations are high-impact.
- **Study notes:** `*Ex` property dictionaries improve forward compatibility; machine object methods mirror manager methods for object-oriented access.

## `sources/base-system/systemd/man/org.freedesktop.network1.xml`
- **Purpose:** Documents `systemd-networkd` D-Bus API for manager state, link operations, network match objects, and DHCP status objects.
- **Important symbols/config:** Compile guard `ENABLE_NETWORKD`; interfaces `Manager`, `Link`, `Network`, `DHCPServer`, `DHCPv4Client`, `DHCPv6Client`; mutable per-link setters (`SetDNS*`, `SetDomains`, `SetLLMNR`, etc.); namespace properties (`NamespaceId`, `NamespaceNSID`).
- **Dependencies:** network namespace/kernel netlink context, DNS/DHCP configuration stack, `.network` file matching metadata, `systemd.network(5)` semantics.
- **Integration role:** Runtime control/introspection endpoint for networkd-managed links and DHCP components.
- **Risks:** Many methods/properties are listed but not textually documented (high reliance on introspection signatures/source code); state strings are exposed but semantics are mostly implicit here.
- **Study notes:** `Describe()`/`DescribeLink()` JSON outputs are central for richer client introspection; DHCP server pool fields use `UINT32_MAX` sentinel for “unavailable”.

## `sources/base-system/systemd/man/org.freedesktop.oom1.xml`
- **Purpose:** Defines minimal `systemd-oomd` D-Bus API for OOM events and state dump export.
- **Important symbols/config:** Compile guard `ENABLE_OOMD`; interface `org.freedesktop.oom1.Manager`; method `DumpByFileDescriptor`; signal `Killed(cgroup, reason)`.
- **Dependencies:** cgroup-based OOM policy decisions, FD transfer for dump payload.
- **Integration role:** Event feed for OOM kills and diagnostic snapshot access for tooling.
- **Risks:** Method documentation is incomplete/misaligned (method section explains `Killed()` signal, while `DumpByFileDescriptor()` is marked undocumented); reason enum expected to expand over time.
- **Study notes:** Current documented kill reasons are `memory-used` and `memory-pressure`; clients should treat reason strings as extensible.

