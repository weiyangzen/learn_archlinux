# Research: sources/base-system/systemd/src/udev/generate-keyboard-keys-gperf.sh

Source group: `group-008867-bfe16495e3c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/udev/fuzz-udev-rule-parse-value.c`
- **Purpose:** LibFuzzer harness for `udev_rule_parse_value()` parsing logic.
- **Important symbols/config:** `LLVMFuzzerTestOneInput`, sentinel pointers (`0x12345678`, `0x87654321`) to verify out-params are unchanged on failure.
- **Dependencies:** `fuzz.h`, `alloc-util.h`, `udev-rules.h`.
- **Integration role:** Guards parser safety/contracts used by udev rules parsing.
- **Risks:** Assertion `endpos > str + 1` encodes a strict success invariant; parser behavior changes may break fuzz test expectations.
- **Study notes:** Good reference for API contract: failure must not mutate output pointers.

### `sources/base-system/systemd/src/udev/fuzz-udev-rules.c`
- **Purpose:** Fuzzes full udev rules file parsing from arbitrary bytes.
- **Important symbols/config:** `outside_size_range(..., 65536)`, `udev_rules_new(RESOLVE_NAME_EARLY)`, accepts only `>=0` or `-ENOBUFS`.
- **Dependencies:** temp file helpers, `conf_file_new`, `udev_rules_parse_file`.
- **Integration role:** Validates parser robustness and bounded failure behavior for file-level rule input.
- **Risks:** Only one expected failure class (`-ENOBUFS`) is allowed; parser may gain other legitimate errors later.
- **Study notes:** Useful for understanding parser entrypoint: `udev_rules_parse_file(rules, ConfFile*, extra_checks, ret)`.

### `sources/base-system/systemd/src/udev/fuzz-udev-rules.options`
- **Purpose:** LibFuzzer runtime config for rules fuzz target.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** Consumed by fuzzing infra, not code.
- **Integration role:** Aligns corpus input size with harness’s accepted bounds.
- **Risks:** Raising limit can increase CPU/memory cost and mutation noise.
- **Study notes:** Keep in sync with harness size checks to avoid wasted fuzz cycles.

### `sources/base-system/systemd/src/udev/generate-keyboard-keys-gperf.sh`
- **Purpose:** Generates gperf input mapping key names to Linux key constants.
- **Important symbols/config:** AWK emits gperf prologue, `struct key_name`, `%null-strings`, and lowercase mappings (including stripped `KEY_` aliases).
- **Dependencies:** `awk`, Linux input header symbols from upstream list input.
- **Integration role:** Feeds `keyboard-keys-from-name.inc` used by keyboard builtin lookup.
- **Risks:** Name normalization collisions could shadow entries; generated warnings are pragmatically suppressed.
- **Study notes:** Build-time codegen: inspect this first when key lookup table behavior seems odd.

### `sources/base-system/systemd/src/udev/generate-keyboard-keys-list.sh`
- **Purpose:** Extracts `KEY_*/BTN_*` macros from compiler predefined output.
- **Important symbols/config:** Uses `$CC -dM -include linux/input.h`, AWK filters out umbrella range macros and keeps numeric-valued defines.
- **Dependencies:** compiler toolchain, Linux headers, AWK.
- **Integration role:** Produces canonical key symbol list consumed by gperf generation script.
- **Risks:** Header/compiler differences can alter output set and generated lookup coverage.
- **Study notes:** This script defines the source-of-truth key universe before gperf compaction.

### `sources/base-system/systemd/src/udev/meson.build`
- **Purpose:** Build graph for udev binaries, plugins, tests, fuzzers, and generated sources.
- **Important symbols/config:** `udevadm_sources`, `udevadm_extract_sources`, feature gates (`HAVE_KMOD/BLKID/ACL/TPM2`), custom targets for keyboard gperf and link-config gperf, `link-udev-shared`.
- **Dependencies:** Meson templates (`executable_template`, `test_template`, `fuzz_template`), toolchain tools (`bash`, `gperf`, `jinja2`).
- **Integration role:** Central composition point wiring udev core + builtins + QA targets.
- **Risks:** Conditional source inclusion can cause feature-specific compile/test drift.
- **Study notes:** Best map of module boundaries and which files are compiled into `udevadm` vs helper executables.

### `sources/base-system/systemd/src/udev/test-udev-builtin.c`
- **Purpose:** Unit test for pointer↔enum conversion macros in `udev-builtin.h`.
- **Important symbols/config:** `UDEV_BUILTIN_CMD_TO_PTR`, `PTR_TO_UDEV_BUILTIN_CMD`, invalid/null safety checks.
- **Dependencies:** test framework and builtin header.
- **Integration role:** Protects lightweight encoding used where builtin command IDs are stored in pointer slots.
- **Risks:** Macro behavior depends on enum bounds and pointer-width assumptions.
- **Study notes:** Clarifies intended invalid handling: unknown pointers map to `_UDEV_BUILTIN_INVALID`.

### `sources/base-system/systemd/src/udev/test-udev-format.c`
- **Purpose:** Tests `udev_resolve_subsys_kernel()` path/value resolution semantics.
- **Important symbols/config:** Cases for malformed syntax, path joins, and attribute reads (`[net/lo]address`).
- **Dependencies:** `/sys` presence, `mountpoint-util`, `udev-format`.
- **Integration role:** Validates rule substitution behavior touching sysfs-backed expressions.
- **Risks:** Environment-sensitive (requires mounted sysfs); expected MAC for `lo` may vary in unusual environments.
- **Study notes:** Good behavioral spec for bracket expression grammar and `read_value` mode.

### `sources/base-system/systemd/src/udev/test-udev-manager.c`
- **Purpose:** Tests `devpath_conflict()` logic.
- **Important symbols/config:** Prefix/subpath conflict and non-conflict assertions.
- **Dependencies:** `udev-manager.h`, test harness.
- **Integration role:** Prevents regressions in device path conflict detection used by manager scheduling.
- **Risks:** String-prefix edge cases are subtle; test set is small.
- **Study notes:** Encodes exact intended semantics for parent/child devpath collision.

### `sources/base-system/systemd/src/udev/test-udev-node.c`
- **Purpose:** Tests deterministic escaping/hashing behavior in `udev_node_escape_path()`.
- **Important symbols/config:** Boundary-length tests around `NAME_MAX`, transformation to `\x2f...`, suffix mutation/hash-like outputs.
- **Dependencies:** `udev-node.h`, test/log helpers.
- **Integration role:** Protects stable name derivation for node-related identifiers.
- **Risks:** Highly contract-sensitive; small algorithm change can break expected golden strings.
- **Study notes:** Useful to understand overflow-handling and truncation behavior of escaped node paths.

### `sources/base-system/systemd/src/udev/test-udev-rule-runner.c`
- **Purpose:** End-to-end rule runner test executable against synthetic events.
- **Important symbols/config:** `fake_filesystems()`, SELinux neutralization, `udev_rules_load`, `udev_event_execute_rules/run`, optional delay arg.
- **Dependencies:** mount namespace operations, device APIs, SELinux helpers, spawning/rules subsystems.
- **Integration role:** Integration test for real rule execution path including `/dev` node creation/removal behavior.
- **Risks:** Requires mount namespace and device operations; fragile under restricted containers.
- **Study notes:** Strong reference for how to synthesize udev events from syspath + action.

### `sources/base-system/systemd/src/udev/test-udev-rules.c`
- **Purpose:** Exhaustive parser tests for quoted/escaped rule values.
- **Important symbols/config:** `test_udev_rule_parse_value_one`, modes `e"..."` and `i"..."`, UTF escape handling, double-NUL postcondition.
- **Dependencies:** `udev_rule_parse_value` in `udev-rules`.
- **Integration role:** Defines correctness envelope for rule value lexer/parser.
- **Risks:** Parser behavior tightly coupled to legacy compatibility; tests codify many corner cases.
- **Study notes:** Best “living spec” for accepted escapes, invalid forms, and case-insensitive marker semantics.

### `sources/base-system/systemd/src/udev/test-udev-spawn.c`
- **Purpose:** Tests command spawn/capture behavior for udev events.
- **Important symbols/config:** toggles `SYSTEMD_PIDFD`, checks output truncation and stdout/stderr interaction, self-invocation modes `test1/test2`.
- **Dependencies:** `/sys` mounted, `udev_event_spawn`, executable resolution.
- **Integration role:** Verifies worker command execution reliability in both pidfd and non-pidfd paths.
- **Risks:** Environment dependency and reliance on `cat` binary availability.
- **Study notes:** Practical guide to `udev_event_spawn()` call shape and output buffering expectations.

### `sources/base-system/systemd/src/udev/udev-builtin-blkid.c`
- **Purpose:** Builtin for filesystem/partition probing and property export.
- **Important symbols/config:** `print_property`, `probe_superblocks`, GPT auto-root discovery (`ID_PART_GPT_AUTO_*`), loop backing metadata (`ID_LOOP_*`), options `--hint/--offset/--noraid`.
- **Dependencies:** libblkid (dynamic), blockdev helpers, EFI/initrd logic, GPT parser, loop ioctls.
- **Integration role:** Core metadata enrichment path for block devices consumed by udev rules/systemd mounts.
- **Risks:** Complex branching across initrd/main-system and device types; mis-detection can impact boot/root discovery.
- **Study notes:** Focus on `find_gpt_root()` and `probe_gpt_boot_disk_needs_loop()` for modern auto-discovery behavior.

### `sources/base-system/systemd/src/udev/udev-builtin-btrfs.c`
- **Purpose:** Builtin checking if a btrfs device is ready via kernel ioctl.
- **Important symbols/config:** verb `ready`, emits `ID_BTRFS_READY`, skips in non-worker test mode.
- **Dependencies:** `/dev/btrfs-control`, `BTRFS_IOC_DEVICES_READY`.
- **Integration role:** Allows rules to gate activation until btrfs assembly state is ready.
- **Risks:** Driver absence returns ready=0 by design; callers must handle deferred readiness.
- **Study notes:** Good pattern for “best-effort detection + property export” builtins.

### `sources/base-system/systemd/src/udev/udev-builtin-dissect_image.c`
- **Purpose:** Builtin to probe GPT-style disk images and copy per-partition metadata.
- **Important symbols/config:** verbs `probe`/`copy`, kernel cmdline knobs (`systemd.image_policy`, `systemd.image_filter`, `roothash/usrhash`), emits `ID_DISSECT_*`.
- **Dependencies:** image policy/filter parsers, loop/dissect-image stack, verity helpers, block device APIs.
- **Integration role:** Bridges image metadata into udev properties for later policy/rule decisions.
- **Risks:** Policy handling is intricate; fallback behavior differs initrd vs host transition.
- **Study notes:** Track global state (`arg_image_policy`, `arg_verity_settings`, `arg_image_filter`) lifecycle via `.init/.exit`.

### `sources/base-system/systemd/src/udev/udev-builtin-factory_reset.c`
- **Purpose:** Exposes current factory reset mode as udev property.
- **Important symbols/config:** verb `status`, emits `ID_FACTORY_RESET`.
- **Dependencies:** `factory_reset_mode()` API.
- **Integration role:** Lets rules delay or alter device handling during reset workflows.
- **Risks:** Detection failure is non-fatal and silently skipped except debug log.
- **Study notes:** Minimal builtin; good example of single-property probes.

### `sources/base-system/systemd/src/udev/udev-builtin-hwdb.c`
- **Purpose:** Hardware database lookup builtin with optional ancestor search/filtering.
- **Important symbols/config:** `udev_builtin_hwdb_lookup/search`, options `-f/-d/-s/-p`, USB modalias synthesis fallback.
- **Dependencies:** `sd-hwdb`, fnmatch filtering, device traversal helpers.
- **Integration role:** Adds vendor/model quirks and properties used across many rules.
- **Risks:** Global `hwdb` cache lifetime/reload correctness is critical; stale DB affects rule outcomes.
- **Study notes:** Understand two modes: explicit modalias query vs upward auto-search.

### `sources/base-system/systemd/src/udev/udev-builtin-input_id.c`
- **Purpose:** Classifies input devices and exports `ID_INPUT_*` properties.
- **Important symbols/config:** capability bitmask parsers, `test_pointers()`, `test_key()`, mm size extraction (`ID_INPUT_WIDTH_MM/HEIGHT_MM`).
- **Dependencies:** Linux input ioctls, sysfs capability attrs, device topology helpers.
- **Integration role:** Primary tagging for desktops/compositors/input stack policy.
- **Risks:** Heuristic classification (joystick vs keyboard/tablet) can mislabel edge devices.
- **Study notes:** Heuristics are intentionally aligned with libinput comments; changes should stay consistent.

### `sources/base-system/systemd/src/udev/udev-builtin-keyboard.c`
- **Purpose:** Applies keyboard mappings/ABS overrides/trackpoint sensitivity from udev properties.
- **Important symbols/config:** generated `keyboard_lookup_key()`, keys `KEYBOARD_KEY_*`, `EVDEV_ABS_*`, `POINTINGSTICK_SENSITIVITY`, force-release handling.
- **Dependencies:** input ioctls (`EVIOCSKEYCODE`, `EVIOCSABS`), serio parent sysfs.
- **Integration role:** Runtime input customization hook executed by worker events.
- **Risks:** Direct device ioctls/sysfs writes; malformed properties can partially apply.
- **Study notes:** Build-generated lookup include is critical dependency chain (`meson` custom targets).

### `sources/base-system/systemd/src/udev/udev-builtin-kmod.c`
- **Purpose:** Loads kernel modules by explicit list or device `MODALIAS`.
- **Important symbols/config:** verb `load`, global `kmod_ctx` lifecycle, `.should_reload` via `kmod_validate_resources`.
- **Dependencies:** libkmod wrapper (`module-util`), device properties.
- **Integration role:** Automatic module loading path inside udev processing.
- **Risks:** Disabled in test mode; incorrect modalias or stale kmod indexes delay hardware bring-up.
- **Study notes:** `.run_once = false` indicates per-event callable behavior.

### `sources/base-system/systemd/src/udev/udev-builtin-net_driver.c`
- **Purpose:** Sets `ID_NET_DRIVER` using ethtool API.
- **Important symbols/config:** `builtin_net_driver_set_driver`, benign handling of unsupported/vanished devices.
- **Dependencies:** ethtool helper, interface-name lookup.
- **Integration role:** Supplies network driver identity for matching/logging/rules.
- **Risks:** API support varies by NIC/driver; property may be absent by design.
- **Study notes:** Straightforward probe; useful fallback signal when net-id path naming is ambiguous.

### `sources/base-system/systemd/src/udev/udev-builtin-net_id.c`
- **Purpose:** Generates predictable network naming properties (`ID_NET_NAME_*`).
- **Important symbols/config:** large naming pipeline (`names_mac`, `names_pci`, `names_usb`, `names_devicetree`, etc.), naming-scheme feature flags.
- **Dependencies:** broad device/sysfs parsing across PCI/USB/ACPI/DT/ccw/vio/xen/netdevsim, hwdb OUI lookup.
- **Integration role:** Core of predictable interface naming consumed by net setup logic and `.link` policy.
- **Risks:** High complexity and hardware-specific branches; regressions can rename interfaces unexpectedly.
- **Study notes:** Start from `builtin_net_id()` flow; then inspect one transport function at a time.

### `sources/base-system/systemd/src/udev/udev-builtin-net_setup_link.c`
- **Purpose:** Applies `.link` configuration and exposes link-file metadata.
- **Important symbols/config:** only acts on `ADD/BIND/MOVE`, uses `LinkConfigContext`, imports prior `ID_NET_LINK_FILE*` on other actions.
- **Dependencies:** `link-config` subsystem, naming scheme checks.
- **Integration role:** Final policy application stage after net naming properties are computed.
- **Risks:** Action gating means behavior differs by event type; config reload correctness depends on `.should_reload`.
- **Study notes:** Understand interaction with `net_id`: one creates candidates, this applies chosen policy.

### `sources/base-system/systemd/src/udev/udev-builtin-path_id.c`
- **Purpose:** Composes persistent topology-based path IDs (`ID_PATH`, `ID_PATH_TAG`).
- **Important symbols/config:** multi-bus walkers (`handle_scsi/*`, `handle_usb`, `handle_nvme`, etc.), compatibility path `ID_PATH_ATA_COMPAT`.
- **Dependencies:** deep sysfs traversal, transport-specific formatters, utility parsers.
- **Integration role:** Stable-by-topology naming primitive used by rules/symlink schemes.
- **Risks:** Many bus-specific heuristics and parent-skipping behaviors; collisions possible if unsupported parent/transport logic is wrong.
- **Study notes:** `path_prepend()` + main upward traversal loop is the structural core.

### `sources/base-system/systemd/src/udev/udev-builtin-tpm2_id.c`
- **Purpose:** Identifies TPM2 vendor fields and exports modalias-like metadata.
- **Important symbols/config:** verb `identify`, emits `ID_TPM2_MANUFACTURER`, `ID_TPM2_VENDOR_STRING`, `ID_TPM2_MODALIAS`.
- **Dependencies:** TPM2 utility/context APIs.
- **Integration role:** Enables rules and higher layers to key off TPM vendor capabilities.
- **Risks:** Unsupported TPM stack returns graceful skip; properties may be absent.
- **Study notes:** Clear pattern for device-open -> query -> property mapping with strict arg validation.

### `sources/base-system/systemd/src/udev/udev-builtin-uaccess.c`
- **Purpose:** Applies ACLs for active seat users and extra session device access.
- **Important symbols/config:** requires worker mode + running logind, handles `uaccess` and `xaccess-*` tags, resets ACLs on failure.
- **Dependencies:** `sd-login`, ACL helpers, session enumeration, device tags.
- **Integration role:** Dynamic user access control for device nodes in multi-user desktop sessions.
- **Risks:** ACL application failures can leave temporary access mismatches (mitigated by reset attempt).
- **Study notes:** Good example of combining seat-based active user and per-session explicit grants.

### `sources/base-system/systemd/src/udev/udev-builtin-usb_id.c`
- **Purpose:** Derives USB identity/properties and packed interface signature.
- **Important symbols/config:** class/subclass typing, SCSI mass-storage fallback path, emits `ID_USB_*` plus generic `ID_*` unless already bus-tagged.
- **Dependencies:** USB/sysfs hierarchy, descriptor parsing (`descriptors` file), SCSI parent attrs, string sanitizers.
- **Integration role:** Foundational metadata for USB-related matching and persistent naming.
- **Risks:** Device firmware quirks (bad strings/descriptors) can reduce metadata quality.
- **Study notes:** `dev_if_packed_info()` explains `ID_USB_INTERFACES` generation details.

### `sources/base-system/systemd/src/udev/udev-builtin.c`
- **Purpose:** Registry/dispatcher for all udev builtins.
- **Important symbols/config:** static `builtins[]` table with compile-time feature gates, lifecycle (`init/exit/reload`), `udev_builtin_run()`, property helpers.
- **Dependencies:** all builtin modules, string split/extract utilities, device property APIs.
- **Integration role:** Central control plane for invoking builtin commands from parsed rules.
- **Risks:** Table ordering and enum alignment are critical; mismatch breaks lookup/dispatch.
- **Study notes:** Start here to understand builtin command execution path and reload semantics.

### `sources/base-system/systemd/src/udev/udev-builtin.h`
- **Purpose:** Public interface for builtin framework.
- **Important symbols/config:** `UdevBuiltin` struct, command↔pointer macros, extern declarations, lifecycle and helper prototypes.
- **Dependencies:** `udev-forward.h`, `udev-event.h`.
- **Integration role:** Contract binding builtin implementations to dispatcher and tests.
- **Risks:** Pointer encoding macros rely on `_UDEV_BUILTIN_MAX` bounds and intptr conversions.
- **Study notes:** Header plus `test-udev-builtin.c` together define expected macro safety behavior.

