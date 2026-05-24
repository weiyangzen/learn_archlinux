# Research: sources/base-system/systemd/src/hostname/org.freedesktop.hostname1.service

Source group: `group-008651-a005e0161b37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/hostname/hostnamectl.c`

- **Purpose**
  - CLI frontend (`hostnamectl`) for querying/updating hostname and related machine metadata via D-Bus (`org.freedesktop.hostname1`), with optional JSON output.
- **Important symbols / config**
  - Global CLI state: `arg_transport`, `arg_host`, `arg_static`, `arg_transient`, `arg_pretty`, `arg_json_format_flags`.
  - `StatusInfo` aggregates all displayed fields.
  - Key flows: `verb_show_status()`, `show_all_names()`, `verb_set_hostname()`, `verb_get_or_set_tags()`, `parse_argv()`, `run()`.
  - Uses `Describe` method for JSON mode; otherwise maps many individual properties/methods.
- **Dependencies**
  - Heavy reliance on systemd bus helpers (`bus_call_method`, `bus_map_all_properties`, `bus_get_property`) and table/json formatting utilities.
  - Polkit agent is opened client-side for interactive auth prompts.
- **Integration role**
  - User-facing tool that orchestrates hostname/machine-info operations, including fallback handling for older `hostnamed` versions and read-only filesystem hints.
- **Risks / edge cases**
  - Partial update behavior: in implicit mode, pretty/static can fail (e.g., RO FS) while transient still applies; return path preserves non-zero status but state may be mixed.
  - Compatibility branches for unknown properties/methods can hide backend capability differences.
  - Unicode glyph rendering for chassis is cosmetic and terminal-dependent.
- **Study notes**
  - Good example of systemd CLI pattern: `VERB(...)` dispatch + `OptionParser`.
  - Note how “pretty hostname” path sanitizes/normalizes static hostname only when pretty is also being set.

---

## `sources/base-system/systemd/src/hostname/hostnamed.c`

- **Purpose**
  - `systemd-hostnamed` daemon implementing D-Bus/Varlink APIs for hostname state, machine info, hardware metadata, and synthesized system description.
- **Important symbols / config**
  - `HostProperty` enum indexes cached properties (`Context.data[]`) for selective invalidation.
  - Cache loaders: `context_read_etc_hostname()`, `context_read_machine_info()`, `context_read_os_release()`.
  - Mutators: `method_set_hostname`, `method_set_static_hostname`, `set_machine_info`, `method_set_tags`.
  - Metadata readers/fallbacks: DMI/ACPI/device-tree helpers; `fallback_chassis_*`, `context_fallback_icon_name`.
  - Unified JSON response: `build_describe_response()` used by D-Bus `Describe` and Varlink `io.systemd.Hostname.Describe`.
- **Dependencies**
  - Core libs: `sd-bus`, `sd-event`, `sd-varlink`, `sd-device`, polkit async verification, many systemd utility modules.
  - Filesystem state: `/etc/hostname`, `/etc/machine-info`, `/etc|/usr/lib/os-release`, sysfs/proc firmware data.
- **Integration role**
  - Source of truth backend for `hostnamectl`; exports `org.freedesktop.hostname1` object and varlink socket; updates kernel hostname and persisted config files.
  - Emits D-Bus property change notifications after successful writes.
- **Risks / edge cases**
  - Hardware/firmware fields are best-effort and often absent; behavior intentionally tolerant.
  - Security-sensitive fields (product UUID, serial) are polkit-gated; privilege result changes JSON payload completeness.
  - Cache invalidation depends on inode stat checks; direct file edits are eventually picked up, but race windows exist around concurrent writes.
  - Input validation differs by field (strict hostname validation with wildcard substitution vs looser human-readable fields).
- **Study notes**
  - Strong reference for async polkit pattern (`bus_verify_polkit_async_full` returning 0/1).
  - Vtable demonstrates mixed property styles: direct cached offsets, computed getters, const vs emits-change semantics.

---

## `sources/base-system/systemd/src/hostname/meson.build`

- **Purpose**
  - Build/install definition for hostname components.
- **Important symbols / config**
  - Feature gate: `ENABLE_HOSTNAMED`.
  - Builds two binaries: `systemd-hostnamed` (libexec, dbus-enabled) and `hostnamectl` (public executable).
  - Installs D-Bus config/service and polkit policy files.
- **Dependencies**
  - Tied to Meson templates (`libexec_template`, `executable_template`) and global install dirs (`dbuspolicydir`, `dbussystemservicedir`, `polkitpolicydir`).
- **Integration role**
  - Connects source files with runtime policy/activation metadata deployment.
- **Risks / edge cases**
  - If `ENABLE_HOSTNAMED` is off, all hostname daemon/client artifacts here are skipped.
- **Study notes**
  - Useful entry point to understand packaging/runtime file placement.

---

## `sources/base-system/systemd/src/hostname/org.freedesktop.hostname1.conf`

- **Purpose**
  - D-Bus daemon policy file controlling name ownership and message routing for `org.freedesktop.hostname1`.
- **Important symbols / config**
  - `root` policy: allowed to own service name and send/receive.
  - `default` context: allowed to send to and receive from the service.
- **Dependencies**
  - Consumed by system bus configuration loader.
- **Integration role**
  - Enables broad client access to call/query hostnamed while restricting name ownership to root.
- **Risks / edge cases**
  - Authorization is not enforced here for privileged actions; that is deferred to polkit checks in daemon methods.
- **Study notes**
  - Clear separation: D-Bus transport permission vs operation-level authorization.

---

## `sources/base-system/systemd/src/hostname/org.freedesktop.hostname1.policy`

- **Purpose**
  - Polkit action definitions for privileged hostnamed operations.
- **Important symbols / config**
  - Actions: set hostname/static/machine-info, get product UUID, get hardware serial, get description.
  - Defaults all set to `auth_admin_keep` for active/inactive/any.
  - `set-static-hostname` implies `set-hostname` and `set-machine-info`.
- **Dependencies**
  - Referenced by polkit during daemon-side `bus_verify_polkit_async*` checks.
- **Integration role**
  - Central authorization contract between desktop/session auth agents and hostnamed.
- **Risks / edge cases**
  - “keep” semantics may allow repeated operations without re-prompt within polkit retention window.
  - Policy changes can materially alter system mutability/privacy exposure.
- **Study notes**
  - Action IDs map directly to strings used in `hostnamed.c`; mismatches would break auth flow.

---

## `sources/base-system/systemd/src/hostname/org.freedesktop.hostname1.service`

- **Purpose**
  - D-Bus service activation descriptor for `org.freedesktop.hostname1`.
- **Important symbols / config**
  - `Name=org.freedesktop.hostname1`
  - `SystemdService=dbus-org.freedesktop.hostname1.service`
  - `Exec=/bin/false` (delegates activation to systemd unit rather than direct dbus-daemon exec path).
- **Dependencies**
  - Requires matching systemd unit alias and daemon binary installation.
- **Integration role**
  - Bridges D-Bus name requests to systemd-managed service startup under root.
- **Risks / edge cases**
  - If systemd unit aliasing is broken, D-Bus activation fails despite presence of this file.
- **Study notes**
  - `Exec=/bin/false` is intentional in systemd-managed D-Bus activation setups.

