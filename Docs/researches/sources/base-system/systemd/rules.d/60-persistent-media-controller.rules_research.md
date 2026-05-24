# Research: sources/base-system/systemd/rules.d/60-persistent-media-controller.rules

Source group: `group-008571-a701a492388a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/rules.d/50-udev-default.rules.in`
- **Purpose:** Baseline udev policy for default permissions, groups, static nodes, and core symlink conventions across many subsystems.
- **Important symbols/config:** `REMOVE_CMD`, `ID_IGNORE_DISKSEQ`, `{{TTY_MODE}}`, `{{GROUP_RENDER_MODE}}`, `{{DEV_KVM_MODE}}`; heavy use of `IMPORT{builtin}` (`hwdb`, `path_id`, `usb_id`, `net_driver`).
- **Dependencies/integration:** Feeds later rules with `ID_*` properties and normalized ownership/modes; creates many foundational `/dev` semantics (e.g., `rtc`, `tun`, `kvm`, `vfio`, block/audio/video classes).
- **Risks/study notes:** Ordering-sensitive; broad matches can have side effects. Template variables and comments indicate coupling with `tmpfiles.d` and kernel behavior workarounds (e.g., md diskseq).

### `sources/base-system/systemd/rules.d/60-autosuspend.rules`
- **Purpose:** Apply runtime PM autosuspend and USB persist policy from hwdb-derived flags.
- **Important symbols/config:** `ID_AUTOSUSPEND`, `ID_PERSIST`, `ID_AUTOSUSPEND_DELAY_MS`; I2C `cyapa` exception forcing `power/control=on`.
- **Dependencies/integration:** Relies on earlier hwdb import (usually from `MODALIAS`) and writable sysfs power attributes.
- **Risks/study notes:** Mis-set hwdb flags can cause suspend/resume instability or latency/power tradeoffs.

### `sources/base-system/systemd/rules.d/60-block.rules`
- **Purpose:** Block-layer event hygiene: polling enablement, SCSI→block change forwarding, watch registration, loop reset, virtual-subsystem tagging.
- **Important symbols/config:** `events_dfl_poll_msecs`, `OPTIONS+="watch"`, `DISK_MEDIA_CHANGE`, `ID_BLOCK_SUBSYSTEM`.
- **Dependencies/integration:** Supports consumers that need reliable metadata-change events and unified virtual block classification.
- **Risks/study notes:** Large kernel-name allowlist must track new block drivers; watch/change churn can impact event volume.

### `sources/base-system/systemd/rules.d/60-cdrom_id.rules`
- **Purpose:** Identify CD-ROM devices/media state, lock tray for events, and coordinate mounts with media presence.
- **Important symbols/config:** `ID_CDROM`, `SYSTEMD_MOUNT_DEVICE_BOUND`, `SYSTEMD_READY`, `cdrom_id --lock-media/--eject-media`.
- **Dependencies/integration:** Integrates with systemd mount behavior and stale mount cleanup after eject.
- **Risks/study notes:** Depends on `cdrom_id` correctness; optical media edge cases affect readiness transitions.

### `sources/base-system/systemd/rules.d/60-dmi-id.rules`
- **Purpose:** Export normalized DMI vendor/model/SKU/hardware metadata with “rubbish” guards.
- **Important symbols/config:** `ID_VENDOR`, `ID_MODEL`, `ID_SKU`, `ID_HARDWARE_VERSION`, `ID_CHASSIS_ASSET_TAG`, `TAG+="systemd"`.
- **Dependencies/integration:** Uses `hwdb` for chassis asset-tag quality gating; consumed by input/sensor matching using DMI modalias.
- **Risks/study notes:** Firmware strings can be garbage or misleading; fallback chain reduces but does not eliminate bad metadata.

### `sources/base-system/systemd/rules.d/60-drm.rules`
- **Purpose:** Create persistent DRM symlinks under `dri/by-path`.
- **Important symbols/config:** `IMPORT{builtin}="path_id"`; symlink variants for `card*`, `controlD*`, `renderD*` with/without USB revision.
- **Dependencies/integration:** Depends on path properties and complements earlier compatibility `ID_PATH` behavior.
- **Risks/study notes:** Path stability can vary with topology/firmware changes.

### `sources/base-system/systemd/rules.d/60-evdev.rules`
- **Purpose:** Layered hwdb lookup for input event devices, then apply keyboard builtin mappings.
- **Important symbols/config:** `.HAVE_HWDB_PROPERTIES`, hwdb keys (`evdev:` by modalias/name/phys/caps + DMI), `IMPORT{builtin}="keyboard"`.
- **Dependencies/integration:** Strongly coupled to hwdb content and dmi modalias availability.
- **Risks/study notes:** Multiple match tiers can override each other; debugging requires tracing final property provenance.

### `sources/base-system/systemd/rules.d/60-fido-id.rules`
- **Purpose:** Detect FIDO/security tokens and smartcard readers; tag for downstream policy.
- **Important symbols/config:** `IMPORT{program}="fido_id"`, `ID_SECURITY_TOKEN`, `ID_SMARTCARD_READER`, `TAG+="security-device"`.
- **Dependencies/integration:** Later rules (`uaccess`, `systemd`) act on these tags/properties.
- **Risks/study notes:** False positives on interface-class matching are possible; token categorization impacts user access.

### `sources/base-system/systemd/rules.d/60-gpiochip.rules`
- **Purpose:** Persistent naming for `gpiochip*` by path and USB identity.
- **Important symbols/config:** `path_id`, `usb_id`, symlinks under `gpio/by-path` and `gpio/by-id`.
- **Dependencies/integration:** Requires populated `ID_BUS`, `ID_SERIAL`, `ID_USB_INTERFACE_NUM` for by-id.
- **Risks/study notes:** USB serial/interface absence suppresses by-id links; by-path may be topology-fragile.

### `sources/base-system/systemd/rules.d/60-infiniband.rules`
- **Purpose:** Persistent symlinks for Infiniband verbs (`uverbs*`) devices.
- **Important symbols/config:** `path_id`, `ATTR{ibdev}`, `infiniband/by-path`, `infiniband/by-ibdev`.
- **Dependencies/integration:** Consumed by userspace RDMA tooling expecting stable node names.
- **Risks/study notes:** Device/path churn across hardware moves can invalidate expectations.

### `sources/base-system/systemd/rules.d/60-input-id.rules`
- **Purpose:** Classify input devices and enrich with hwdb `id-input` properties.
- **Important symbols/config:** `IMPORT{builtin}="input_id"`, modalias lookup prefix, bus-specific key formats (USB/BT/I2C).
- **Dependencies/integration:** Produces `ID_INPUT_*` flags used by joystick/mouse/touchpad/uaccess/integration rules.
- **Risks/study notes:** Early `GOTO` after bus-specific lookups means match order matters.

### `sources/base-system/systemd/rules.d/60-persistent-alsa.rules`
- **Purpose:** Stable ALSA control device symlinks by USB identity and physical path.
- **Important symbols/config:** `controlC*` gate, `usb_id`, `path_id`, links under `snd/by-id`, `snd/by-path`.
- **Dependencies/integration:** Depends on USB metadata for by-id; fallback path naming always attempted.
- **Risks/study notes:** Missing USB serial yields weaker identity guarantees.

### `sources/base-system/systemd/rules.d/60-persistent-hidraw.rules`
- **Purpose:** Persistent hidraw symlink creation, including FIDO-readable aliases.
- **Important symbols/config:** `ID_BUS/ID_SERIAL`, `bInterfaceNumber`, `ID_FIDO_TOKEN`, links under `input/by-id` and `input/by-path`.
- **Dependencies/integration:** Uses `usb_id` + `path_id`; aligns with `fido_id` classification.
- **Risks/study notes:** Interface-number handling is subtle; multi-interface devices may produce multiple nodes.

### `sources/base-system/systemd/rules.d/60-persistent-input.rules`
- **Purpose:** Build stable `input/by-id` and `input/by-path` links for mouse/js/event nodes with bus/class derivation.
- **Important symbols/config:** `ID_BUS` inference chain, `.INPUT_CLASS`, `ID_SERIAL` fallback (`noserial`), `path_id`.
- **Dependencies/integration:** Relies on prior `ID_INPUT_*` flags and bus metadata; central for libinput-friendly stable paths.
- **Risks/study notes:** Complex precedence and early GOTOs; class inference heuristics can misclassify unusual devices.

### `sources/base-system/systemd/rules.d/60-persistent-media-controller.rules`
- **Purpose:** Persistent media-controller device naming.
- **Important symbols/config:** `SUBSYSTEM=="media"`, `path_id`, `media/by-path/*-media-controller`.
- **Dependencies/integration:** Requires `MAJOR` and path properties.
- **Risks/study notes:** Limited scope but path-based names still depend on topology consistency.

### `sources/base-system/systemd/rules.d/60-persistent-storage-mtd.rules`
- **Purpose:** Name MTD devices by partition name (`/dev/mtd/by-name`).
- **Important symbols/config:** excludes remove/readonly node suffix; `ATTR{name}` symlink.
- **Dependencies/integration:** Simple mapping for flash tooling/scripts.
- **Risks/study notes:** Duplicate/empty MTD names can cause ambiguity.

### `sources/base-system/systemd/rules.d/60-persistent-storage-tape.rules`
- **Purpose:** Persistent naming for tape and medium changer devices by ID/path.
- **Important symbols/config:** `scsi_id`, `usb_id`, `path_id`, `ID_SERIAL`, `ID_SCSI_SERIAL`, `st*` vs `nst*` link variants.
- **Dependencies/integration:** Integrates SCSI/USB/IEEE1394 identity into `tape/by-id` and `tape/by-path`.
- **Risks/study notes:** iSCSI serial collisions handled partially; multiple discovery paths increase complexity.

### `sources/base-system/systemd/rules.d/60-persistent-storage.rules.in`
- **Purpose:** Core persistent block/UBI naming policy (`by-id`, `by-path`, `by-uuid`, `by-label`, `by-part*`, `by-diskseq`, loop references).
- **Important symbols/config:** huge driver/kernel pattern gates; `IMPORT{parent}` partition inheritance logic; bus-specific probes (`ata_id`, `scsi_id`, `usb_id`, `blkid`, `path_id`), template block `{% if HAVE_BLKID %}`.
- **Dependencies/integration:** Foundational for storage consumers, installers, fstab/systemd mount units; depends on many builtins/helpers and prior properties (`ID_IGNORE_DISKSEQ`).
- **Risks/study notes:** Most critical/high-coupling rule file; ordering and backward-compat symlinks are intentional and easy to break if refactored.

### `sources/base-system/systemd/rules.d/60-persistent-v4l.rules`
- **Purpose:** Stable V4L device naming by ID and path.
- **Important symbols/config:** `v4l_id`, `usb_id`, validated `index`, `path_id`, symlinks under `v4l/by-id` and `v4l/by-path`.
- **Dependencies/integration:** Needs proper `index` sysfs attr; supports multi-function capture devices.
- **Risks/study notes:** Incorrect index handling can mis-map nodes (video/vbi/audio).

### `sources/base-system/systemd/rules.d/60-sensor.rules`
- **Purpose:** Apply hwdb-based sensor metadata/quirks using label/name/modalias + DMI, including ChromeOS accel legacy paths.
- **Important symbols/config:** hwdb `sensor:*` lookups for IIO/input accelerometers; cros-ec location special cases.
- **Dependencies/integration:** Depends on dmi modalias and `ID_INPUT_ACCELEROMETER` classification.
- **Risks/study notes:** Vendor quirks are version-sensitive; legacy compatibility code may age out.

### `sources/base-system/systemd/rules.d/60-serial.rules`
- **Purpose:** Persistent naming for USB serial (`ttyUSB*`, `ttyACM*`) by path/id.
- **Important symbols/config:** `usb_id`, optional PCI hwdb enrichment, `.ID_PORT` from `usb-serial`, `path_id`.
- **Dependencies/integration:** Requires `ID_BUS`, `ID_SERIAL`, `ID_USB_INTERFACE_NUM` for by-id naming.
- **Risks/study notes:** Multiport adapters depend on accurate `port_number`; missing metadata suppresses by-id links.

### `sources/base-system/systemd/rules.d/60-tpm2-id.rules`
- **Purpose:** Identify TPM2 RM devices and import TPM-specific hwdb properties.
- **Important symbols/config:** `tpm2_id identify`, `ID_TPM2_MODALIAS`, hwdb key `tpm2:*`.
- **Dependencies/integration:** Feeds later systemd integration (`tpm2.target` in `99-systemd.rules`).
- **Risks/study notes:** Only `tpmrm*` covered here; non-RM nodes handled elsewhere.

### `sources/base-system/systemd/rules.d/64-btrfs.rules.in`
- **Purpose:** Mark Btrfs multi-device readiness and re-trigger pending members.
- **Important symbols/config:** `IMPORT{builtin}="btrfs ready $devnode"`, `ID_BTRFS_READY`, `SYSTEMD_READY`, `udevadm trigger`.
- **Dependencies/integration:** Coordinates block readiness with systemd activation semantics.
- **Risks/study notes:** Retrigger behavior can cause extra event storms on large arrays.

### `sources/base-system/systemd/rules.d/65-integration.rules`
- **Purpose:** Classify devices as internal/external (`ID_INTEGRATION`) based on bus/topology; provide libinput compatibility variable.
- **Important symbols/config:** bus defaults (acpi/platform/pci internal, bluetooth external), USB removable heuristics, `ID_INPUT_TOUCHPAD_INTEGRATION`.
- **Dependencies/integration:** Must run after persistent rules to get `ID_BUS`; influences touchpad behavior.
- **Risks/study notes:** USB heuristics may misclassify dock/internal hub scenarios.

### `sources/base-system/systemd/rules.d/70-camera.rules`
- **Purpose:** Import camera hwdb quirks for USB V4L devices.
- **Important symbols/config:** hwdb key `camera:usb:v...p...:name:...`.
- **Dependencies/integration:** Uses `ID_BUS`, vendor/model IDs from earlier rules.
- **Risks/study notes:** Narrow scope; correctness depends on upstream hwdb signatures.

### `sources/base-system/systemd/rules.d/70-joystick.rules`
- **Purpose:** Apply joystick-specific hwdb properties for `event*` joystick devices.
- **Important symbols/config:** gate on `ID_INPUT_JOYSTICK`; hwdb key `joystick:<bus>:v...p...:name:...`.
- **Dependencies/integration:** Consumes `ID_BUS` and prior input classification.
- **Risks/study notes:** If upstream identification misses joystick flag, this rule is skipped.

### `sources/base-system/systemd/rules.d/70-memory.rules`
- **Purpose:** Enrich DMI memory device metadata.
- **Important symbols/config:** `IMPORT{program}="dmi_memory_id"`.
- **Dependencies/integration:** Conditional install (Meson `HAVE_DMI`).
- **Risks/study notes:** External helper dependency; platform variability in DMI memory reporting.

### `sources/base-system/systemd/rules.d/70-mouse.rules`
- **Purpose:** Apply mouse hwdb quirks for USB/Bluetooth/PS2 mouse event devices.
- **Important symbols/config:** gates on `ID_INPUT_MOUSE`; bus-specific hwdb keys and PS/2 driver match.
- **Dependencies/integration:** Depends on input ID and bus inference from earlier rules.
- **Risks/study notes:** Legacy PS/2 path uses `device/name`; hardware naming inconsistencies possible.

### `sources/base-system/systemd/rules.d/70-power-switch.rules`
- **Purpose:** Tag switch/key input events as `power-switch` for logind/power handling.
- **Important symbols/config:** matches `ID_INPUT_SWITCH` or `ID_INPUT_KEY` on `event*`.
- **Dependencies/integration:** Installed only with `ENABLE_LOGIND`.
- **Risks/study notes:** Broad `ID_INPUT_KEY` tagging may include non-power keys if upstream classification is too wide.

### `sources/base-system/systemd/rules.d/70-touchpad.rules`
- **Purpose:** Import touchpad hwdb quirks and map legacy touchpad integration override back to generic `ID_INTEGRATION`.
- **Important symbols/config:** hwdb key `touchpad:<bus>:v...p...:name:...`, propagation of `ID_INPUT_TOUCHPAD_INTEGRATION`.
- **Dependencies/integration:** Complements `65-integration.rules`; ordering comment indicates transitional compatibility.
- **Risks/study notes:** Dual integration variables can be confusing during debugging.

### `sources/base-system/systemd/rules.d/70-uaccess.rules.in`
- **Purpose:** Apply `uaccess` (and optional `xaccess-*`) tags to user-facing devices for ACL-based session access.
- **Important symbols/config:** many class/property matches (`ID_SECURITY_TOKEN`, `ID_SMARTCARD_READER`, scanners, media, DRM, KVM optional, debug appliances, maker tools, wallets, AV gear).
- **Dependencies/integration:** Consumed by `73-seat-late.rules` builtin `uaccess`; template-gated by `GROUP_RENDER_UACCESS`, `DEV_KVM_UACCESS`.
- **Risks/study notes:** Security-critical: overmatching grants user-session device access; undermatching breaks usability.

### `sources/base-system/systemd/rules.d/71-seat.rules.in`
- **Purpose:** Seat tagging/topology synthesis (`seat`, `master-of-seat`, autosession hints).
- **Important symbols/config:** matches for input/sound/hidraw/graphics/backlight/USB hubs/PCI bridge; `ID_AUTOSEAT`, `ID_FOR_SEAT`, special Mimo race workaround with retrigger.
- **Dependencies/integration:** Works with `uaccess`, `path_id`, and later seat finalization (`73-seat-late`).
- **Risks/study notes:** Complex hardware-specific heuristics and retrigger logic are race-prone.

### `sources/base-system/systemd/rules.d/73-seat-late.rules.in`
- **Purpose:** Finalize `ID_SEAT`, inherit from parent if needed, apply seat tag and ACL builtin.
- **Important symbols/config:** `ID_AUTOSEAT`, `ID_FOR_SEAT`, `TAG+="$env{ID_SEAT}"`, optional `RUN{builtin}+="uaccess"` with ACL.
- **Dependencies/integration:** End-of-pipeline seat/access convergence point.
- **Risks/study notes:** Miscomputed `ID_FOR_SEAT` can fragment seats; ACL application depends on correct tagging upstream.

### `sources/base-system/systemd/rules.d/75-net-description.rules`
- **Purpose:** Enrich net devices with hwdb metadata and run `net_id`.
- **Important symbols/config:** `net:naming:dr$env{ID_NET_DRIVER}:`, USB/PCH hwdb import paths, `IMPORT{builtin}="net_id"`.
- **Dependencies/integration:** Feeds naming and descriptive properties for later link setup.
- **Risks/study notes:** Driver-name-based hwdb keys require consistent kernel driver IDs.

### `sources/base-system/systemd/rules.d/75-probe_mtd.rules`
- **Purpose:** Probe read-only MTD nodes on add.
- **Important symbols/config:** `IMPORT{program}="mtd_probe $devnode"` for `mtd*ro`.
- **Dependencies/integration:** Supplies MTD metadata used by other components.
- **Risks/study notes:** Limited scope; probe tool behavior determines value.

### `sources/base-system/systemd/rules.d/78-sound-card.rules`
- **Purpose:** Synchronize ALSA card readiness semantics and classify sound form factor/class.
- **Important symbols/config:** `SOUND_INITIALIZED`, synthetic `change` trigger via `controlC*`, `ID_ID`, `SOUND_FORM_FACTOR`, `SOUND_CLASS`, bus/path imports.
- **Dependencies/integration:** Consumed by sound stacks needing stable post-init state; integrates hwdb/usb/firewire/pci/path.
- **Risks/study notes:** Highly order-sensitive workaround; misclassification from model-string heuristics is possible.

### `sources/base-system/systemd/rules.d/80-drivers.rules`
- **Purpose:** Opportunistic kernel module autoloading on add/modalias and specific subsystem conditions.
- **Important symbols/config:** `kmod load` builtin; targeted loads (`tifm_*`, `ms_block`, `i2o_block`, `ppdev`, `sm_ftl`).
- **Dependencies/integration:** Installed only when `HAVE_KMOD`.
- **Risks/study notes:** Broad modalias loading can pull unexpected modules; distro security posture may constrain autoloading.

### `sources/base-system/systemd/rules.d/80-net-setup-link.rules`
- **Purpose:** Apply `.link` policy (`net_setup_link`) and rename interfaces to `ID_NET_NAME` when set.
- **Important symbols/config:** `path_id`, `IMPORT{builtin}="net_setup_link"`, `NAME="$env{ID_NET_NAME}"`.
- **Dependencies/integration:** Core bridge between net_id metadata and final predictable names.
- **Risks/study notes:** Rename races/conflicts can still occur with competing userspace naming actors.

### `sources/base-system/systemd/rules.d/81-net-bridge.rules`
- **Purpose:** Set bridge-join behavior hints for special NIC scenarios.
- **Important symbols/config:** `ID_NET_BRING_UP_BEFORE_JOINING_BRIDGE=1`; TI switchdev detection via `devlink` command output.
- **Dependencies/integration:** Consumed by higher-level network management to pre-up interfaces.
- **Risks/study notes:** Runtime command parsing is brittle; path to `/usr/sbin/devlink` assumed.

### `sources/base-system/systemd/rules.d/81-net-dhcp.rules`
- **Purpose:** Mark interfaces needing broadcast DHCPOFFER handling.
- **Important symbols/config:** `ID_NET_DHCP_BROADCAST=1` for `qeth_l3`.
- **Dependencies/integration:** Used by `systemd-networkd` DHCPv4 client option logic.
- **Risks/study notes:** Minimal but architecture-specific (s390).

### `sources/base-system/systemd/rules.d/82-net-auto-link-local.rules`
- **Purpose:** Mark interfaces that should default to link-local-only behavior.
- **Important symbols/config:** `ID_NET_AUTO_LINK_LOCAL_ONLY=1` for `thunderbolt-net`.
- **Dependencies/integration:** Consumed by network policy components.
- **Risks/study notes:** Narrow rule; additional VID/PID matching delegated to hwdb file.

### `sources/base-system/systemd/rules.d/90-image-dissect.rules`
- **Purpose:** GPT auto root/designator symlinking with factory-reset awareness; image dissection metadata propagation.
- **Important symbols/config:** `ID_PART_GPT_AUTO_ROOT*`, `factory_reset status`, `dissect_image probe/copy`, `disk/by-designator/*`, LUKS/verity variants.
- **Dependencies/integration:** Ties block discovery to image-based boot workflows and reset semantics.
- **Risks/study notes:** Complex condition matrix; incorrect reset-state handling could target wrong root/designator path.

### `sources/base-system/systemd/rules.d/90-iocost.rules`
- **Purpose:** Lookup model-specific IO cost solutions and apply them to disks.
- **Important symbols/config:** model selection (`ID_MODEL` vs `ID_MODEL_FROM_DATABASE`), hwdb key `block::name:...:fwrev:...`, `IOCOST_SOLUTIONS`, `RUN+="iocost apply"`.
- **Dependencies/integration:** Requires hwdb data and userspace `iocost` helper.
- **Risks/study notes:** Mis-tuned profiles can degrade IO latency/throughput.

### `sources/base-system/systemd/rules.d/90-vconsole.rules.in`
- **Purpose:** Restart console setup when new virtual consoles appear.
- **Important symbols/config:** `vtconsole` add event triggers `systemd-vconsole-setup.service` restart.
- **Dependencies/integration:** Template uses `{{SYSTEMCTL_BINARY_PATH}}`; couples udev with console font/keymap state.
- **Risks/study notes:** Repeated add events may cause frequent restarts (non-blocking helps).

### `sources/base-system/systemd/rules.d/99-systemd.rules.in`
- **Purpose:** Final systemd integration layer: tagging devices for unit activation, readiness gating, aliases/wants, and per-device service hooks.
- **Important symbols/config:** `TAG+="systemd"`, `SYSTEMD_READY`, `SYSTEMD_WANTS`, `SYSTEMD_USER_WANTS`, `SYSTEMD_ALIAS`, many readiness suppressions (dm/md/loop/nbd/crypt), optional backlight block.
- **Dependencies/integration:** Central contract between udev properties and systemd device/unit orchestration.
- **Risks/study notes:** Highest orchestration impact; wrong readiness/tagging can break boot, mounts, or target activation.

### `sources/base-system/systemd/rules.d/README`
- **Purpose:** Human documentation for rule directory purpose and introspection.
- **Important symbols/config:** References `udev(7)`, `systemd-udevd.service(8)`, `systemd-analyze cat-config udev/rules.d`.
- **Dependencies/integration:** Guides operators/developers; no runtime behavior.
- **Risks/study notes:** Keep in sync with actual tooling and rule layout.

### `sources/base-system/systemd/rules.d/meson.build`
- **Purpose:** Build/install manifest for rules; handles conditional installation and `.in` templating via Jinja2.
- **Important symbols/config:** `rules`, `rules_in`, feature gates (`HAVE_KMOD`, `HAVE_DMI`, `ENABLE_LOGIND`, `HAVE_ACL`, `ENABLE_VCONSOLE`), `all_rules`, `buildable_rules`.
- **Dependencies/integration:** Determines which runtime policy files exist on a given build; template variable substitution source.
- **Risks/study notes:** Build-time feature toggles can drastically change runtime behavior; research should track enabled config matrix.

