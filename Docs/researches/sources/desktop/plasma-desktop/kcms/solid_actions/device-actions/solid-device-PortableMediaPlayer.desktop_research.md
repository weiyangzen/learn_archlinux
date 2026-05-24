# Research: sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-PortableMediaPlayer.desktop

Source group: `group-011913-d9b4cc57d33a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/CMakeLists.txt`
- **Purpose:** Installs all `*.desktop` action-definition files in this directory.
- **Important symbols/config:** `file(GLOB desktopfile *.desktop)` and `install(FILES ... DESTINATION ${KDE_INSTALL_DATADIR}/solid/devices)`.
- **Dependencies:** CMake; KDE install dir variable `KDE_INSTALL_DATADIR`.
- **Integration role:** Build-time packaging bridge from source metadata to runtime lookup path (`.../solid/devices`).
- **Risks:** `GLOB` without `CONFIGURE_DEPENDS` can miss newly added files until CMake reconfigure.
- **Study notes:** This file is pure install plumbing; behavior is driven entirely by `.desktop` contents.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-Battery.desktop`
- **Purpose:** Declares displayable action labels for Solid devices of type `Battery`.
- **Important symbols/config:** `X-KDE-ServiceTypes=SolidDevice`, `X-KDE-Solid-Actions-Type=Battery`, and actions `chargePercent;chargeState;plugged;rechargeable;type`.
- **Dependencies:** KDE `.desktop` service parser; Solid battery interface/property model; localization via `Name[locale]`.
- **Integration role:** Provides human-readable labels for battery properties in Solid-action consumers (likely KCM/UI tooling under `solid_actions`).
- **Risks:** Property/action key mismatch with backend would hide or mislabel fields; heavy translation surface increases inconsistency risk.
- **Study notes:** Structure is metadata-only, no logic; action keys are the contract surface.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-Block.desktop`
- **Purpose:** Metadata for Solid `Block` devices (block-node identity fields).
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=Block`; actions `device;major;minor`.
- **Dependencies:** Same service parsing stack; Solid block-device properties.
- **Integration role:** Maps low-level block info to localized UI labels.
- **Risks:** Ambiguity in `major/minor` wording across locales may confuse users; backend key drift breaks display.
- **Study notes:** Minimal schema compared to storage/optical files; likely foundational identifiers.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-Camera.desktop`
- **Purpose:** Defines labels for camera-related Solid device capabilities.
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=Camera`; actions `supportedDrivers;supportedProtocols`.
- **Dependencies:** Solid camera capability properties and KDE service metadata loading.
- **Integration role:** Exposes supported transport/driver capability fields for camera devices.
- **Risks:** Terminology varies by locale (“drivers/protocols”) and can be inconsistent; if camera backend changes keys, labels stale.
- **Study notes:** Very small schema; semantically mirrors portable-media-player file.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-OpticalDisc.desktop`
- **Purpose:** Rich property-label map for inserted optical media (disc state/content/filesystem).
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=OpticalDisc`; actions include `appendable`, `blank`, `rewritable`, `discType`, `fsType`, `usage`, `uuid`, etc.
- **Dependencies:** Solid optical-disc property provider, KDE metadata loader, localization keys.
- **Integration role:** UI vocabulary layer for disc attributes and current medium state.
- **Risks:** Largest action set here increases maintenance burden; overlap with storage-volume keys can diverge over time.
- **Study notes:** Good file for understanding naming conventions reused across storage-related types (`fsType`, `label`, `size`, `usage`, `uuid`).

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-OpticalDrive.desktop`
- **Purpose:** Labels for optical drive hardware capabilities (not disc contents).
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=OpticalDrive`; actions `bus;driveType;hotpluggable;readSpeed;removable;size;supportedMedia;writeSpeed;writeSpeeds`.
- **Dependencies:** Solid optical-drive capability model and KDE desktop-service parsing.
- **Integration role:** Separates drive hardware characteristics from media characteristics.
- **Risks:** Similar keys to `StorageDrive` (`bus`, `driveType`, `hotpluggable`, `removable`, `size`) can cause inconsistent UX if definitions drift.
- **Study notes:** Distinction between `writeSpeed` and `writeSpeeds` implies single current vs supported set semantics.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-PortableMediaPlayer.desktop`
- **Purpose:** Metadata labels for portable media player devices.
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=PortableMediaPlayer`; actions `supportedDrivers;supportedProtocols`.
- **Dependencies:** Solid portable-media-player interface + KDE service parsing/localization.
- **Integration role:** Presents protocol/driver capability fields for PMP devices.
- **Risks:** File is near-duplicate of camera schema; duplication can cause divergence or copy-paste translation errors.
- **Study notes:** Candidate for template/shared generation if project ever refactors metadata maintenance.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-Processor.desktop`
- **Purpose:** Labels for processor capability/performance fields.
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=Processor`; actions `canChangeFrequency;instructionSets;maxSpeed;number`.
- **Dependencies:** Solid processor information provider and KDE metadata consumption.
- **Integration role:** Bridges hardware CPU attributes to localized UI terms.
- **Risks:** Hardware terminology localization can be lossy; key naming must stay aligned with Solid processor property names.
- **Study notes:** Compact but semantically dense; useful for mapping capability boolean (`canChangeFrequency`) plus quantitative fields.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-StorageAccess.desktop`
- **Purpose:** Labels for mount/access-layer properties of storage objects.
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=StorageAccess`; actions `accessible;filePath`.
- **Dependencies:** Solid storage-access interface; KDE service metadata.
- **Integration role:** Represents current access state and mount path-like location.
- **Risks:** `filePath` meaning may vary by backend/platform; user-facing ambiguity if not contextualized by consuming UI.
- **Study notes:** Functional complement to `StorageDrive`/`StorageVolume` (state/path vs physical/logical media metadata).

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-StorageDrive.desktop`
- **Purpose:** Labels for storage drive hardware attributes.
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=StorageDrive`; actions `bus;driveType;hotpluggable;removable;size`.
- **Dependencies:** Solid storage-drive interface and KDE service parser.
- **Integration role:** Hardware-level storage info layer; parallels part of optical-drive schema.
- **Risks:** High overlap with optical-drive keys creates synchronization risk in translations/wording.
- **Study notes:** Acts as the generic drive counterpart; optical-drive file extends with optical-specific speed/media actions.

## FILE: `sources/desktop/plasma-desktop/kcms/solid_actions/device-actions/solid-device-StorageVolume.desktop`
- **Purpose:** Labels for logical volume/filesystem-level properties.
- **Important symbols/config:** `X-KDE-Solid-Actions-Type=StorageVolume`; actions `fsType;ignored;label;size;usage;uuid`.
- **Dependencies:** Solid storage-volume interface and KDE metadata/localization handling.
- **Integration role:** UI-facing description of mounted/unmounted volume identity and consumption metrics.
- **Risks:** Overlap with optical-disc actions (`fsType`, `label`, `size`, `usage`, `uuid`) can drift semantically; `ignored` meaning depends on policy outside this file.
- **Study notes:** Central for filesystem-centric views; pairs naturally with `StorageAccess` for full user-visible state.

