# Research: sources/base-system/systemd/man/udev_monitor_new_from_netlink.xml

Source group: `group-008460-58196694922f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/udev_monitor_filter_update.xml`
- **Purpose:** Man page for libudev monitor filter APIs: add/remove/update filter rules for monitor event selection.
- **Important symbols/config:** `udev_monitor_filter_update()`, `udev_monitor_filter_remove()`, `udev_monitor_filter_add_match_subsystem_devtype()`, `udev_monitor_filter_add_match_tag()`.
- **Dependencies:** `libudev.h`, `struct udev_monitor*`; cross-references monitor creation/receive APIs.
- **Integration role:** Filter-building stage in monitor workflow before consuming uevents.
- **Risks/study notes:** Description section is missing (`XXX`), so semantics (timing, matching combination details) are underspecified; only return/error contract is explicit (`>=0` or negative errno, added in v221).

## `sources/base-system/systemd/man/udev_monitor_new_from_netlink.xml`
- **Purpose:** Documents monitor object lifecycle (create/ref/unref) for netlink-backed udev monitors.
- **Important symbols/config:** `udev_monitor_new_from_netlink(udev, name)`, `udev_monitor_ref()`, `udev_monitor_unref()`.
- **Dependencies:** Requires a valid `struct udev*`; links to filter/receive APIs.
- **Integration role:** Entry point for building monitor pipelines (create monitor, then filter/enable/read).
- **Risks/study notes:** Description is also missing; accepted `name` values are not explained here; ownership behavior is clear (`ref` returns same pointer, `unref` returns `NULL`), introduced in v221.

## `sources/base-system/systemd/man/udev_monitor_receive_device.xml`
- **Purpose:** Documents receiving events and monitor I/O setup helpers.
- **Important symbols/config:** `udev_monitor_receive_device()`, `udev_monitor_enable_receiving()`, `udev_monitor_set_receive_buffer_size()`, `udev_monitor_get_fd()`, `udev_monitor_get_udev()`.
- **Dependencies:** `libudev` monitor object and device object reference management.
- **Integration role:** Runtime event loop interface (`get_fd()` + poll/epoll + `receive_device()`).
- **Risks/study notes:** Caller must unref returned `udev_device*`; negative errno usage requires proper error handling; no textual behavior details beyond return values (added in v221).

## `sources/base-system/systemd/man/udev_new.xml`
- **Purpose:** Core libudev context lifecycle documentation.
- **Important symbols/config:** `udev_new()`, `udev_ref()`, `udev_unref()`.
- **Dependencies:** Base prerequisite for all other libudev objects.
- **Integration role:** Root context object from which enumerate/device/monitor flows are built.
- **Risks/study notes:** Opaque object with refcount semantics; misuse usually means leaks or use-after-free; APIs documented as introduced in v221.

## `sources/base-system/systemd/man/udevadm.xml`
- **Purpose:** Main operational/admin CLI reference for udev (`info`, `trigger`, `settle`, `control`, `monitor`, `test`, `verify`, `cat`, `wait`, `lock`).
- **Important symbols/config:** Large command surface with many filters/matchers, JSON modes, and version-tagged options via `version-info.xml`.
- **Dependencies:** `systemd-udevd`, udev database/rules, sysfs/devfs paths, related man pages (`udev(7)`, `udev.conf(5)`).
- **Integration role:** Day-2 operations, debugging, coldplug replay, and rule verification around udev daemon behavior.
- **Risks/study notes:** Output is for humans and may change; special warnings matter (`--initialized-nomatch` boot-safety caveat, `control --exit` interacts with `Restart=always`); command-specific OR/AND matcher semantics are easy to misread.

## `sources/base-system/systemd/man/uki.conf.example`
- **Purpose:** Example config for `ukify` signing policy.
- **Important symbols/config:** `[UKI]` with `SecureBootPrivateKey=`/`SecureBootCertificate=` and two `[PCRSignature:*]` blocks with `Phases=`, `PCRPrivateKey=`, `PCRPublicKey=`.
- **Dependencies:** Key material paths in `/etc/kernel/` and `/etc/systemd/`.
- **Integration role:** Template consumed by `ukify genkey/build` and commonly by kernel install workflows.
- **Risks/study notes:** Private key path hygiene/permissions are critical; phase grouping demonstrates separate trust policies.

## `sources/base-system/systemd/man/ukify.xml`
- **Purpose:** Full reference for building, signing, inspecting Unified Kernel Images and related artifacts.
- **Important symbols/config:** Verbs `build`, `genkey`, `inspect`; `[UKI]` and `[PCRSignature:*]` settings; SecureBoot + PCR policy/signature options; profile/pcrsig join flows.
- **Dependencies:** `systemd-stub`, `systemd-measure`, signing tools (`sbsign`/`pesign`/`systemd-sbsign`), OpenSSL engine/provider support, optional firmware/QEMU context.
- **Integration role:** Central tool in modern UKI-based boot pipelines, including `kernel-install` plugin usage (`60-ukify.install` noted in examples).
- **Risks/study notes:** Ordering/cardinality constraints (e.g., repeated `--phases` vs `--pcr-private-key`) are strict; disabling `.osrel` harms tool recognition; key/cert handling and signing backend selection are operationally sensitive.

## `sources/base-system/systemd/man/ukify_hwid.json.example`
- **Purpose:** Example JSON schema payload for `HWIDs=`/`--hwids=`.
- **Important symbols/config:** Keys: `type`, `name`, `compatible`, `hwids` (UUID array).
- **Dependencies:** Referenced by `ukify` HWID section processing.
- **Integration role:** Device identity mapping for automatically selectable DeviceTree scenarios.
- **Risks/study notes:** Example-only file; producers should validate UUID format and expected keys.

## `sources/base-system/systemd/man/unit-states.xml`
- **Purpose:** Reusable table fragment defining unit ACTIVE states.
- **Important symbols/config:** States like `active`, `inactive`, `failed`, `activating`, `deactivating`, `maintenance`, `reloading`, `refreshing`.
- **Dependencies:** Included by other man pages via DocBook include mechanisms.
- **Integration role:** Canonical glossary for state meanings in systemd docs.
- **Risks/study notes:** ACTIVE state is coarse; readers must not conflate with SUB states when diagnosing behavior.

## `sources/base-system/systemd/man/updatectl.xml`
- **Purpose:** CLI reference for controlling `systemd-sysupdated` updates/features.
- **Important symbols/config:** Commands `list/check/update/vacuum/features/enable/disable`; options `--offline`, `--now`, `--reboot`, host selector include.
- **Dependencies:** Conditional build (`ENABLE_SYSUPDATED`), `systemd-sysupdated.service`, sysupdate config and D-Bus API.
- **Integration role:** User/admin frontend for transactional system update targets and optional features.
- **Risks/study notes:** Human-oriented output explicitly unstable; machine consumers should use `org.freedesktop.sysupdate1`; `--reboot` semantics depend on command success path.

## `sources/base-system/systemd/man/user-system-options.xml`
- **Purpose:** Shared option fragment for manager-target selection (`--user`, `--system`, `--host`, `--machine`, `--capsule`).
- **Important symbols/config:** IDs (`user`, `system`, `host`, `machine`, `capsule`) for xpointer inclusion.
- **Dependencies:** Reused by many man pages; remote modes rely on SSH/machine manager.
- **Integration role:** Documentation normalization across tools that can target local/remote/system/user managers.
- **Risks/study notes:** Host/machine syntax is dense (user@host:port/container, IPv6 brackets); easy source of operator error.

## `sources/base-system/systemd/man/user@.service.xml`
- **Purpose:** Explains system units that instantiate per-user service managers and runtime directories.
- **Important symbols/config:** `user@UID.service`, `user-runtime-dir@UID.service`, `systemd-user-runtime-dir`, `user-UID.slice`.
- **Dependencies:** PID1 systemd, logind/pam integration, cgroup slice hierarchy.
- **Integration role:** Defines how user sessions, user managers, and session scopes are organized and resource-scoped.
- **Risks/study notes:** Resource controls can be applied at multiple levels (`user.slice`, `user-UID.slice`, session scopes); wrong layer can cause unexpected throttling.

## `sources/base-system/systemd/man/userdbctl.xml`
- **Purpose:** CLI for querying users/groups/memberships across NSS, Varlink, and JSON drop-in providers.
- **Important symbols/config:** Commands `user`, `group`, `users-in-group`, `groups-of-user`, `services`, `ssh-authorized-keys`, `load-credentials`; rich source-filter options.
- **Dependencies:** `systemd-userdbd`, `nss-systemd`, optional `systemd-homed`, varlink APIs, `/etc|run|usr/lib/userdb/`.
- **Integration role:** Inspection and integration utility bridging classic account DB and JSON record ecosystem.
- **Risks/study notes:** Output mode affects field visibility (JSON can expose sensitive auth fields); chaining external commands for SSH keys expands attack surface if misconfigured.

## `sources/base-system/systemd/man/varlinkctl.xml`
- **Purpose:** General-purpose Varlink introspection/invocation CLI.
- **Important symbols/config:** Commands `info`, `list-interfaces`, `list-methods`, `introspect`, `call`, `serve`, `list-registry`, `validate-idl`; call modifiers (`--more`, `--oneway`, `--upgrade`, `--exec`, `--push-fd`, timeout, graceful errors).
- **Dependencies:** Varlink transport/address schemes (`unix:`, `exec:`, `ssh-unix:`, `ssh-exec:`), `/run/varlink/registry/`.
- **Integration role:** Debugging and automation tool around systemd Varlink services, including protocol-upgrade proxy patterns.
- **Risks/study notes:** Option incompatibilities are nontrivial (notably around `--upgrade`); default timeout (45s) can break long streams unless adjusted.

## `sources/base-system/systemd/man/vconsole.conf.xml`
- **Purpose:** Configuration reference for virtual console keymap/font setup.
- **Important symbols/config:** `/etc/vconsole.conf`; `KEYMAP`, `KEYMAP_TOGGLE`, `FONT`, `FONT_MAP`, `FONT_UNIMAP`; kernel cmdline overrides (`vconsole.*`).
- **Dependencies:** Applied by udev rule `90-vconsole.rules`; managed by `systemd-localed`/`localectl`; EFI LoaderKeyboardLayout fallback.
- **Integration role:** Early-boot console localization path.
- **Risks/study notes:** Override precedence (credentials/file/cmdline/EFI fallback) can surprise users; `KEYMAP=@kernel` intentionally disables explicit load.

## `sources/base-system/systemd/man/veritytab.xml`
- **Purpose:** Boot-time configuration format for dm-verity protected block devices.
- **Important symbols/config:** `/etc/veritytab` line schema and extensive option set (hash/superblock/FEC/recovery behavior/signature/network/initrd/TPM2 measurement).
- **Dependencies:** `systemd-veritysetup-generator`, `systemd-veritysetup@.service`, kernel dm-verity support, `veritysetup`.
- **Integration role:** Generator-driven conversion from declarative verity entries into units during boot/reload.
- **Risks/study notes:** Several options reduce integrity guarantees (`ignore-corruption`, `check-at-most-once`); `_netdev`/mount dependencies can create boot ordering issues if inconsistent with `fstab`.

## `sources/base-system/systemd/man/version-info.xml`
- **Purpose:** Centralized reusable version annotation snippets (`Added in version X`).
- **Important symbols/config:** IDs `v183`…`v264` for xpointer includes.
- **Dependencies:** Included across many man pages/options.
- **Integration role:** Keeps feature/version tagging consistent and DRY in docs.
- **Risks/study notes:** Missing/incorrect IDs would silently misstate version history across many pages.

## `sources/base-system/systemd/man/vpick.xml`
- **Purpose:** Small reusable text fragment explaining `.v/` versioned directory support.
- **Important symbols/config:** Two include IDs: `image` and `directory`.
- **Dependencies:** References `systemd.v(7)`.
- **Integration role:** Shared wording for tools accepting image/directory paths.
- **Risks/study notes:** Minimal fragment; depends on reader knowing `systemd.v` semantics.

## `sources/base-system/systemd/man/vtable-example.c`
- **Purpose:** Example sd-bus service demonstrating vtable macros, methods/signals/properties, and userdata offsets.
- **Important symbols/config:** `object` struct, `method()` callback, `sd_bus_vtable` entries (`SD_BUS_METHOD*`, `SD_BUS_SIGNAL*`, `SD_BUS_WRITABLE_PROPERTY`), object registration and name request.
- **Dependencies:** `libsystemd` `sd-bus`, GCC cleanup attribute usage.
- **Integration role:** Teaching/reference artifact for D-Bus service implementation style in systemd.
- **Risks/study notes:** Example has production caveats: unchecked `sd_bus_default()` return, infinite loop makes cleanup/release path unreachable, error handling returns generic `0/1` instead of richer D-Bus errors.

## `sources/base-system/systemd/man/vtable-example.xml`
- **Purpose:** D-Bus introspection XML example corresponding to the vtable example service.
- **Important symbols/config:** Standard interfaces (`Peer`, `Introspectable`, `Properties`) plus `org.freedesktop.systemd.VtableExample`.
- **Dependencies:** D-Bus introspection schema.
- **Integration role:** Demonstrates what clients might discover via introspection.
- **Risks/study notes:** Content appears partial vs C vtable (e.g., not all methods/signals shown), so treat as illustrative, not exhaustive API contract.

## `sources/base-system/systemd/man/yubikey-crypttab.sh`
- **Purpose:** Procedural example script for enrolling a YubiKey PIV token for LUKS/crypttab unlock.
- **Important symbols/config:** `ykman piv reset/generate-key/generate-certificate`, `systemd-cryptenroll`, `systemd-cryptsetup attach`, `udevadm info`, append to `/etc/crypttab`, initramfs regeneration.
- **Dependencies:** YubiKey Manager, systemd cryptsetup tools, distro-specific initramfs tooling (`dracut` or `update-initramfs`).
- **Integration role:** Practical bridge from token provisioning to persistent early-boot unlock configuration.
- **Risks/study notes:** Highly destructive first step (`ykman piv reset`); device placeholders and direct file append are unsafe without careful replacement/validation; should be treated as guided example, not copy-paste for production.

