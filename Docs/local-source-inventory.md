# Local Source Inventory

Generated: 2026-05-22

This document records what is currently cloned locally in this workspace and
what is still missing from the broader Arch/Linux desktop system source map.

Binary blobs are not counted as source. See
`Docs/binary-proprietary-policy.md` for the policy on firmware blobs,
proprietary packages, upstream binary fixtures, and source count exclusions.

## Current Totals

The current checkout uses shallow git submodules for source trees and Arch
package recipes. The line count excludes detected binary files and path classes
listed in the binary/proprietary policy.

| Metric | Count |
|---|---:|
| Submodules cloned | 162 |
| Tracked files | 293,018 |
| Tracked text files | 274,265 |
| Text lines | 95,333,096 |
| Code-like files | 176,818 |
| Code-like lines | 62,058,220 |
| Detected binary/fixture files skipped | 17,400 |

## Current Coverage

The local tree is now broad enough for serious Arch/Linux system study outside
the explicitly excluded browser and compiler/toolchain scope.

Strongly covered locally:

- Arch install/package basics: `pacman`, `devtools`, `archiso`,
  `arch-install-scripts`, `archinstall`, `mkinitcpio`, `mkinitcpio-archiso`,
  `aurweb`.
- Official Arch packaging recipes for the core base path: `base`,
  `base-devel`, `linux`, `linux-firmware`, `pacman`, `systemd`, `glibc`,
  `coreutils`, `bash`, `util-linux`, `kmod`, `procps-ng`, `dbus`,
  `networkmanager`, `bluez`, storage/security/network packages, and related
  meta/data packages.
- Base runtime and userland: `systemd`, `glibc`, GNU base tools, `util-linux`,
  `kmod`, `procps`, `dbus`, `polkit`, `sudo`, PAM/shadow, curl/libarchive,
  hardware ID utilities, and core storage/network tools.
- Graphics: Mesa, libdrm, Wayland, Xorg/Xwayland, Vulkan headers/loader/tools
  and validation layers, wlroots.
- KDE-first desktop path: Qt base, KWin, Plasma desktop/workspace,
  System Settings, SDDM, Powerdevil, KScreen/libkscreen, portals.
- GNOME/GTK entry path: GLib, GTK, Mutter, GNOME Shell, GNOME Control Center,
  GNOME/KDE/GTK portal backends.
- Input and Chinese input foundations: libinput, xkeyboard-config,
  libxkbcommon, fcitx5, librime.
- Multimedia: PipeWire, WirePlumber, ALSA lib/utils/UCM, SOF source, FFmpeg,
  GStreamer, libcamera, v4l-utils.
- Gaming compatibility: Wine, Proton, DXVK, VKD3D-Proton, DXVK-NVAPI,
  GameMode, MangoHud, Gamescope.
- Virtualization/containers: QEMU, Podman, Buildah, Skopeo, containerd, runc,
  crun, conmon, Moby, libvirt, Distrobox.
- Security/crypto basics: OpenSSL, GnuTLS, GnuPG, libcap.

## Current Local Sources By Category

| Category | Submodules |
|---|---:|
| `sources/arch-packaging` | 51 |
| `sources/base-system` | 43 |
| `sources/desktop` | 20 |
| `sources/gaming` | 8 |
| `sources/graphics` | 10 |
| `sources/input` | 5 |
| `sources/multimedia` | 10 |
| `sources/security` | 4 |
| `sources/virtualization-containers` | 11 |

## Largest Local Source Trees

| Path | Code-like lines |
|---|---:|
| `sources/gaming/wine` | 8,008,383 |
| `sources/graphics/mesa` | 5,586,069 |
| `sources/desktop/qtbase` | 4,606,595 |
| `sources/multimedia/gstreamer` | 4,162,096 |
| `sources/virtualization-containers/qemu` | 3,039,019 |
| `sources/virtualization-containers/moby` | 2,917,082 |
| `sources/virtualization-containers/podman` | 2,501,889 |
| `sources/base-system/glibc` | 2,169,286 |
| `sources/multimedia/ffmpeg` | 2,035,104 |
| `sources/gaming/proton` | 1,826,495 |
| `sources/virtualization-containers/containerd` | 1,557,299 |
| `sources/base-system/systemd` | 1,391,072 |
| `sources/desktop/gtk` | 1,339,742 |
| `sources/virtualization-containers/libvirt` | 1,338,848 |
| `sources/security/openssl` | 1,293,715 |

## Not Yet Comprehensive

This repository is much broader than the first pass, but it is not proven
complete. The remaining gaps are tracked explicitly instead of being hidden.

### Must Clone On Case-Sensitive Filesystem

These were not kept as normal submodules on the current macOS volume because
case-insensitive APFS made the worktree dirty immediately.

- `linux` - `https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git`
- `iptables` - `https://git.netfilter.org/iptables`
- `upower` - `https://gitlab.freedesktop.org/upower/upower.git`

Use:

```sh
scripts/clone-case-sensitive-sources.sh ~/Code/linux-src
```

### Blob/Firmware Integration Only

These are important to an installable Arch system, but they are not source
coverage.

- `linux-firmware` upstream payload tree: mostly firmware blobs plus metadata.
- CPU microcode: `amd-ucode`, `intel-ucode`.
- NVIDIA proprietary userspace packages: `nvidia-utils`,
  `lib32-nvidia-utils`, `opencl-nvidia`, CUDA/profiling libraries.
- Broadcom STA proprietary driver packages: `broadcom-wl`,
  `broadcom-wl-dkms`.
- Steam client and commercial launchers: proprietary integration only.
- LVFS/vendor firmware capsules delivered through `fwupd`.

### Still Worth Adding As Source

High-value source gaps that remain after the current pull:

- Firmware/update tooling: `fwupd`, `fwupd-efi`, `lvfs-website`.
- Secure Boot and bootloaders: `grub`, `sbctl`, `sbsigntools`, `mokutil`,
  `dracut`, `booster`.
- Arch distribution QA/release: `dbscripts`, `namcap`, `archlinux-keyring`,
  `pacman-contrib`, `arch-audit`, `archweb`, `pkgstats`, `rebuilderd`,
  reproducible package tooling.
- More base tools: `xz`, `bzip2`, `less`, `which`, `nano`, `inetutils`,
  `gettext`, `psmisc`, `man-db`, `man-pages`, `tz`, `fakeroot`, `debugedit`,
  `patch`, `pkgconf`.
- More storage: `ntfs-3g`, `xfsprogs`, `f2fs-tools`, `mdadm`, `parted`,
  `gptfdisk`, `mtools`, `smartmontools`, `hdparm`, `nvme-cli`, `udisks`,
  `libblockdev`.
- More network: `iputils`, `dhcpcd`, `wpa_supplicant`, `libnftnl`,
  `conntrack-tools`, `firewalld`, `openvpn`, `wireguard-tools`, `dnsmasq`,
  `netctl`, `ModemManager`, `libmbim`, `libqmi`,
  `mobile-broadband-provider-info`, `wireless-regdb`, `avahi`.
- More graphics/media acceleration: `libdisplay-info`, `libliftoff`, `libei`,
  `pixman`, `cairo`, `libepoxy`, `virglrenderer`, `libglvnd`, `libva`,
  `libva-utils`, `intel-media-driver`, `libvdpau`, `vdpauinfo`, `oneVPL`.
- More KDE/Qt: `qtdeclarative`, `qtwayland`, `qtsvg`, `qttools`,
  `qtmultimedia`, `extra-cmake-modules`, `kconfig`, `kcoreaddons`, `ki18n`,
  `kio`, `kservice`, `kwindowsystem`, `kglobalaccel`, `solid`,
  `networkmanager-qt`, `bluez-qt`, `plasma-nm`, `bluedevil`, `kpipewire`,
  `dolphin`, `konsole`.
- More GNOME/GTK/font stack: `gobject-introspection`, `pango`, `harfbuzz`,
  `fontconfig`, `freetype`, `gdk-pixbuf`, `librsvg`, `libadwaita`,
  `gsettings-desktop-schemas`, `gnome-session`, `gdm`,
  `gnome-settings-daemon`, `gvfs`, `nautilus`, `gnome-keyring`, `libsecret`,
  `dconf`.
- More input/fonts: `fcitx5-qt`, `fcitx5-gtk`, `fcitx5-chinese-addons`,
  `fcitx5-rime`, `ibus`, `ibus-libpinyin`, `libpinyin`, `noto-cjk`,
  `liberation-fonts`.
- Printing/scanning: `cups`, `cups-filters`, `libcupsfilters`, `pappl`,
  `system-config-printer`, `sane-backends`, `simple-scan`.
- Laptop/device support: `switcheroo-control`, `rtkit`, `thermald`, `TLP`,
  `bolt`, `fprintd`, `libfprint`, `iio-sensor-proxy`, `brightnessctl`,
  `acpid`.
- VM/container adjuncts: `virt-manager`, `virt-viewer`, `spice`, `spice-gtk`,
  `usbredir`, `edk2`, `seabios`, `swtpm`, `cni`, CNI plugins, `netavark`,
  `aardvark-dns`, `containers/storage`, `containers/image`, `composefs`.
- Gaming adjuncts: `umu-launcher`, `umu-protonfixes`, `protontricks`,
  `winetricks`, `lutris`, `Bottles`, `OpenXR-SDK`, `Monado`, `libstrangle`.

## Remote Status

The private GitHub repository exists:

- `https://github.com/weiyangzen/learn_archlinux`

The current remote uses HTTPS because local SSH authenticates to GitHub as
`catalystfrank`, which does not have SSH access to this private repository.
