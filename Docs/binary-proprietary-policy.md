# Binary And Proprietary Policy

Generated: 2026-05-22

This repository is for source study. It may document binary/proprietary
integration points, but it should not vendor binary package payloads,
proprietary redistributables, firmware capsules, or local package caches.

## Definitions

- **Source** - human-readable source, build files, schemas, tests, and
  configuration needed to understand or rebuild a component.
- **Generated binary** - object files, shared libraries, firmware images,
  package archives, disk images, shader blobs, compiled Java archives, and
  similar generated artifacts.
- **Firmware blob** - vendor-provided binary firmware or CPU microcode loaded by
  kernel drivers, bootloaders, initramfs, fwupd, or device update tools.
- **Proprietary integration component** - a package used by real Arch systems
  but not backed by public source suitable for study, for example Steam client
  or NVIDIA proprietary userspace libraries.
- **Tracked upstream fixture** - a small binary fixture that exists inside an
  upstream source repository for compatibility tests. These may remain inside a
  submodule because they are part of upstream, but they are excluded from source
  counts.

## Repository Rules

1. Keep upstream source repositories as shallow git submodules where practical.
2. Do not commit local package archives, pacman caches, ISO images, VM images,
   firmware payload mirrors, proprietary installers, or binary driver packages.
3. Do not count firmware blobs, generated binaries, package archives, checked-in
   VM firmware payloads, or upstream binary fixtures as source lines.
4. When an Arch package is binary-only or blob-heavy, document its integration
   path and source-adjacent counterparts instead of trying to reverse engineer
   the payload.
5. Clone the Linux kernel and similar case-sensitive trees only on a
   case-sensitive filesystem.

## Blob-Only Or Blob-Heavy Arch Areas

| Area | Arch examples | Source-study counterpart |
|---|---|---|
| Linux firmware | `linux-firmware`, split vendor firmware packages | Kernel driver firmware loading paths, udev, mkinitcpio/dracut hooks |
| CPU microcode | `amd-ucode`, `intel-ucode` | Bootloader/initramfs delivery and update flow |
| AMD GPU firmware | `linux-firmware-amdgpu` | Linux `amdgpu`, Mesa RADV/radeonsi, libdrm |
| Intel GPU/media firmware | Intel firmware packages | Linux `i915`/`xe`, Mesa ANV/Iris, `intel-media-driver`, `libva` |
| NVIDIA proprietary userspace | `nvidia-utils`, `lib32-nvidia-utils`, `opencl-nvidia` | `nvidia-open` kernel module source, Mesa Nouveau/NVK, loader integration |
| Broadcom STA wireless | `broadcom-wl`, `broadcom-wl-dkms` | In-kernel `brcmsmac`, `brcmfmac`, `b43` where hardware supports them |
| Vendor firmware updates | LVFS payloads via `fwupd` | `fwupd`, LVFS metadata/tooling; not capsule contents |
| Steam client | `steam` | Proton, Wine, DXVK, VKD3D-Proton, gamescope, MangoHud, GameMode |
| VM firmware payloads | QEMU `pc-bios` blobs, OVMF packages | EDK2, SeaBIOS, iPXE, OpenSBI, SLOF, U-Boot, skiboot source trees |
| Proprietary desktop apps | Discord, Spotify, Zoom, Slack style packages | Packaging/integration notes only unless upstream source exists |

## Upstream Binary Artifacts Found Locally

These artifacts may appear inside cloned upstream repositories. Keep them as
part of the upstream checkout, but exclude them from source counts.

| Path pattern | Reason |
|---|---|
| `sources/virtualization-containers/qemu/pc-bios/**` | VM firmware and ROM payloads checked into QEMU |
| `sources/virtualization-containers/qemu/linux-user/**/vdso*.so` | Prebuilt VDSO artifacts |
| `sources/desktop/qtbase/**/*.qsb` | Qt precompiled shader packages |
| `sources/desktop/qtbase/**/*.spv` | SPIR-V shader blobs/examples |
| `sources/desktop/qtbase/**/gradle-wrapper.jar` | Java binary wrapper |
| `sources/desktop/qtbase/tests/**/*.bin` | Serialized compatibility fixtures |
| `sources/gaming/wine/**/*.bin` | Media/test vectors and binary compatibility fixtures |
| `sources/gaming/proton/icu/*.tar.*` | Prebuilt ICU archives |
| `sources/graphics/mesa/**/*.fw` | Firmware reference/test payloads |
| `sources/base-system/systemd/test/dmidecode-dumps/*.bin` | Hardware DMI dump fixtures |
| `sources/desktop/kwin/autotests/**/*.bin` | EDID/test fixtures |
| `sources/desktop/kwin/autotests/**/*.icc` | Color profile fixtures |
| `sources/desktop/kwin/autotests/**/*.icm` | Color profile fixtures |

## Source Count Exclusions

Inventory scripts should exclude these globs before line counting:

```text
sources/kernel-firmware/linux-firmware/**
sources/blob-firmware/**
sources/proprietary/**
sources/binary-packages/**
sources/**/pc-bios/**
sources/**/linux-user/**/vdso*.so
sources/**/tests/**/*.bin
sources/**/autotests/**/*.bin
sources/**/autotests/**/*.icc
sources/**/autotests/**/*.icm
sources/**/gradle-wrapper.jar
sources/**/icu/*.tar.*
sources/**/*.fw
sources/**/*.ucode
sources/**/*.rom
sources/**/*.fd
sources/**/*.fd.bz2
sources/**/*.dtb
sources/**/*.dtbo
sources/**/*.qsb
sources/**/*.spv
sources/**/*.jar
sources/**/*.so
sources/**/*.a
sources/**/*.o
sources/**/*.dll
sources/**/*.exe
sources/**/*.pkg.tar.*
```

## Firmware Policy

`linux-firmware` is useful to understand practical hardware integration, but it
is not source coverage. If it is needed locally, clone it into an ignored
quarantine path or an external case-sensitive volume, and treat it as firmware
inventory only.
