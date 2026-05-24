# Research: sources/base-system/networkmanager/linker-script-settings.ver

Source group: `group-003882-b20dff9c4139`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/NEWS`
- **Purpose:** Chronological release notes from `0.3.0` through `1.58` snapshot, documenting behavior/API/build changes and deprecations.
- **Important symbols/config:** Recurring keys/properties like `connection.*`, `ipv4/ipv6.*`, `main.*` config defaults, plugin/backend toggles (e.g., `wext`, `ifcfg-rh`, DHCP clients, `iwd`, OVS, CLAT, MPTCP).
- **Dependencies:** Tracks shifts between external deps/tools over time (`systemd-resolved`, `wpa_supplicant`, `libcurl`, `jansson`, `pppd`, `libbpf`, etc.).
- **Integration role:** Primary upgrade-impact map for packagers/integrators; shows when defaults changed, APIs were deprecated, and runtime behavior shifted.
- **Risks:** `1.58` is explicitly a dev snapshot (“not for production”); many entries indicate breaking/deprecated paths (e.g., WEXT disablement, `modify_system` removal), so downstream assumptions can silently drift.
- **Study notes:** Use as a migration index: focus on versions your distro jumps across and extract only entries touching enabled features/options.

### `sources/base-system/networkmanager/README.md`
- **Purpose:** High-level project orientation: goals, architecture, client tooling, docs/support links.
- **Important symbols/config:** Emphasizes D-Bus control plane, “settings services,” and user-facing tools (`nmcli`, `nmtui`, GUI clients, `nmstate`).
- **Dependencies:** Names key runtime components (`wpa_supplicant`, `pppd`, DHCP clients, `dnsmasq`, `avahi-autoipd`) and Linux kernel baseline note (`>= 5.6` for some ethtool features).
- **Integration role:** Entry document for operators/contributors; points to authoritative docs/manpages and issue workflow.
- **Risks:** Some architecture wording is historical (e.g., GNOME/GConf-era phrasing), so implementation details should be validated against current code/docs.
- **Study notes:** Treat this as conceptual context, not exact implementation spec.

### `sources/base-system/networkmanager/RELICENSE.md`
- **Purpose:** Legal tracking document for relicensing legacy GPL-2.0+ code to LGPL-2.1+.
- **Important symbols/config:** Scope anchored to commit `a3e75f...`; marks contributor/entity consent with `[Y]/[N]/[?]`.
- **Dependencies:** Depends on contributor/legal-entity attestations and contribution policy changes referenced by linked commits/mailing list.
- **Integration role:** Compliance evidence for moving code between LGPL/GPL boundaries (notably shared static libs and potential libnm code reuse).
- **Risks:** Incomplete/incorrect consent tracking can block or invalidate relicensing of specific historical code paths.
- **Study notes:** When touching old files with uncertain provenance, cross-check this record plus git history.

### `sources/base-system/networkmanager/TODO`
- **Purpose:** Design backlog and implementation sketches for substantial future work.
- **Important symbols/config:** Shutdown APIs (`nm_shutdown_wait_obj_register_object()`, timeout constants), proposed properties like `anchor-addresses`, multiple VPN/WPS/mobile behavior design ideas.
- **Dependencies:** Heavy dependence on GLib async model, D-Bus, wpa_supplicant behavior, kernel/netlink capabilities.
- **Integration role:** Captures intended architectural direction, especially around async shutdown correctness and feature gaps.
- **Risks:** This is aspirational; not guaranteed current/implemented. Some proposals are old and may conflict with present architecture.
- **Study notes:** Valuable for rationale and invariants (especially shutdown semantics), but verify with current source before coding.

### `sources/base-system/networkmanager/config-extra.h.meson`
- **Purpose:** Template for generated build-time path/config macros.
- **Important symbols/config:** `BINDIR`, `NMCONFDIR`, `NMPLUGINDIR`, `NMRUNDIR`, `PPPD_PLUGIN_DIR`, `NM_BUILD_SRCDIR`, etc.
- **Dependencies:** Populated by `meson.build` via `configure_file()`.
- **Integration role:** Provides compiled code and scripts with resolved install/runtime paths.
- **Risks:** Wrong Meson options/prefixes propagate to runtime lookup failures.
- **Study notes:** Inspect generated header in build dir when debugging path-related issues.

### `sources/base-system/networkmanager/config.h.meson`
- **Purpose:** Master C config header template for feature detection, platform capabilities, defaults, and paths.
- **Important symbols/config:** `WITH_*`, `HAVE_*`, `NM_CONFIG_DEFAULT_*`, tool paths (`IPTABLES_PATH`, `DNSMASQ_PATH`), capability macros (`HAVE_CLAT`, `WITH_NBFT`, `WITH_IWD`, etc.).
- **Dependencies:** Set by Meson compiler checks, dependency resolution, and options.
- **Integration role:** Compile-time contract controlling conditional code across daemon/tools/plugins.
- **Risks:** Mismatch between expected and generated macros causes subtle behavior drift; deprecated knobs still present can confuse packagers.
- **Study notes:** Always reason from generated `config.h`, not this template alone.

### `sources/base-system/networkmanager/linker-script-binary.ver`
- **Purpose:** Linker version script restricting symbol exports for a binary target.
- **Important symbols/config:** Exports only `_IO_stdin_used`; all others `local`.
- **Dependencies:** Used through linker flags from Meson (`--version-script`).
- **Integration role:** Reduces exported symbol surface/hardens ABI exposure.
- **Risks:** Toolchain-specific behavior; misapplication can hide required symbols and break runtime/plugin loading.
- **Study notes:** Check which targets consume this script before modifying exports.

### `sources/base-system/networkmanager/linker-script-devices.ver`
- **Purpose:** Export control script for device plugin/factory artifacts.
- **Important symbols/config:** Global export `nm_device_factory_create`; all else local.
- **Dependencies:** Dynamic loading expects this exact factory symbol.
- **Integration role:** Defines plugin entry-point ABI for device modules.
- **Risks:** Renaming/removing export breaks plugin discovery/loading.
- **Study notes:** Treat exported symbol names as ABI-stable contract points.

### `sources/base-system/networkmanager/linker-script-settings.ver`
- **Purpose:** Export control for settings plugins.
- **Important symbols/config:** Global export `nm_settings_plugin_factory`; all else local.
- **Dependencies:** Settings plugin loader relies on that symbol.
- **Integration role:** Minimal ABI surface for settings backend modules.
- **Risks:** Entry-point mismatch causes runtime plugin load failures.
- **Study notes:** Keep symbol exact across refactors and toolchain changes.

### `sources/base-system/networkmanager/lsan.suppressions`
- **Purpose:** LeakSanitizer suppression file.
- **Important symbols/config:** Single suppression `leak:OPENSSL_init_crypto`.
- **Dependencies:** Relevant when sanitizer-enabled tests hit OpenSSL one-time allocations.
- **Integration role:** Reduces known-noise in leak checks.
- **Risks:** Can mask real leaks if overbroad; currently narrow but still library-version dependent.
- **Study notes:** Re-validate when OpenSSL/toolchain versions change.

### `sources/base-system/networkmanager/meson.build`
- **Purpose:** Central build orchestration: version parsing, feature detection, dependency wiring, generated headers, subdirs/tests/install scripts.
- **Important symbols/config:** `project(version: '1.57.4-dev')`; rc/dev version normalization logic; `config_h`/`config_extra_h`; many `enable_*` gates; linker-script flags; post-install/test hooks.
- **Dependencies:** Extensive (`glib/gio`, `dbus`, `libudev`, `libndp`, optional `jansson`, `libsystemd`, `libbpf`, `libnvme`, `pppd`, `libteamdctl`, `libcurl`, etc.).
- **Integration role:** Source of truth for what gets built, defaults emitted into config headers, and packaging/install layout.
- **Risks:** High complexity and many conditional branches; distro-specific auto-detection (`ifupdown`, tool paths) can produce non-obvious behavior. Some options are deprecated but still parsed.
- **Study notes:** For any behavior question, trace: `meson_options.txt` option → `meson.build` gate/assert/default → generated `config.h` macro.

### `sources/base-system/networkmanager/meson_options.txt`
- **Purpose:** Declares all Meson configuration options and defaults.
- **Important symbols/config:** Path options, platform/auth/session options, feature toggles (`wifi`, `iwd`, `ovs`, `clat`, `nbft`), plugin toggles, DHCP/`resolv.conf` handlers, diagnostics (`tests`, `valgrind`, `more_asserts`).
- **Dependencies:** Consumed by `meson.build`; several options depend on external libs or interact (`iwd` requires `wifi`, `config_*_default` requires corresponding feature enabled).
- **Integration role:** Packager/operator interface for build-time customization.
- **Risks:** Deprecated/legacy options (`modify_system`, `wext`, `dhclient`) may appear usable but are constrained or blocked in build logic.
- **Study notes:** Use alongside `meson.build` assertions to understand valid combinations.

### `sources/base-system/networkmanager/valgrind.suppressions`
- **Purpose:** Valgrind suppression patterns for known third-party/runtime noise.
- **Important symbols/config:** Many suppressions for GLib/GObject/GDBus/NSS/loader-related leaks/params; comments note Fedora/debug-symbol sensitivity.
- **Dependencies:** Highly version- and distro-dependent stack traces.
- **Integration role:** Keeps CI/test memory checks actionable by filtering expected non-actionable reports.
- **Risks:** Stale suppressions can hide regressions or fail to match on other distros, producing false confidence or noisy failures.
- **Study notes:** Rebaseline periodically and avoid blindly copying suppressions across environments.

