# Research: sources/desktop/flatpak/data/org.freedesktop.impl.portal.PermissionStore.xml

Source group: `group-009666-9a0db9b6263f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/data/flatpak-docker-seccomp.json`
- **Purpose:** Seccomp profile (Docker-style JSON) for Flatpak-related sandboxing; default-deny (`SCMP_ACT_ERRNO`) with explicit allow rules.
- **Important symbols/configuration:** `defaultAction`, `archMap`, large syscall allowlist, conditional `includes`/`excludes` by kernel (`minKernel`), arch, and Linux capabilities; multiple constrained `personality` rules; special `clone` mask handling (including s390 argument-order variant).
- **Dependencies:** Linux seccomp/libseccomp semantics, kernel syscall ABI per architecture, container capability model.
- **Integration role:** Runtime policy artifact likely consumed by Flatpak/container launcher to define syscall boundary.
- **Risks:**  
  - Broad final unconditional allow rule includes `clone`, `mount`, `umount`, `unshare`, `pivot_root`, which is highly privilege-sensitive.  
  - Policy drift risk across kernel/arch due to duplicated arch-specific syscall names and conditional exceptions.  
  - Capability-conditioned rules can be over-permissive if capability assignment is loose.
- **Study notes:** Verify which component loads this profile and whether later rules override/merge as expected; audit effective policy with and without `CAP_SYS_ADMIN`.

### `sources/desktop/flatpak/data/flatpak-variants.gv`
- **Purpose:** GVariant type schema definitions for Flatpak metadata/cache objects.
- **Important symbols/configuration:** Core types include `Metadata`, `Checksum`, `RefInfo`, `RefMap`, `Summary`, `Commit`, `DeployData`, `SummaryIndex`, `ObjectNames`; explicit endian annotations (`bigendian`, `littleendian`) and sorted-map constraints.
- **Dependencies:** GLib GVariant type system and Flatpak object/summary formats.
- **Integration role:** Shared serialization contract for summaries, commits, caches, deploy metadata, and object lists.
- **Risks:** Endianness and sorted-key assumptions are compatibility-critical; schema changes can break cross-version parsing.
- **Study notes:** Map each type to producer/consumer codepaths (summary generation, deploy cache read/write) before altering any field.

### `sources/desktop/flatpak/data/meson.build`
- **Purpose:** Installs D-Bus introspection XML files and tmpfiles config during build.
- **Important symbols/configuration:** `install_data(...)`; targets: `org.freedesktop.Flatpak*.xml`, `org.freedesktop.portal.Flatpak.xml`; install dirs from `datadir/dbus-1/interfaces` and `tmpfilesdir`.
- **Dependencies:** Meson build system, distro/runtime D-Bus interface lookup paths, tmpfiles integration.
- **Integration role:** Publishes interface definitions for development/runtime tooling and system config deployment.
- **Risks:** Incorrect install dir options can make interfaces undiscoverable.
- **Study notes:** Confirm packaging sets `tmpfilesdir` and `datadir` consistently across distributions.

### `sources/desktop/flatpak/data/org.freedesktop.Flatpak.Authenticator.xml`
- **Purpose:** D-Bus contract for token-based remote content authentication in Flatpak.
- **Important symbols/configuration:**  
  - `org.freedesktop.Flatpak.Authenticator` with `RequestRefTokens(...)` returning async request handle.  
  - `org.freedesktop.Flatpak.AuthenticatorRequest` lifecycle: `Close`, `BasicAuthReply`, signals `Webflow`, `WebflowDone`, `BasicAuth`, `Response`.  
  - Response status model (`0` success, `1` cancelled, `2` other failure).
- **Dependencies:** D-Bus async request-object pattern, portal-style UI mediation, remote repo token semantics.
- **Integration role:** Bridges Flatpak pull operations to pluggable authenticator services activated by bus name.
- **Risks:** Auth/UI flow complexity and race windows; sensitive token handling delegated to external authenticator implementations.
- **Study notes:** Trace how `handle_token` is generated/validated and how `tokens a{sas}` is consumed by HTTP layer.

### `sources/desktop/flatpak/data/org.freedesktop.Flatpak.xml`
- **Purpose:** Defines multiple Flatpak D-Bus interfaces: session helper, development escape hatch, and privileged system helper.
- **Important symbols/configuration:**  
  - `SessionHelper.RequestSession`.  
  - `Development.HostCommand`, `HostCommandSignal`, `HostCommandExited`; FD passing enabled.  
  - `SystemHelper` methods for deploy/install/uninstall/remote config/repo maintenance, plus `GetRevokefsFd`.
- **Dependencies:** Session bus and system bus D-Bus services, polkit authorization, libflatpak client behavior.
- **Integration role:** Core control plane for app lifecycle and system-wide installation operations.
- **Risks:** `Development` interface is explicitly a sandbox escape; `SystemHelper` is privileged and policy-sensitive.
- **Study notes:** Pair this XML with polkit policy and call-site checks to understand actual exposure boundaries.

### `sources/desktop/flatpak/data/org.freedesktop.impl.portal.PermissionStore.xml`
- **Purpose:** Generic portal permission database API (version 2).
- **Important symbols/configuration:** CRUD-like methods `Lookup`, `Set`, `Delete`, `SetValue`, `SetPermission`, `DeletePermission`, `List`; `Changed` signal with full entry payload.
- **Dependencies:** D-Bus, portal backend implementation, variant payload conventions (`v`, `a{sas}`).
- **Integration role:** Shared persistence backend for portal-granted app/resource permissions.
- **Risks:** Free-form strings/variants shift validation burden to callers; table/id naming conventions must stay consistent.
- **Study notes:** Inspect which portal components own each table namespace and how they validate permission strings.

### `sources/desktop/flatpak/data/org.freedesktop.portal.Documents.xml`
- **Purpose:** Document portal API (version 3) for controlled file sharing into sandboxes via document store/FUSE mount.
- **Important symbols/configuration:** Methods for mount discovery (`GetMountPoint`), import/create (`Add`, `AddNamed`, `AddFull`, `AddNamedFull`), permission control (`GrantPermissions`, `RevokePermissions`), lifecycle (`Delete`), and host-side queries (`Lookup`, `Info`, `List`); heavy FD-based APIs with explicit flags.
- **Dependencies:** D-Bus with Unix FD passing, FUSE document portal mount, app-id permission model.
- **Integration role:** Primary mechanism for sandbox-safe host file access delegation.
- **Risks:** Permission bit semantics and app-id mapping are security-critical; host-only vs sandbox-available methods must be enforced correctly.
- **Study notes:** Cross-check flag handling (`reuse_existing`, `persistent`, `as-needed-by-app`) in implementation for edge-case behavior.

### `sources/desktop/flatpak/data/org.freedesktop.portal.Flatpak.xml`
- **Purpose:** Flatpak portal interface (version 8) for sandbox-visible process spawning and app update monitoring.
- **Important symbols/configuration:**  
  - `Spawn`/`SpawnSignal` plus `SpawnStarted`/`SpawnExited`; extensive flags/options (`SANDBOX`, `NO_NETWORK`, PID exposure/sharing, `EMPTY_APP`, fd-based expose/app/usr overrides).  
  - `supports` property gates optional features.  
  - Update flow via `CreateUpdateMonitor`, `UpdateMonitor.Update`, signals `UpdateAvailable`, `Progress`.
- **Dependencies:** D-Bus, Flatpak runtime/container machinery, namespace behavior, update/install backend.
- **Integration role:** Controlled host-mediated process and update actions available to sandboxed apps.
- **Risks:** Misuse of spawn options can widen sandbox surface; version/feature negotiation (`supports`, interface version) must be honored.
- **Study notes:** Validate caller-side handling for unsupported flags/options and monitor signal sequencing assumptions.

### `sources/desktop/flatpak/data/org.freedesktop.systemd1.xml`
- **Purpose:** Minimal introspection subset for systemd manager interactions needed by this project.
- **Important symbols/configuration:** `StartTransientUnit(name, mode, properties, aux) -> job`; `JobRemoved` signal.
- **Dependencies:** systemd D-Bus API (`org.freedesktop.systemd1.Manager`), transient unit property schema.
- **Integration role:** Enables launching transient units and observing completion via job lifecycle signal.
- **Risks:** Only partial interface is defined; property correctness is delegated to callers and runtime errors are likely if malformed.
- **Study notes:** Identify where transient unit properties are composed, since this XML alone does not constrain valid keys/values.

