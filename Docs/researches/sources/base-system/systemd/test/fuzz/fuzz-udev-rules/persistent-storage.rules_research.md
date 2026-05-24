# Research: sources/base-system/systemd/test/fuzz/fuzz-udev-rules/persistent-storage.rules

Source group: `group-008936-1af556d35c05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/block.rules`
- Purpose: Block-device-specific udev behaviors (polling default, SCSI-to-block change forwarding, metadata watch).
- Important symbols/configuration: `events_dfl_poll_msecs=2000`, `ATTR{block/*/uevent}="change"`, `OPTIONS+="watch"` on selected kernels.
- Dependencies: Kernel sysfs attrs, udev rule engine, block/scsi subsystems.
- Integration role: Early device readiness/event propagation for storage stack and automount consumers.
- Risks: Over-broad watches can increase event churn; attribute path assumptions may fail on unusual kernels.
- Study notes: Good example of cross-subsystem event bridging (`scsi` -> `block`).

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/btrfs.rules`
- Purpose: Gate Btrfs devices until multi-device filesystem readiness is confirmed.
- Important symbols/configuration: `IMPORT{builtin}="btrfs ready $devnode"`, `ID_BTRFS_READY`, `SYSTEMD_READY`.
- Dependencies: udev `btrfs` builtin, `udevadm trigger`.
- Integration role: Prevents premature consumption of incomplete Btrfs volumes.
- Risks: Trigger recursion/event storms if readiness flips frequently.
- Study notes: Demonstrates readiness-based deferral via environment flags.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/cdrom_id.rules`
- Purpose: Identify optical devices/media and manage eject/media-change behavior.
- Important symbols/configuration: `ID_CDROM`, `SYSTEMD_MOUNT_DEVICE_BOUND=1`, `cdrom_id --lock-media/--eject-media`, `SYSTEMD_READY=0` on empty media.
- Dependencies: `cdrom_id` helper, block `sr*` nodes, systemd device unit semantics.
- Integration role: Keeps mounts and unit state aligned with physical media presence.
- Risks: External helper failures can leave stale metadata.
- Study notes: Shows distinction between device presence vs media presence.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/drivers.rules`
- Purpose: Auto-load kernel modules based on discovered hardware/modalias.
- Important symbols/configuration: `RUN{builtin}+="kmod load ..."` with `MODALIAS`, plus subsystem-specific loads.
- Dependencies: udev `kmod` builtin, kernel module aliases.
- Integration role: Dynamic driver activation during device add events.
- Risks: Mis-matched aliases can load unnecessary modules.
- Study notes: Tight scope via `ACTION=="add"` and targeted subsystem checks.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/drm.rules`
- Purpose: Stable `/dev/dri/by-path` links for DRM nodes.
- Important symbols/configuration: `IMPORT{builtin}="path_id"`, symlinks for `card*`, `controlD*`, `renderD*`.
- Dependencies: `path_id` builtin, DRM subsystem.
- Integration role: Persistent naming for graphics consumers.
- Risks: Path stability depends on bus topology consistency.
- Study notes: Simple pattern mapping per DRM node type.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/evdev.rules`
- Purpose: Apply input hwdb mappings and keyboard setup for evdev devices.
- Important symbols/configuration: Multiple `IMPORT{builtin}="hwdb ..."` match keys, `RUN{builtin}+="keyboard"`.
- Dependencies: `hwdb` and `keyboard` builtins, DMI attrs, input capabilities.
- Integration role: Device/model-specific key mapping and behavior overrides.
- Risks: Complex match strings can miss edge devices.
- Study notes: Ordered fallbacks: generic evdev -> atkbd/DMI -> name/phys/caps+DMI.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/input-id.rules`
- Purpose: Classify input devices and enrich with hwdb metadata.
- Important symbols/configuration: `IMPORT{builtin}="input_id"`, `hwdb --lookup-prefix=id-input:modalias:`.
- Dependencies: `input_id` builtin, hwdb.
- Integration role: Produces `ID_INPUT*` flags consumed by later rules (mouse/touchpad/joystick/persistent-input).
- Risks: Missing modalias/hwdb entries reduces downstream classification quality.
- Study notes: Core precursor rule for input pipeline.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/joystick.rules`
- Purpose: Joystick-specific hwdb property import.
- Important symbols/configuration: Guard on `ID_INPUT_JOYSTICK`, lookup key `joystick:$env{ID_BUS}:v...p...:name:...`.
- Dependencies: `hwdb` builtin, prior input classification.
- Integration role: Adds joystick-specific tuning metadata.
- Risks: Requires bus/vendor/product attrs to be present.
- Study notes: Exits quickly for non-event nodes and non-joystick devices.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/line-too-long`
- Purpose: Fuzz corpus seed stressing parser limits (extreme line length, escapes, malformed tokens, invalid byte).
- Important symbols/configuration: Giant malformed pseudo-rule including `SYMLI...` fragment and non-UTF byte.
- Dependencies: Fuzz target parser robustness.
- Integration role: Negative test input for crash/overflow detection.
- Risks: If parser bounds checks regress, could trigger OOM/stack issues.
- Study notes: Useful for max-token and escape-sequence handling tests.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/mouse.rules`
- Purpose: Mouse-specific hwdb enrichment across USB/Bluetooth/PS2 paths.
- Important symbols/configuration: Requires `ID_INPUT_MOUSE`, hwdb keys `mouse:...`, PS/2 via `DRIVERS=="psmouse"`.
- Dependencies: input classification, hwdb, serio attributes.
- Integration role: Supplies model-specific mouse quirks/settings.
- Risks: Inconsistent vendor/product attrs across buses can reduce match hit rate.
- Study notes: Bus-specific match branches are explicit and easy to extend.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/net-description.rules`
- Purpose: Populate descriptive metadata for network devices.
- Important symbols/configuration: `IMPORT{builtin}="net_id"`, usb/pci hwdb imports, explicit `ID_BUS`, vendor/model IDs for PCI.
- Dependencies: `net_id`, `usb_id`, hwdb.
- Integration role: Foundation for predictable naming and human-readable metadata.
- Risks: Early `SUBSYSTEMS=="usb"` `GOTO` skips PCI branch by design.
- Study notes: Structured bus split minimizes mixed attribution.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/net-setup-link.rules`
- Purpose: Apply link naming policy on net device add.
- Important symbols/configuration: `IMPORT{builtin}="net_setup_link"`, conditional `NAME="$env{ID_NET_NAME}"`, `path_id`.
- Dependencies: `net_setup_link` builtin, path metadata.
- Integration role: Central rule for predictable interface renaming.
- Risks: Rename races if external consumers assume kernel default names.
- Study notes: Only mutates name when `NAME==""` and target exists.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/oss-fuzz-12980`
- Purpose: Reproducer corpus for a historical OSS-Fuzz parser bug (`12980`).
- Important symbols/configuration: Highly malformed spacing/duplicates (`KERNEL==`, `GROUP=`, `MODE=`), odd `OPTIONS`.
- Dependencies: Fuzz harness/parser.
- Integration role: Regression guard against previously found parse-path failure.
- Risks: Parser ambiguity around whitespace/duplicate keys.
- Study notes: Keep as immutable seed to preserve bug coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/persistent-alsa.rules`
- Purpose: Persistent ALSA symlinks under `/dev/snd/by-id` and `/dev/snd/by-path`.
- Important symbols/configuration: `controlC*` filter, `usb_id`, `path_id`, use of `ID_SERIAL`/`ID_USB_INTERFACE_NUM`.
- Dependencies: usb/path builtins, sound subsystem.
- Integration role: Stable audio control device naming across reboots/hotplug.
- Risks: Missing serial/interface attrs produce fewer links.
- Study notes: Focused specifically on control nodes to avoid link noise.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/persistent-input.rules`
- Purpose: Generate persistent input symlinks by-id and by-path for keyboards/mice/touchpads/tablets/joysticks/etc.
- Important symbols/configuration: Bus normalization (`bluetooth`, `rmi`, `i8042`), `.INPUT_CLASS`, serial fallback `noserial`, interface-aware link forms.
- Dependencies: prior `ID_INPUT_*` flags, `usb_id`, `path_id`, sysfs attrs (`bInterfaceNumber`, device names).
- Integration role: Main stable naming layer for `/dev/input`.
- Risks: Many branch conditions; attr absence can produce inconsistent naming.
- Study notes: Good case study of class derivation and link template strategy.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/persistent-storage.rules`
- Purpose: Core persistent disk naming (`by-id`, `by-path`, `by-uuid`, `by-label`, `by-part*`) plus metadata probing.
- Important symbols/configuration: Broad block kernel filter, per-transport ID logic (NVMe/ATA/SCSI/USB/MMC/Memstick/PMEM/FireWire), `blkid` probing, WWN/partition metadata links.
- Dependencies: External helpers `ata_id`, `scsi_id`; builtins `usb_id`, `path_id`, `blkid`; parent import for partitions.
- Integration role: Primary storage identity contract consumed by fstab, initramfs, and systemd mounts.
- Risks: Very high complexity and side effects; helper failures or malformed env can create missing/wrong links.
- Study notes: Read in phases: eligibility gates -> transport-specific IDs -> path links -> filesystem/partition metadata links.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/persistent-v4l.rules`
- Purpose: Persistent video4linux naming under `/dev/v4l/by-id` and `/dev/v4l/by-path`.
- Important symbols/configuration: `v4l_id`, optional `usb_id`, strict `index` validation, `path_id`.
- Dependencies: `v4l_id` helper, usb/path builtins, `video4linux` subsystem.
- Integration role: Stable camera/video node discovery for apps.
- Risks: Missing/invalid `index` suppresses by-path links.
- Study notes: Separates USB serial-based identity from topology path identity.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/probe_mtd.rules`
- Purpose: Probe MTD read-only nodes on add.
- Important symbols/configuration: `KERNEL=="mtd*ro"`, `IMPORT{program}="mtd_probe $devnode"`.
- Dependencies: `mtd_probe` helper.
- Integration role: Pulls flash-specific metadata into udev properties.
- Risks: External probe latency/errors during hotplug.
- Study notes: Minimal targeted rule; easy fuzz target for program import path.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/sensor.rules`
- Purpose: Sensor hwdb matching for IIO and accelerometer input devices with DMI context.
- Important symbols/configuration: Keys like `sensor:modalias:...:$attr{[dmi/id]modalias}` across `usb|i2c|acpi|platform`.
- Dependencies: `hwdb` builtin, DMI attrs, input/IIO subsystems.
- Integration role: Device-specific sensor calibration/quirks.
- Risks: Reliance on precise modalias/DMI strings can limit match coverage.
- Study notes: Uses early `GOTO` exits after first suitable match branch.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/serial.rules`
- Purpose: Metadata + persistent links for USB serial TTY devices.
- Important symbols/configuration: Target kernels `ttyUSB*|ttyACM*`, `path_id`, `usb_id`, `.ID_PORT`, `ID_USB_INTERFACE_NUM`, symlinks in `/dev/serial/by-path` and `/dev/serial/by-id`.
- Dependencies: pci/usb hwdb, usb/path builtins.
- Integration role: Stable addressing of USB serial adapters and multi-port devices.
- Risks: Missing interface/serial data can suppress by-id links.
- Study notes: Two-stage identity: topology path first, then serial/interface naming.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/sound-card.rules`
- Purpose: Synchronize ALSA card readiness and classify sound device form factor/class.
- Important symbols/configuration: Synthesized `change` event from `controlC*`, `SOUND_INITIALIZED=1`, bus metadata imports (USB/FireWire/PCI), `SOUND_FORM_FACTOR`, `SOUND_CLASS`, `ID_ID`.
- Dependencies: `hwdb`, `usb_id`, `path_id`, ALSA sysfs attrs (`pcm_class`), systemd event ordering.
- Integration role: Ensures user space sees “ready” card state and enriched audio device identity.
- Risks: Classification heuristics (model-string matches) can mislabel devices.
- Study notes: Comments document a key ordering workaround; important for event-driven audio stack behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/storage-tape.rules`
- Purpose: Persistent naming for tape drives/changers (`/dev/tape/by-id`, `/dev/tape/by-path`).
- Important symbols/configuration: SCSI changer type `8`, `scsi_id` exports, iSCSI `ID_SCSI_SERIAL`, `st*`/`nst*` handling, `path_id`.
- Dependencies: `scsi_id`, `usb_id`, `path_id`, scsi/ieee1394 attributes.
- Integration role: Stable naming for backup/archival workflows.
- Risks: Device-node-specific logic (`bsg` path) may fail on uncommon kernel setups.
- Study notes: Distinguishes rewinding (`st`) vs non-rewinding (`nst`) names in link suffixes.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/systemd.rules`
- Purpose: Attach `systemd` tags/aliases/wants and gate `SYSTEMD_READY` for device units.
- Important symbols/configuration: `TAG+="systemd"`, `SYSTEMD_WANTS+=...`, DM/MD/loop/nbd readiness guards, GPT auto-root symlinks, net sysctl run hook.
- Dependencies: systemd-udevd integration, builtins (`path_id`), helper `/usr/lib/systemd/systemd-sysctl`.
- Integration role: Core bridge from kernel uevents to systemd device units and target activation.
- Risks: Incorrect readiness gating can cause early/late unit activation.
- Study notes: Critical rule set for boot and hotplug orchestration; especially DM/md/loop conditions.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/touchpad.rules`
- Purpose: Touchpad-specific hwdb enrichment.
- Important symbols/configuration: Requires `ID_INPUT_TOUCHPAD` and `event*`, key format `touchpad:$env{ID_BUS}:v...p...:name:...`.
- Dependencies: prior input identification, `hwdb` builtin.
- Integration role: Applies touchpad quirks/settings (e.g., model-specific behavior).
- Risks: Missing bus/vendor/product attrs reduce matching.
- Study notes: Mirrors mouse/joystick pattern with narrow scope.

### `sources/base-system/systemd/test/fuzz/fuzz-udev-rules/udev-default.rules`
- Purpose: Baseline udev policy: generic imports, ownership/mode defaults, static nodes, common symlinks.
- Important symbols/configuration: `REMOVE_CMD` execution on remove, `usb_id`/`hwdb` imports, broad `GROUP`/`MODE` assignments, `OPTIONS+="static_node=..."`, special-case symlinks (RTC, virtio-ports, `ptp_kvm`).
- Dependencies: udev builtins, subsystem conventions, local groups (`tty`, `video`, `audio`, `disk`, etc.).
- Integration role: Global fallback/default policy before specialized rule files refine behavior.
- Risks: Broad permission rules are security-sensitive; ordering with specialized rules matters.
- Study notes: Foundational policy file; analyze alongside distro group model and rule precedence.

