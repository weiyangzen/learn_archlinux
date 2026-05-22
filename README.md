# learn_archlinux

Private study workspace for Arch Linux system internals and integration.

This repository tracks upstream source trees as shallow git submodules under
`sources/`. The goal is to study and integrate the parts of a practical
Arch-based operating system, not to vendor every upstream repository into this
repository history.

## Layout

- `Docs/` - source map, study notes, architecture notes
- `sources/kernel-firmware/` - Linux kernel, firmware, microcode-related trees
- `sources/graphics/` - Mesa, Wayland, Xorg, DRM, Vulkan
- `sources/desktop/` - KDE, GNOME, Qt, GTK
- `sources/base-system/` - systemd, glibc, core tools, boot and package basics
- `sources/multimedia/` - audio/video/media stack
- `sources/gaming/` - Wine/Proton/DXVK/VKD3D integration sources
- `sources/virtualization-containers/` - QEMU, Podman, Docker/Moby, container tools
- `sources/arch-packaging/` - Arch packaging and release tooling

Binary/proprietary handling is documented in
`Docs/binary-proprietary-policy.md`. In short: this is a source-study
repository; firmware blobs, proprietary package payloads, package caches, ISO
images, and VM images should stay out of the root repository and out of source
line counts.

## Clone Policy

Large projects are added as shallow submodules where possible:

```sh
git submodule update --init --depth 1 --jobs 4
```

For deep archaeology, fetch full history only for the specific project being
studied.

## macOS Filesystem Warning

Some upstreams, especially the Linux kernel, contain paths whose names differ
only by case. A normal macOS APFS volume is usually case-insensitive, which can
make a fresh Linux checkout appear modified immediately.

Clone these trees on a case-sensitive filesystem:

- `sources/kernel-firmware/linux`
- `sources/kernel-firmware/linux-firmware`

Recommended options:

- a case-sensitive APFS sparsebundle mounted under `~/Code/linux-src`
- a Linux VM volume
- an external case-sensitive APFS disk
