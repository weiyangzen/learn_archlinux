# Research: sources/base-system/networkmanager/tools/generate-docs-nm-settings-docs-merge.py

Source group: `group-004158-a99dc31ddb7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/tools/check-compare-generated.sh`
- **Purpose:** Fails when a generated artifact differs from its committed counterpart.
- **Important symbols/config:** `NMTST_NO_CHECK_SETTINGS_DOCS` bypasses check; `NM_TEST_REGENERATE=1` auto-copies generated file over committed file.
- **Dependencies:** POSIX `sh`, `cmp`, `cp`.
- **Integration role:** Guardrail in docs/codegen workflows to keep generated files in sync in CI/local tests.
- **Risks:** Silent overwrite when regenerate mode is enabled; typo in variable name `f_commited` is harmless but easy to propagate.
- **Study notes:** Minimal compare/copy pattern reused across project checks.

### FILE: `sources/base-system/networkmanager/tools/check-config-options.sh`
- **Purpose:** Cross-validates config keys/defaults between source and documentation.
- **Important symbols/config:** Extracts `NM_CONFIG_KEYFILE_KEY_*` and `NM_CON_DEFAULT*`; checks `nm-config.c`, `nm-config.h`, and `man/NetworkManager.conf.xml`.
- **Dependencies:** `bash`, `awk`, `grep`, `sed`, `find`, process substitution.
- **Integration role:** Ensures runtime-supported options and connection defaults are documented accurately.
- **Risks:** Regex/format coupling is strict; minor formatting changes can trigger false positives.
- **Study notes:** Three-way validation: missing supported options, missing man defaults, extra man defaults.

### FILE: `sources/base-system/networkmanager/tools/check-docs.sh`
- **Purpose:** Verifies docs include all expected D-Bus and libnm API pieces.
- **Important symbols/config:** `word_regex`, `same_lines`, `libnm_headers`; compares include lists in XML docs vs introspection/header-derived sets.
- **Dependencies:** `bash`, `sed`, `awk`, `grep`, `diff`, filesystem layout assumptions.
- **Integration role:** CI quality gate for docs completeness against public API surfaces.
- **Risks:** Fragile against XML formatting/layout shifts; relies on exact include path patterns.
- **Study notes:** Performs three major consistency checks (D-Bus XML includes, libnm class docs, public header docs).

### FILE: `sources/base-system/networkmanager/tools/check-exports.sh`
- **Purpose:** Compares library-exported symbols with linker script declarations.
- **Important symbols/config:** `PATTERN="_ANCHOR_"` prevents partial grep matches; `get_syms` vs `get_syms_from_def`.
- **Dependencies:** `sh`, `nm`, `sed`, `grep`, `sort`, `mktemp`, `nl`.
- **Integration role:** ABI/export correctness check for shared library packaging.
- **Risks:** Parser expects specific `.def/.ver` formatting (tab/semicolon patterns).
- **Study notes:** Runs both directions: unexpected exports and missing actual exports.

### FILE: `sources/base-system/networkmanager/tools/check-gitlab-ci.sh`
- **Purpose:** Ensures `.gitlab-ci.yml` matches `ci-fairy` generated template.
- **Important symbols/config:** `NMTST_SKIP_CHECK_GITLAB_CI=1` disables; `NM_TEST_REGENERATE=1` rewrites file.
- **Dependencies:** `bash`, `readlink`, `ci-fairy`, `diff`.
- **Integration role:** Prevents drift between authored and generated CI definitions.
- **Risks:** Skips check when `ci-fairy` missing, so local environments may miss drift.
- **Study notes:** Handles source tarball/non-git checkouts gracefully.

### FILE: `sources/base-system/networkmanager/tools/check-nm-autoptr.sh`
- **Purpose:** Validates `nm-autoptr.h` has cleanup macros for public setting/device types.
- **Important symbols/config:** Looks for `G_DEFINE_AUTOPTR_CLEANUP_FUNC(..., g_object_unref)` entries.
- **Dependencies:** `bash`, `sed`, `grep`, `sort`.
- **Integration role:** Maintains ergonomic/safe GLib autoptr support in public API.
- **Risks:** Text-pattern based; can break on macro style/format changes.
- **Study notes:** Explicitly skips non-object capability enums that match `NMDevice*` naming.

### FILE: `sources/base-system/networkmanager/tools/check-tree.sh`
- **Purpose:** Asserts selected duplicated source/header pairs are byte-identical.
- **Important symbols/config:** `check_cmp` with `cmp` then `diff` for diagnostics.
- **Dependencies:** `bash`, `cmp`, `diff`.
- **Integration role:** Enforces sync between mirrored implementation/header files across subcomponents.
- **Risks:** Intentional divergence would require script updates.
- **Study notes:** Very targeted, hard-coded file pairs.

### FILE: `sources/base-system/networkmanager/tools/check-vapi.sh`
- **Purpose:** Checks Vala metadata (`NM-1.0.metadata`) covers setting/device symbols.
- **Important symbols/config:** Matches `NM_SETTING_*_SETTING_NAME`; validates `DEVICE_*_* parent=` entries.
- **Dependencies:** `bash`, `grep`, `sed`.
- **Integration role:** Keeps VAPI bindings aligned with C public headers.
- **Risks:** One-device-per-header assumption (`test ${#D[@]} = 1`) is strict.
- **Study notes:** Fails fast on omissions in bindings metadata.

### FILE: `sources/base-system/networkmanager/tools/create-exports-NetworkManager.sh`
- **Purpose:** Generates `src/core/NetworkManager.ver` from unresolved plugin symbol usage.
- **Important symbols/config:** Scans `NetworkManager-all-sym` and plugin `.so` undefined refs; `NM_BUILD_NO_CREATE_EXPORTS` toggles build-time behavior.
- **Dependencies:** `bash`, `nm`, `find`, `grep`, `sed`, `sort`.
- **Integration role:** Automates linker version script for daemon/plugin symbol contracts.
- **Risks:** Output depends on build configuration and plugin set; can vary with asserts/options.
- **Study notes:** Supports print-only, `update`, and `--called-from-build` modes.

### FILE: `sources/base-system/networkmanager/tools/debug-helper.py`
- **Purpose:** CLI helper to change runtime logging levels for NM, ModemManager, and wpa_supplicant via D-Bus.
- **Important symbols/config:** `--nm/--mm/--wpa`, `--domains`; toggles WPA `DebugTimestamp`.
- **Dependencies:** Python, `dbus`, system bus services/interfaces.
- **Integration role:** Developer/test troubleshooting utility.
- **Risks:** No robust error handling for missing services/interfaces; assumes legacy ModemManager path.
- **Study notes:** Useful quick path for dynamic log verbosity changes without restarting daemons.

### FILE: `sources/base-system/networkmanager/tools/enums-to-docbook.pl`
- **Purpose:** Converts enum gtk-doc comments + enum values into DocBook refentry XML.
- **Important symbols/config:** `inc()` preserves numeric formatting; `fmt()` does limited gtk-doc link conversion; enforces doc/value completeness.
- **Dependencies:** Perl, strict input formatting, header enum/comment conventions.
- **Integration role:** Documentation generation for stable enum API/reference content.
- **Risks:** Parser is intentionally strict; unexpected comment/enum patterns hard-fail.
- **Study notes:** Handles `_LAST` sentinel filtering and explicit/implicit enum value progression.

### FILE: `sources/base-system/networkmanager/tools/generate-docs-nm-property-infos.py`
- **Purpose:** Extracts structured property docs embedded in C comments and emits XML by setting/property.
- **Important symbols/config:** `---<tag>--- ... ---end---` comment blocks; keyword schema (`property`, `description`, `description-docbook`, etc.); enum expansion from GIR.
- **Dependencies:** Python stdlib (`xml.etree`, `re`, `collections`), GIR XML input, source tree conventions.
- **Integration role:** Core generator for settings property documentation used by downstream doc/render steps.
- **Risks:** Very strict formatting/indentation rules; duplicate property or malformed tags fail build.
- **Study notes:** Includes built-in tests; supports special handling for `nm-setting-ip-config` mapping to `ipv4`/`ipv6`.

### FILE: `sources/base-system/networkmanager/tools/generate-docs-nm-settings-docs-gir.py`
- **Purpose:** Builds NM settings/property docs XML from GIR introspection and GI runtime types.
- **Important symbols/config:** `dbus_type_name_map`, constant expansion, deprecation extraction, target-specific formatting (`nmcli`, `dbus`, etc.).
- **Dependencies:** Python, `gi.repository` (`NM`, `GObject`), GIR XML file.
- **Integration role:** Produces normalized, type-rich docs from authoritative introspection metadata.
- **Risks:** Runtime GI availability required; doc cleanup regexes can over/under-strip certain prose.
- **Study notes:** Merges base `Setting`, per-setting, and IPConfig inherited property docs.

### FILE: `sources/base-system/networkmanager/tools/generate-docs-nm-settings-docs-merge.py`
- **Purpose:** Merges multiple `nm-setting-docs` XML inputs into one ordered output.
- **Important symbols/config:** `_setting_name_order` canonicalizes section order; `--only-properties-from` limits emitted set.
- **Dependencies:** Python stdlib XML parsing/writing.
- **Integration role:** Aggregation stage combining generated docs from different sources/targets.
- **Risks:** Assumes paired `<description>` + `<description-docbook>` when either exists; missing pair throws.
- **Study notes:** Attribute precedence is first non-empty value among inputs.

### FILE: `sources/base-system/networkmanager/tools/generate-docs-settings-docs.py`
- **Purpose:** Converts settings docs XML into C macro definitions for translatable property descriptions.
- **Important symbols/config:** Emits `#define DESCRIBE_DOC_NM_SETTING_<SETTING>_<PROP> N_("...")`.
- **Dependencies:** Python stdlib XML, regex.
- **Integration role:** Bridges XML docs into C-side description constants.
- **Risks:** `escape_quotes()` currently no-op style; quote handling could be fragile for special content.
- **Study notes:** Simple flattening: strips newlines/leading spaces from descriptions.

### FILE: `sources/base-system/networkmanager/tools/meson-dist-data.sh`
- **Purpose:** Builds docs/man outputs and copies them into Meson dist tree.
- **Important symbols/config:** Requires `MESON_DIST_ROOT`, `MESON_BUILD_ROOT`; optional `--build-root`.
- **Dependencies:** `bash`, `ninja`, `cp`.
- **Integration role:** Packaging/distribution helper to include generated docs/manpages in release tarballs.
- **Risks:** Hard fails if required dirs/targets missing.
- **Study notes:** Copies built HTML docs and man sections `*.[1-8]`.

### FILE: `sources/base-system/networkmanager/tools/meson-post-install.sh`
- **Purpose:** Post-install setup: aliases, directory creation/permissions, manpage links, optional cloud/ifcfg hooks.
- **Important symbols/config:** Positional args define install paths and feature toggles (`enable_man`, `enable_ifcfg_rh`, `enable_nm_cloud_setup`, `install_systemdunitdir`); respects `DESTDIR`.
- **Dependencies:** `sh`, `mkdir`, `chmod`, `ln`.
- **Integration role:** Final filesystem shaping after installation.
- **Risks:** Link creation assumes target files exist when toggles enabled.
- **Study notes:** Security-sensitive permissions set explicitly (`0700` state dir, `0755` config dirs).

### FILE: `sources/base-system/networkmanager/tools/nm-in-container`
- **Purpose:** End-to-end Podman workflow for reproducible NM dev/test container (build/run/exec/journal/reset/clean).
- **Important symbols/config:** `BASE_IMAGE`, `CONTAINER_NAME_*`, optional bind mounts via `.git` marker symlinks, generated container data files.
- **Dependencies:** `bash`, `podman`, `dnf`, Python/pip in guest image, local NM repo structure.
- **Integration role:** Developer/CI-like sandbox for building/testing NetworkManager with rich package set.
- **Risks:** Heavy privileged container usage; large dependency surface; distro/package drift.
- **Study notes:** Dynamically generates Containerfile and extensive bind mounts for host workflow continuity.

### FILE: `sources/base-system/networkmanager/tools/nm-in-vm`
- **Purpose:** VM-based NM dev/test environment automation via libvirt/guestfs (build/run/exec/stop/reexec/clean).
- **Important symbols/config:** `VM`, `OS_VERSION`, `RAM`, `IMAGE_SIZE`, `HOST_BRIDGE`, optional NM-CI shared dir.
- **Dependencies:** `virsh`, `virt-builder`, `virt-install`, `ssh`, distro package managers.
- **Integration role:** Alternative to containers for kernel/network-stack-realistic testing.
- **Risks:** High host dependency/setup complexity; networking/share behavior differs by distro (noted CentOS Stream limitation).
- **Study notes:** Builds preconfigured guest with NM tooling, debug packages, and shared source mounts.

### FILE: `sources/base-system/networkmanager/tools/nm-to-rhcos`
- **Purpose:** Builds/pushes layered RHCOS image replacing NM packages from Copr.
- **Important symbols/config:** `--nm-copr`, `--base`, `--registry`, `--tag`; generates `Containerfile` using `rpm-ostree override replace`.
- **Dependencies:** `bash`, `podman`, registry auth (`pull-secret`), access to quay.
- **Integration role:** Experimental/deployment utility for testing NM builds on OpenShift/RHCOS nodes.
- **Risks:** `set -x` leaks command details; minimal validation for required args; pushes images directly.
- **Study notes:** Script includes operator-level MachineConfig usage context in comments.

### FILE: `sources/base-system/networkmanager/tools/run-nm-test.sh`
- **Purpose:** Unified test launcher with optional D-Bus session setup and valgrind execution.
- **Important symbols/config:** `NMTST_USE_VALGRIND`, `NMTST_LAUNCH_DBUS`, `NMTST_SET_DEBUG`, sanitizer options (`NM_TEST_ASAN_OPTIONS`, etc.); supports `--called-from-make`.
- **Dependencies:** `bash`, test binary, optional `dbus-run-session`/`dbus-launch`, `valgrind`.
- **Integration role:** Core test wrapper used both manually and by build system.
- **Risks:** Complex mode matrix; env-var interplay can be confusing; valgrind log heuristics may hide/retain warnings unexpectedly.
- **Study notes:** Handles GI/LD path exports from build dir and standardized exit semantics (including skip code `77`).

### FILE: `sources/base-system/networkmanager/tools/test-cloud-meta-mock.py`
- **Purpose:** Mock HTTP metadata service for cloud-provider tests (aliyun/azure/ec2/gcp).
- **Important symbols/config:** `DEFAULT_RESOURCES`, `--empty`, runtime config endpoints under `/.nmtest/*`, optional systemd socket activation (`LISTEN_FDS`).
- **Dependencies:** Python stdlib `http.server`, sockets.
- **Integration role:** Deterministic fixture service for `nm-cloud-setup` and related tests.
- **Risks:** No auth/security (test-only); mutable in-memory state can affect test isolation if reused.
- **Study notes:** Supports PUT/DELETE-driven scenario mutation and provider filtering.

### FILE: `sources/base-system/networkmanager/tools/test-networkmanager-service.py`
- **Purpose:** Full-featured fake NetworkManager D-Bus service for libnm/client integration tests.
- **Important symbols/config:** Large object model (`NetworkManager`, `Settings`, `Connection`, `Device` variants, `ActiveConnection`, `ObjectManager`, `AgentManager`), many D-Bus interface/property constants, deterministic random helpers, error mapping (`BusErr`).
- **Dependencies:** Python, `dbus`, `gi.repository` (`NM`, `GLib`, `GObject`), session bus main loop.
- **Integration role:** Test harness backend emulating NM behavior, state changes, connection lifecycle, IP/DHCP objects, Wi-Fi APs, secrets flow.
- **Risks:** Size/complexity increases maintenance burden; behavior is approximation of real daemon and can diverge; strict type/signature conversions can fail noisily.
- **Study notes:** Key entry points for tests are IFACE_TEST methods (`AddObj`, `SetProperties`, connection/device mutation APIs). Seed/env hooks improve reproducibility.

### FILE: `sources/base-system/networkmanager/tools/test-sudo-wrapper.sh`
- **Purpose:** Wrapper to re-run a command under `sudo` for tests requiring privilege.
- **Important symbols/config:** `NMTST_SUDO_NO_CALL_SELF` toggles direct `sudo CMD` vs self-reinvoke with `sudo -E`.
- **Dependencies:** `bash`, `sudo`.
- **Integration role:** Consistent privilege escalation helper in test scripts.
- **Risks:** Preserving environment with `-E` may leak unexpected vars into privileged context.
- **Study notes:** Simple three-branch flow: already-root, direct sudo, or recursive wrapper call.

