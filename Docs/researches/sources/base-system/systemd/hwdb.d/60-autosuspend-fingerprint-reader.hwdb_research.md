# Research: sources/base-system/systemd/hwdb.d/60-autosuspend-fingerprint-reader.hwdb

Source group: `group-008430-e819f593b12a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `20-bluetooth-vendor-product.hwdb`
- **Purpose:** Maps Bluetooth Company Identifiers (and a few specific product IDs) to human-readable vendor/product names in udev properties.
- **Important symbols/config:** `bluetooth:vXXXX*` match keys; `ID_VENDOR_FROM_DATABASE`; occasional `bluetooth:vXXXXpYYYY*` with `ID_PRODUCT_FROM_DATABASE`.
- **Dependencies/data source:** Imported assigned-number data from Bluetooth SIG identifiers list.
- **Integration role:** Enriches device metadata shown by `udevadm`, logs, and desktop/system tools; supports consistent naming across stack.
- **Risks:** Data staleness (new vendor IDs missing), naming inconsistencies/typos, and occasional duplicate/rebranded vendor history strings.
- **Study notes:** This is declarative lookup only; precedence is match-specificity (product-level entries override vendor-only context).

## `20-dmi-id.hwdb`
- **Purpose:** Flags low-quality DMI strings as “rubbish” and applies targeted DMI normalization/fixes.
- **Important symbols/config:** `ID_*_IS_RUBBISH=1` flags (`SYS_VENDOR`, `PRODUCT_NAME`, `PRODUCT_VERSION`, `BOARD_VERSION`, `SKU`, `CHASSIS_ASSET_TAG`); targeted overrides like `ID_VENDOR_FROM_DATABASE=Lenovo`, `ID_CHASSIS=tablet|convertible`, and `ID_SYSFS_ATTRIBUTE_MODEL`.
- **Dependencies/data source:** DMI modalias values from firmware/SMBIOS; consumed by udev/systemd hardware database lookup.
- **Integration role:** Prevents bad firmware placeholders from polluting higher-level identity logic and downstream user-space display.
- **Risks:** Over-broad glob matches could hide legitimate values; vendor/model-specific fixes may age out as firmware naming changes.
- **Study notes:** Good example of “quality filter + exception fixups” in hwdb.

## `20-net-ifname.hwdb`
- **Purpose:** Small set of network-interface naming overrides.
- **Important symbols/config:** `ID_NET_NAME_FROM_DATABASE=idrac` for Dell iDRAC virtual USB NIC; `ID_NET_NAME_INCLUDE_DOMAIN=0` for Azure MANA PCI ID.
- **Dependencies/data source:** Device modalias matching (`usb:`/`pci:`) and systemd predictable naming logic.
- **Integration role:** Produces more stable/expected interface names in special environments.
- **Risks:** Very narrow rules; if vendor IDs change, naming behavior regresses silently.
- **Study notes:** Demonstrates hwdb influencing naming policy, not just descriptive labels.

## `20-pci-classes.hwdb`
- **Purpose:** Maps PCI class/subclass/programming-interface codes to readable taxonomy.
- **Important symbols/config:** `ID_PCI_CLASS_FROM_DATABASE`, `ID_PCI_SUBCLASS_FROM_DATABASE`, `ID_PCI_INTERFACE_FROM_DATABASE`; match keys encode `bc`/`sc`/`i` fields.
- **Dependencies/data source:** Imported from `pci.ids` class database.
- **Integration role:** Core semantic labeling for PCI enumeration, diagnostics, and UI tooling.
- **Risks:** If class spec evolves, missing entries reduce fidelity; typo risk in long interface matrix.
- **Study notes:** Hierarchical mapping (class → subclass → interface) is central; specificity increases downward.

## `20-sdio-classes.hwdb`
- **Purpose:** Maps SDIO class code (`cXX`) to class names.
- **Important symbols/config:** `sdio:cXXv*d*` keys; `ID_SDIO_CLASS_FROM_DATABASE`.
- **Dependencies/data source:** Imported from `sdio.ids`.
- **Integration role:** Adds coarse function identity for SDIO devices (UART, WLAN, Bluetooth, etc.).
- **Risks:** Limited class set; uncommon/new classes may remain unlabeled.
- **Study notes:** Class-only mapping complements the vendor/model file.

## `20-sdio-vendor-model.hwdb`
- **Purpose:** Maps SDIO vendor/device IDs to vendor and model names.
- **Important symbols/config:** `ID_VENDOR_FROM_DATABASE`, `ID_MODEL_FROM_DATABASE`; patterns like `sdio:c*vVVVVdDDDD*`.
- **Dependencies/data source:** Imported from `sdio.ids`.
- **Integration role:** Supplies concrete chipset/card names for SDIO hardware reporting and troubleshooting.
- **Risks:** Historical names and board-specific aliases can become ambiguous; coverage gaps for newer chips.
- **Study notes:** Pairs with `20-sdio-classes.hwdb` to provide both class and exact model context.

## `20-usb-classes.hwdb`
- **Purpose:** Maps USB class/subclass/protocol triplets to readable descriptors.
- **Important symbols/config:** `ID_USB_CLASS_FROM_DATABASE`, `ID_USB_SUBCLASS_FROM_DATABASE`, `ID_USB_PROTOCOL_FROM_DATABASE`; keys use `dc`, `dsc`, `dp`.
- **Dependencies/data source:** Imported from `usb.ids`.
- **Integration role:** Fundamental metadata for generic USB device characterization across user-space.
- **Risks:** USB IF class additions may lag; vendor-specific protocols are intentionally generic.
- **Study notes:** Heavily relied on for “unknown USB device” interpretation when VID/PID naming is absent.

## `20-vmbus-class.hwdb`
- **Purpose:** Maps Hyper-V VMBus GUIDs to service/device names.
- **Important symbols/config:** `vmbus:<guid>` keys; `ID_MODEL_FROM_DATABASE=Microsoft Hyper-V ...`.
- **Dependencies/data source:** Extracted from Linux Hyper-V headers (`hyperv.h`).
- **Integration role:** Makes synthetic Hyper-V devices understandable in virtualized guests.
- **Risks:** New Hyper-V channel GUIDs may be missing; opaque GUID format is easy to mistype.
- **Study notes:** This is virtualization-specific identity enrichment, not physical bus classification.

## `40-imds.hwdb`
- **Purpose:** Declares cloud Instance Metadata Service (IMDS) capability and request schema based on DMI fingerprints.
- **Important symbols/config:** `IMDS_VENDOR`, `IMDS_TOKEN_URL`, `IMDS_REFRESH_HEADER_NAME`, `IMDS_DATA_URL`, `IMDS_DATA_URL_SUFFIX`, `IMDS_TOKEN_HEADER_NAME`, `IMDS_EXTRA_HEADER*`, `IMDS_ADDRESS_IPV4/IPV6`, and well-known key paths (`IMDS_KEY_HOSTNAME`, `..._REGION`, `..._ZONE`, `..._SSH_KEY`, `..._USERDATA*`).
- **Dependencies/data source:** Vendor cloud IMDS docs (AWS, Azure, GCP, Hetzner, OCI, Scaleway, Tencent, Alibaba) plus DMI traits.
- **Integration role:** Standardizes cloud metadata discovery for system components without provider-specific hardcoding.
- **Risks:** API-version drift (notably Azure suffix), detection false positives/negatives from DMI quirks, and security sensitivity of metadata endpoints.
- **Study notes:** This file is effectively a provider capability matrix encoded as hwdb properties.

## `60-autosuspend-fingerprint-reader.hwdb`
- **Purpose:** Enables USB autosuspend policy for many fingerprint readers (and known unsupported ones) to improve power behavior.
- **Important symbols/config:** `ID_AUTOSUSPEND=1`, `ID_PERSIST=0`; grouped by libfprint driver families and VID/PID lists.
- **Dependencies/data source:** Generated from libfprint device tables (`fprint-list-udev-hwdb`).
- **Integration role:** Power-management tuning at udev level for fingerprint hardware.
- **Risks:** Aggressive autosuspend can expose firmware/driver resume bugs; generated list can drift from actual driver quality.
- **Study notes:** Includes “known unsupported devices” still forced to autosuspend/persist-off, indicating power policy is independent of biometric support status.

## `60-autosuspend.hwdb`
- **Purpose:** General autosuspend overrides for selected USB devices (smartcard, expansion cards, touchscreens, WWAN, etc.).
- **Important symbols/config:** `ID_AUTOSUSPEND`, optional `ID_AUTOSUSPEND_DELAY_MS`, optional `ID_PERSIST`.
- **Dependencies/data source:** Curated manual rules from field reports/issues.
- **Integration role:** Targeted power savings/stability tuning where defaults are suboptimal.
- **Risks:** Device-specific behavior may differ by firmware revision; too-short/long delay can hurt UX or battery.
- **Study notes:** Acts as a hand-maintained complement to large generated autosuspend lists.

## `60-evdev.hwdb`
- **Purpose:** Per-device input axis calibration/override for evdev absolute axes.
- **Important symbols/config:** `EVDEV_ABS_<axis>=<min>:<max>:<res>:<fuzz>:<flat>`; matching via modalias and/or input-name + DMI patterns.
- **Dependencies/data source:** `60-evdev.rules` lookup construction, kernel input capability exports, vendor/model-specific observations.
- **Integration role:** Corrects broken/poor firmware defaults so libinput/userspace get sane ranges/resolution.
- **Risks:** Pattern fragility (name/DMI changes), stale calibration, and overfitting across close model variants.
- **Study notes:** Critical for touchpad/tablet usability; includes bug-workarounds (e.g., invalid pressure range fixes).

## `60-input-id.hwdb`
- **Purpose:** Overrides misclassified input device types from `input_id` builtin.
- **Important symbols/config:** `ID_INPUT` and `ID_INPUT_*` flags (mouse, joystick, pointingstick, tablet, etc.), using set/unset (`1`, `0`, or empty assignment for clearing).
- **Dependencies/data source:** `60-input-id.rules` key generation (`id-input:...`) and real-world device quirks.
- **Integration role:** Ensures correct capability labeling, affecting seat assignment, desktop behavior, and input stack policy.
- **Risks:** Mis-override can hide real capabilities; modalias precision is essential to avoid collateral changes.
- **Study notes:** This file should stay exception-only; comments explicitly discourage using it for size/integration metadata.

