# Target Source Repositories

Generated: 2026-05-22

This document is the initial source map for studying the Linux/Arch system
stack behind a usable Arch-based operating system. It intentionally excludes
large cross-OS application/toolchain projects requested out of scope here, such
as Chromium, Firefox, LLVM, and GCC.

The local source trees should live under `sources/` as git submodules when
possible. Some upstreams are mirrors of canonical infrastructure; the notes
identify the reason for each choice.

## Clone Priority

- **P0** - essential for understanding installation and daily Arch operation.
- **P1** - important for a complete desktop/laptop system.
- **P2** - useful for compatibility, gaming, virtualization, and deeper study.
- **Optional** - very large ecosystems; pull only when actively studying them.

## Kernel, Drivers, Firmware

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/kernel-firmware/linux` | `https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git` | Linux kernel: scheduler, memory, filesystems, networking, driver model, AMDGPU, Wi-Fi, ACPI, power management. Clone on a case-sensitive filesystem; normal macOS APFS causes filename collisions. |
| P0 | `sources/kernel-firmware/linux-firmware` | `https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git` | Firmware blobs used by Arch `linux-firmware`; essential for modern AMD GPU, Wi-Fi, Bluetooth, audio DSP. Clone on a case-sensitive filesystem and expect a large download. |
| P1 | `sources/kernel-firmware/amd-ucode` | `https://gitlab.com/kernel-firmware/linux-firmware.git` | AMD microcode is distributed through firmware packages; keep a firmware mirror here for focused inspection. |
| P1 | `sources/kernel-firmware/fwupd` | `https://github.com/fwupd/fwupd.git` | Firmware update daemon used on many laptops. |
| P1 | `sources/kernel-firmware/lvfs-website` | `https://github.com/fwupd/lvfs-website.git` | Useful for understanding LVFS metadata and vendor firmware distribution. |

## Arch Packaging And Base Distribution Tooling

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/arch-packaging/pacman` | `https://gitlab.archlinux.org/pacman/pacman.git` | pacman and libalpm. |
| P0 | `sources/arch-packaging/devtools` | `https://gitlab.archlinux.org/archlinux/devtools.git` | Arch package build tooling. |
| P0 | `sources/arch-packaging/archiso` | `https://gitlab.archlinux.org/archlinux/archiso.git` | Official Arch ISO build system. |
| P0 | `sources/arch-packaging/arch-install-scripts` | `https://gitlab.archlinux.org/archlinux/arch-install-scripts.git` | `pacstrap`, `genfstab`, and install helpers. |
| P0 | `sources/arch-packaging/archinstall` | `https://github.com/archlinux/archinstall.git` | Official guided installer project. |
| P1 | `sources/arch-packaging/mkinitcpio` | `https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio.git` | Arch initramfs generation. |
| P1 | `sources/arch-packaging/mkinitcpio-archiso` | `https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio-archiso.git` | archiso initramfs hooks. |
| P1 | `sources/arch-packaging/aurweb` | `https://gitlab.archlinux.org/archlinux/aurweb.git` | AUR web backend and package metadata model. |

## Base System

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/base-system/systemd` | `https://github.com/systemd/systemd.git` | init, service management, logind, journald, udev. |
| P0 | `sources/base-system/glibc` | `https://sourceware.org/git/glibc.git` | GNU C library; dynamic linker and POSIX runtime. |
| P0 | `sources/base-system/coreutils` | `https://git.savannah.gnu.org/git/coreutils.git` | GNU file/shell utilities. |
| P0 | `sources/base-system/util-linux` | `https://github.com/util-linux/util-linux.git` | mount, fdisk, lsblk, login-related tools, libmount. |
| P0 | `sources/base-system/kmod` | `https://git.kernel.org/pub/scm/utils/kernel/kmod/kmod.git` | Kernel module loading. |
| P0 | `sources/base-system/procps` | `https://gitlab.com/procps-ng/procps.git` | ps/top/free/sysctl tools. |
| P1 | `sources/base-system/dbus` | `https://gitlab.freedesktop.org/dbus/dbus.git` | System and session message bus. |
| P1 | `sources/base-system/polkit` | `https://gitlab.freedesktop.org/polkit/polkit.git` | Desktop authorization framework. |
| P1 | `sources/base-system/sudo` | `https://github.com/sudo-project/sudo.git` | Privilege escalation. |
| P1 | `sources/base-system/bash` | `https://git.savannah.gnu.org/git/bash.git` | Default shell. |
| P1 | `sources/base-system/grub` | `https://git.savannah.gnu.org/git/grub.git` | Bootloader used by many Arch installs. |
| P1 | `sources/base-system/dracut` | `https://github.com/dracutdevs/dracut.git` | Alternative initramfs generator. |
| P1 | `sources/base-system/btrfs-progs` | `https://github.com/kdave/btrfs-progs.git` | Btrfs userspace tools. |
| P1 | `sources/base-system/cryptsetup` | `https://gitlab.com/cryptsetup/cryptsetup.git` | LUKS disk encryption. |
| P1 | `sources/base-system/lvm2` | `https://sourceware.org/git/lvm2.git` | Logical volume management. |

## Graphics Stack

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/graphics/mesa` | `https://gitlab.freedesktop.org/mesa/mesa.git` | OpenGL/Vulkan userspace drivers, RADV, shader compilers. |
| P0 | `sources/graphics/drm` | `https://gitlab.freedesktop.org/mesa/drm.git` | libdrm userspace library. |
| P0 | `sources/graphics/wayland` | `https://gitlab.freedesktop.org/wayland/wayland.git` | Wayland protocol core. |
| P0 | `sources/graphics/wayland-protocols` | `https://gitlab.freedesktop.org/wayland/wayland-protocols.git` | Protocol extensions used by desktops. |
| P0 | `sources/graphics/xserver` | `https://gitlab.freedesktop.org/xorg/xserver.git` | Xorg and Xwayland server. |
| P1 | `sources/graphics/vulkan-loader` | `https://github.com/KhronosGroup/Vulkan-Loader.git` | Vulkan loader. |
| P1 | `sources/graphics/vulkan-tools` | `https://github.com/KhronosGroup/Vulkan-Tools.git` | Vulkan diagnostics and tools. |
| P1 | `sources/graphics/vulkan-validation-layers` | `https://github.com/KhronosGroup/Vulkan-ValidationLayers.git` | Vulkan validation. |
| P1 | `sources/graphics/mesa-demos` | `https://gitlab.freedesktop.org/mesa/demos.git` | OpenGL test utilities. |
| P2 | `sources/graphics/wlroots` | `https://gitlab.freedesktop.org/wlroots/wlroots.git` | wlroots compositor library. |

## Desktop Stack

This section includes both KDE and GNOME families. They are large ecosystems;
for initial study, prioritize compositor/session/settings components before
pulling every application.

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/desktop/qtbase` | `https://code.qt.io/qt/qtbase.git` | Qt base libraries used by KDE. |
| P0 | `sources/desktop/plasma-desktop` | `https://invent.kde.org/plasma/plasma-desktop.git` | KDE Plasma desktop shell integration. |
| P0 | `sources/desktop/kwin` | `https://invent.kde.org/plasma/kwin.git` | KDE Wayland/X11 window manager and compositor. |
| P0 | `sources/desktop/plasma-workspace` | `https://invent.kde.org/plasma/plasma-workspace.git` | Plasma session and workspace. |
| P1 | `sources/desktop/systemsettings` | `https://invent.kde.org/plasma/systemsettings.git` | KDE settings UI. |
| P1 | `sources/desktop/sddm` | `https://github.com/sddm/sddm.git` | Display manager commonly used with KDE. |
| P1 | `sources/desktop/gtk` | `https://gitlab.gnome.org/GNOME/gtk.git` | GTK toolkit. |
| P1 | `sources/desktop/mutter` | `https://gitlab.gnome.org/GNOME/mutter.git` | GNOME compositor/window manager. |
| P1 | `sources/desktop/gnome-shell` | `https://gitlab.gnome.org/GNOME/gnome-shell.git` | GNOME shell. |
| P1 | `sources/desktop/gnome-control-center` | `https://gitlab.gnome.org/GNOME/gnome-control-center.git` | GNOME settings UI. |
| P1 | `sources/desktop/xdg-desktop-portal` | `https://github.com/flatpak/xdg-desktop-portal.git` | Desktop portal interface required by Flatpak and sandboxed apps. |
| P1 | `sources/desktop/xdg-desktop-portal-kde` | `https://invent.kde.org/plasma/xdg-desktop-portal-kde.git` | KDE portal backend. |
| P1 | `sources/desktop/xdg-desktop-portal-gnome` | `https://gitlab.gnome.org/GNOME/xdg-desktop-portal-gnome.git` | GNOME portal backend. |

## Multimedia

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/multimedia/pipewire` | `https://gitlab.freedesktop.org/pipewire/pipewire.git` | Audio/video graph, PulseAudio/JACK replacement. |
| P0 | `sources/multimedia/wireplumber` | `https://gitlab.freedesktop.org/pipewire/wireplumber.git` | PipeWire session manager. |
| P0 | `sources/multimedia/alsa-lib` | `https://github.com/alsa-project/alsa-lib.git` | ALSA userspace library. |
| P0 | `sources/multimedia/alsa-utils` | `https://github.com/alsa-project/alsa-utils.git` | ALSA tools. |
| P0 | `sources/multimedia/sof` | `https://github.com/thesofproject/sof.git` | Sound Open Firmware. |
| P1 | `sources/multimedia/ffmpeg` | `https://git.ffmpeg.org/ffmpeg.git` | Media codecs and tooling. |
| P1 | `sources/multimedia/gstreamer` | `https://gitlab.freedesktop.org/gstreamer/gstreamer.git` | GStreamer multimedia framework. |
| P1 | `sources/multimedia/libcamera` | `https://git.libcamera.org/libcamera/libcamera.git` | Camera stack. |

## Gaming Compatibility

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/gaming/wine` | `https://gitlab.winehq.org/wine/wine.git` | Windows compatibility layer. |
| P0 | `sources/gaming/proton` | `https://github.com/ValveSoftware/Proton.git` | Valve Proton integration. |
| P0 | `sources/gaming/dxvk` | `https://github.com/doitsujin/dxvk.git` | D3D9/10/11 over Vulkan. |
| P0 | `sources/gaming/vkd3d-proton` | `https://github.com/HansKristian-Work/vkd3d-proton.git` | D3D12 over Vulkan for Proton. |
| P1 | `sources/gaming/gamemode` | `https://github.com/FeralInteractive/gamemode.git` | Game performance tuning daemon. |
| P1 | `sources/gaming/mangohud` | `https://github.com/flightlessmango/MangoHud.git` | Vulkan/OpenGL performance overlay. |
| P1 | `sources/gaming/gamescope` | `https://github.com/ValveSoftware/gamescope.git` | SteamOS session compositor. |

## Virtualization And Containers

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/virtualization-containers/qemu` | `https://gitlab.com/qemu-project/qemu.git` | Machine emulator and virtualization. |
| P0 | `sources/virtualization-containers/podman` | `https://github.com/containers/podman.git` | Daemonless container engine. |
| P0 | `sources/virtualization-containers/buildah` | `https://github.com/containers/buildah.git` | OCI image build tool. |
| P0 | `sources/virtualization-containers/skopeo` | `https://github.com/containers/skopeo.git` | Container image transport tool. |
| P1 | `sources/virtualization-containers/moby` | `https://github.com/moby/moby.git` | Docker Engine upstream. |
| P1 | `sources/virtualization-containers/containerd` | `https://github.com/containerd/containerd.git` | Container runtime. |
| P1 | `sources/virtualization-containers/runc` | `https://github.com/opencontainers/runc.git` | OCI runtime. |
| P1 | `sources/virtualization-containers/distrobox` | `https://github.com/89luca89/distrobox.git` | User-friendly distro containers. |
| P2 | `sources/virtualization-containers/libvirt` | `https://gitlab.com/libvirt/libvirt.git` | Virtualization management API. |

## Network And Laptop Support

| Priority | Local path | Upstream | Notes |
|---|---|---|---|
| P0 | `sources/base-system/networkmanager` | `https://gitlab.freedesktop.org/NetworkManager/NetworkManager.git` | Default desktop networking. |
| P0 | `sources/base-system/iwd` | `https://git.kernel.org/pub/scm/network/wireless/iwd.git` | Wi-Fi daemon alternative to wpa_supplicant. |
| P0 | `sources/base-system/bluez` | `https://git.kernel.org/pub/scm/bluetooth/bluez.git` | Bluetooth stack. |
| P1 | `sources/base-system/power-profiles-daemon` | `https://gitlab.freedesktop.org/upower/power-profiles-daemon.git` | Desktop power profile switching. |
| P1 | `sources/base-system/upower` | `https://gitlab.freedesktop.org/upower/upower.git` | Battery/power device service. |

## Notes

- Arch package recipes are not all stored in one monorepo. Package source
  definitions are available through Arch GitLab package repositories and package
  source links. This workspace starts with Arch's central tooling first.
- The Linux kernel checkout was intentionally not kept as a submodule on this
  machine's current macOS volume because a case-insensitive filesystem makes the
  working tree dirty immediately. Use a case-sensitive volume for kernel study.
- NVIDIA's proprietary driver source is not fully open in the same way as the
  Linux/Mesa stack. Study Arch packaging, `nvidia-open`, and DKMS integration
  separately when the target machine GPU is known.
- Full source history for all listed projects is too large for a small local
  disk. Use shallow clones first, then deepen individual repositories when
  doing history-oriented research.
