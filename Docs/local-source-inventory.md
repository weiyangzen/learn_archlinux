# Local Source Inventory

Generated: 2026-05-22

This document records what is currently cloned locally in this workspace and
what is still missing from the broader Arch/Linux desktop system source map.

Binary blobs are not counted as source. The line count below excludes detected
binary files and reports two numbers:

- **Text lines** - all tracked text files, including docs, tests, configs,
  build scripts, generated-looking text, examples, and code.
- **Code-like lines** - tracked text files with common source/config/build file
  extensions or source-oriented filenames. This is an approximate physical line
  count, not a strict semantic SLOC count.

## Current Totals

| Metric | Count |
|---|---:|
| Submodules cloned | 28 |
| Tracked files | 132,842 |
| Tracked text files | 125,352 |
| Text lines | 50,113,666 |
| Code-like files | 91,210 |
| Code-like lines | 33,406,650 |
| Detected binary files skipped | 7,380 |

## Current Local Sources

| Path | Files | Text lines | Code-like lines |
|---|---:|---:|---:|
| `sources/arch-packaging/pacman` | 832 | 292,802 | 59,068 |
| `sources/arch-packaging/archiso` | 138 | 6,497 | 1,148 |
| `sources/arch-packaging/arch-install-scripts` | 26 | 2,020 | 748 |
| `sources/arch-packaging/archinstall` | 309 | 110,799 | 25,437 |
| `sources/base-system/systemd` | 7,237 | 2,319,325 | 1,391,072 |
| `sources/base-system/glibc` | 20,833 | 5,515,280 | 2,169,286 |
| `sources/base-system/util-linux` | 3,809 | 2,210,952 | 287,318 |
| `sources/graphics/mesa` | 12,647 | 6,088,403 | 5,586,069 |
| `sources/graphics/drm` | 320 | 93,330 | 87,595 |
| `sources/graphics/wayland` | 200 | 57,668 | 49,703 |
| `sources/graphics/wayland-protocols` | 149 | 24,351 | 22,731 |
| `sources/graphics/xserver` | 1,567 | 581,460 | 543,588 |
| `sources/multimedia/pipewire` | 1,405 | 513,232 | 447,195 |
| `sources/multimedia/wireplumber` | 495 | 100,401 | 82,846 |
| `sources/multimedia/alsa-lib` | 385 | 158,659 | 155,623 |
| `sources/base-system/networkmanager` | 2,503 | 1,802,217 | 737,733 |
| `sources/base-system/bluez` | 997 | 590,776 | 531,439 |
| `sources/desktop/qtbase` | 23,629 | 6,527,413 | 4,606,595 |
| `sources/desktop/kwin` | 3,233 | 1,353,410 | 384,376 |
| `sources/desktop/plasma-desktop` | 4,614 | 1,381,057 | 125,066 |
| `sources/desktop/plasma-workspace` | 7,946 | 1,820,729 | 248,951 |
| `sources/gaming/wine` | 12,183 | 9,637,094 | 8,008,383 |
| `sources/gaming/proton` | 3,539 | 2,157,893 | 1,826,495 |
| `sources/gaming/dxvk` | 620 | 192,666 | 192,057 |
| `sources/gaming/vkd3d-proton` | 1,892 | 303,919 | 284,258 |
| `sources/virtualization-containers/qemu` | 11,106 | 3,529,065 | 3,049,348 |
| `sources/virtualization-containers/podman` | 10,027 | 2,722,104 | 2,501,889 |
| `sources/virtualization-containers/distrobox` | 201 | 20,144 | 633 |

## Coverage Status

This local checkout is broad enough to start studying the major desktop Linux
integration layers, but it is not comprehensive.

Current coverage is strongest for:

- Arch install/package basics: pacman, archiso, archinstall, install scripts.
- Base runtime: systemd, glibc, util-linux.
- Graphics: Mesa, libdrm, Wayland, Xorg/Xwayland.
- KDE-first desktop path: Qt base, KWin, Plasma desktop/workspace.
- Audio and Bluetooth/network basics: PipeWire, WirePlumber, ALSA lib,
  NetworkManager, BlueZ.
- Gaming compatibility: Wine, Proton, DXVK, VKD3D-Proton.
- Virtualization/container basics: QEMU, Podman, Distrobox.

## Missing Source Areas

### Kernel And Firmware

- `linux` - intentionally not kept in this repository on the current macOS
  volume because Linux has case-sensitive path collisions. Clone it on a
  case-sensitive filesystem with `scripts/clone-case-sensitive-sources.sh`.
- `linux-firmware` - mostly firmware blobs rather than source. Keep it for
  hardware integration study, but do not count it as source code.
- `fwupd` - firmware update daemon source.
- Vendor-specific open kernel modules and userspace tooling where applicable,
  such as AMD/ROCm tooling or NVIDIA open kernel modules. NVIDIA proprietary
  userspace driver components are not fully open source.

### Arch Distribution And Packaging

- `devtools` - official Arch package build tooling.
- `mkinitcpio` and `mkinitcpio-archiso` - initramfs tooling.
- `aurweb` - AUR backend source.
- Official Arch package Git repositories / PKGBUILDs. Arch packages are not a
  single monorepo; full coverage means cloning package repos by package name or
  using Arch package source tooling.
- `namcap`, `dbscripts`, `reproducible` and related Arch release/QA tools.

### Base Userland

- GNU `coreutils`, `bash`, `grep`, `sed`, `gawk`, `findutils`, `tar`, `gzip`,
  `xz`, `zstd`, and related base command-line tools.
- `kmod`, `procps-ng`, `iproute2`, `nftables`, `iptables`, `openssh`, `sudo`.
- `dbus`, `polkit`, PAM modules, shadow/passwd tooling.
- Boot/storage/security tools: `grub`, `efibootmgr`, `btrfs-progs`,
  `cryptsetup`, `lvm2`, `e2fsprogs`, `dosfstools`, `exfatprogs`, `ntfs-3g`.

### Laptop, Network, And Power

- `iwd` or `wpa_supplicant`.
- `upower`, `power-profiles-daemon`, `switcheroo-control`.
- Printing/scanning stack: `cups`, `sane`.
- Input stack: `libinput`, `xkeyboard-config`, `fcitx5`, Rime and CJK input
  method components.

### Graphics Stack

- Vulkan loader/tools/validation layers.
- `mesa-demos`, `libva`, `libvdpau`, VA-API drivers.
- `wlroots` for wlroots-based compositor study.
- Display/login/session tools such as SDDM, greetd, seatd, xdg-user-dirs.

### Desktop Stack

- More KDE Frameworks modules. The current KDE checkout only has a few Plasma
  surface components and Qt base.
- More Qt modules beyond `qtbase`, such as `qtdeclarative`, `qtwayland`,
  `qtmultimedia`, `qttools`.
- GTK/GNOME path: `gtk`, `glib`, `mutter`, `gnome-shell`,
  `gnome-control-center`, `gsettings-desktop-schemas`, `nautilus`.
- Desktop portals: `xdg-desktop-portal`, KDE/GNOME portal backends.

### Multimedia

- `ffmpeg`, `gstreamer`, `gst-plugins-*`.
- `alsa-utils`, `sof`, `libcamera`, `v4l-utils`.
- Codec and hardware acceleration libraries such as `libva`, `oneVPL`, and
  related open components.

### Gaming

- `gamemode`, `mangohud`, `gamescope`.
- Wine ecosystem dependencies and Proton subprojects not pulled recursively.
- Steam client itself is proprietary and should not be counted as available
  source.

### Virtualization And Containers

- `buildah`, `skopeo`, `containerd`, `runc`, `moby`, `libvirt`.
- CNI plugins and OCI image/spec repositories.
- Firecracker/Kata-style sources if studying lightweight VM isolation.

### Security, Crypto, And Trust

- `openssl`, `gnutls`, `libgcrypt`, `gpg`, `pacman-key` related tooling.
- `audit`, `apparmor` or SELinux userspace if those profiles become part of the
  target system.

## Remote Status

The private GitHub repository exists:

- `https://github.com/weiyangzen/learn_archlinux`

The initial commit has been pushed over HTTPS. SSH currently authenticates to
GitHub as `catalystfrank`, and GitHub reports that identity cannot access
`weiyangzen/learn_archlinux` over SSH.
