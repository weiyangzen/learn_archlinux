# Source Gap Backlog

Generated: 2026-05-22

Scope: Arch/Linux operating-system study, excluding browsers and compiler
toolchains. This backlog tracks source repositories not yet cloned locally, plus
binary/proprietary areas that should be documented but not vendored.

## Case-Sensitive External Clone Queue

These should be cloned outside the current case-insensitive macOS volume:

| Component | URL | Reason |
|---|---|---|
| Linux kernel | `https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git` | Case-sensitive path collisions on normal macOS APFS |
| iptables | `https://git.netfilter.org/iptables` | Case-sensitive path collisions on normal macOS APFS |
| upower | `https://gitlab.freedesktop.org/upower/upower.git` | Case-sensitive path collisions on normal macOS APFS |

Use `scripts/clone-case-sensitive-sources.sh`.

## Binary/Blob Integration Queue

Document these as integration and provenance, not source coverage:

- `linux-firmware` payload tree and Arch split firmware packages.
- `amd-ucode`, `intel-ucode`.
- NVIDIA proprietary userspace stack: `nvidia-utils`, `lib32-nvidia-utils`,
  `opencl-nvidia`, CUDA/profiling binaries.
- Broadcom STA packages: `broadcom-wl`, `broadcom-wl-dkms`.
- Steam client and commercial game launchers.
- LVFS/vendor firmware capsules.
- Proprietary desktop app packages commonly repacked in Arch/AUR.

## Arch Packaging And Release Tooling

| Component | URL |
|---|---|
| dbscripts | `https://gitlab.archlinux.org/archlinux/dbscripts.git` |
| namcap | source lookup needed |
| archlinux-keyring | `https://gitlab.archlinux.org/archlinux/archlinux-keyring.git` |
| pacman-contrib | `https://gitlab.archlinux.org/pacman/pacman-contrib.git` |
| arch-audit | `https://gitlab.archlinux.org/archlinux/arch-audit.git` |
| archweb | `https://gitlab.archlinux.org/archlinux/archweb.git` |
| pkgstats | `https://gitlab.archlinux.org/archlinux/pkgstats.git` |
| rebuilderd | `https://github.com/kpcyrd/rebuilderd.git` |
| packaging state | `https://gitlab.archlinux.org/archlinux/packaging/state.git` |
| reproducible package tooling | source lookup needed |

## Boot, Firmware Update, Secure Boot

| Component | URL |
|---|---|
| fwupd | `https://github.com/fwupd/fwupd.git` |
| fwupd-efi | `https://github.com/fwupd/fwupd-efi.git` |
| lvfs-website | `https://github.com/fwupd/lvfs-website.git` |
| grub | `https://git.savannah.gnu.org/git/grub.git` |
| dracut | `https://github.com/dracutdevs/dracut.git` |
| booster | `https://github.com/anatol/booster.git` |
| sbctl | `https://github.com/Foxboron/sbctl.git` |
| sbsigntools | `https://git.kernel.org/pub/scm/linux/kernel/git/jejb/sbsigntools.git` |
| mokutil | `https://github.com/lcp/mokutil.git` |

## Base Userland And Packaging Support

| Component | URL |
|---|---|
| xz | `https://git.tukaani.org/xz.git` |
| bzip2 | `https://sourceware.org/git/bzip2.git` |
| less | `https://github.com/gwsw/less.git` |
| which | `https://git.savannah.gnu.org/git/which.git` |
| nano | `https://git.savannah.gnu.org/git/nano.git` |
| inetutils | `https://git.savannah.gnu.org/git/inetutils.git` |
| gettext | `https://git.savannah.gnu.org/git/gettext.git` |
| psmisc | `https://gitlab.com/psmisc/psmisc.git` |
| man-db | `https://git.savannah.nongnu.org/git/man-db.git` |
| man-pages | `https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git` |
| tz | `https://github.com/eggert/tz.git` |
| fakeroot | `https://salsa.debian.org/clint/fakeroot.git` |
| debugedit | `https://sourceware.org/git/debugedit.git` |
| patch | `https://git.savannah.gnu.org/git/patch.git` |
| pkgconf | `https://github.com/pkgconf/pkgconf.git` |

## Identity, Trust, Security

| Component | URL |
|---|---|
| gpgme | `https://dev.gnupg.org/source/gpgme.git` |
| libgpg-error | `https://dev.gnupg.org/source/libgpg-error.git` |
| libgcrypt | `https://dev.gnupg.org/source/libgcrypt.git` |
| nettle | `https://git.lysator.liu.se/nettle/nettle.git` |
| p11-kit | `https://github.com/p11-glue/p11-kit.git` |
| libcap-ng | `https://github.com/stevegrubb/libcap-ng.git` |
| audit-userspace | `https://github.com/linux-audit/audit-userspace.git` |
| apparmor | `https://gitlab.com/apparmor/apparmor.git` |

## Storage And Filesystems

| Component | URL |
|---|---|
| ntfs-3g | `https://github.com/tuxera/ntfs-3g.git` |
| xfsprogs | `https://git.kernel.org/pub/scm/fs/xfs/xfsprogs-dev.git` |
| f2fs-tools | `https://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git` |
| mdadm | `https://git.kernel.org/pub/scm/utils/mdadm/mdadm.git` |
| parted | `https://git.savannah.gnu.org/git/parted.git` |
| gptfdisk | `https://git.code.sf.net/p/gptfdisk/code` |
| mtools | `https://git.savannah.gnu.org/git/mtools.git` |
| smartmontools | `https://github.com/smartmontools/smartmontools.git` |
| hdparm | `https://git.kernel.org/pub/scm/utils/hdparm/hdparm.git` |
| nvme-cli | `https://github.com/linux-nvme/nvme-cli.git` |
| udisks | `https://github.com/storaged-project/udisks.git` |
| libblockdev | `https://github.com/storaged-project/libblockdev.git` |

## Network And Firewall

| Component | URL |
|---|---|
| iputils | `https://github.com/iputils/iputils.git` |
| dhcpcd | `https://github.com/NetworkConfiguration/dhcpcd.git` |
| wpa_supplicant | `https://w1.fi/hostap.git` |
| libnftnl | `https://git.netfilter.org/libnftnl` |
| conntrack-tools | `https://git.netfilter.org/conntrack-tools` |
| firewalld | `https://github.com/firewalld/firewalld.git` |
| openvpn | `https://github.com/OpenVPN/openvpn.git` |
| wireguard-tools | `https://git.zx2c4.com/wireguard-tools` |
| dnsmasq | `https://thekelleys.org.uk/git/dnsmasq.git` |
| netctl | `https://gitlab.archlinux.org/archlinux/netctl.git` |
| ModemManager | `https://gitlab.freedesktop.org/mobile-broadband/ModemManager.git` |
| libmbim | `https://gitlab.freedesktop.org/mobile-broadband/libmbim.git` |
| libqmi | `https://gitlab.freedesktop.org/mobile-broadband/libqmi.git` |
| mobile-broadband-provider-info | `https://gitlab.gnome.org/GNOME/mobile-broadband-provider-info.git` |
| wireless-regdb | `https://git.kernel.org/pub/scm/linux/kernel/git/wens/wireless-regdb.git` |
| avahi | `https://github.com/avahi/avahi.git` |

## Graphics, Media Acceleration, Display

| Component | URL |
|---|---|
| libdisplay-info | `https://gitlab.freedesktop.org/emersion/libdisplay-info.git` |
| libliftoff | `https://gitlab.freedesktop.org/emersion/libliftoff.git` |
| libei | `https://gitlab.freedesktop.org/libinput/libei.git` |
| pixman | `https://gitlab.freedesktop.org/pixman/pixman.git` |
| cairo | `https://gitlab.freedesktop.org/cairo/cairo.git` |
| libepoxy | `https://github.com/anholt/libepoxy.git` |
| virglrenderer | `https://gitlab.freedesktop.org/virgl/virglrenderer.git` |
| libglvnd | `https://gitlab.freedesktop.org/glvnd/libglvnd.git` |
| libva | `https://github.com/intel/libva.git` |
| libva-utils | `https://github.com/intel/libva-utils.git` |
| intel-media-driver | `https://github.com/intel/media-driver.git` |
| libvdpau | `https://gitlab.freedesktop.org/vdpau/libvdpau.git` |
| vdpauinfo | `https://gitlab.freedesktop.org/vdpau/vdpauinfo.git` |
| oneVPL | `https://github.com/oneapi-src/oneVPL.git` |

## Desktop, Input, Fonts

| Component | URL |
|---|---|
| qtdeclarative | `https://code.qt.io/qt/qtdeclarative.git` |
| qtwayland | `https://code.qt.io/qt/qtwayland.git` |
| qtsvg | `https://code.qt.io/qt/qtsvg.git` |
| qttools | `https://code.qt.io/qt/qttools.git` |
| qtmultimedia | `https://code.qt.io/qt/qtmultimedia.git` |
| extra-cmake-modules | `https://invent.kde.org/frameworks/extra-cmake-modules.git` |
| kconfig | `https://invent.kde.org/frameworks/kconfig.git` |
| kcoreaddons | `https://invent.kde.org/frameworks/kcoreaddons.git` |
| ki18n | `https://invent.kde.org/frameworks/ki18n.git` |
| kio | `https://invent.kde.org/frameworks/kio.git` |
| kservice | `https://invent.kde.org/frameworks/kservice.git` |
| kwindowsystem | `https://invent.kde.org/frameworks/kwindowsystem.git` |
| kglobalaccel | `https://invent.kde.org/frameworks/kglobalaccel.git` |
| solid | `https://invent.kde.org/frameworks/solid.git` |
| networkmanager-qt | `https://invent.kde.org/frameworks/networkmanager-qt.git` |
| bluez-qt | `https://invent.kde.org/frameworks/bluez-qt.git` |
| plasma-nm | `https://invent.kde.org/plasma/plasma-nm.git` |
| bluedevil | `https://invent.kde.org/plasma/bluedevil.git` |
| kpipewire | `https://invent.kde.org/plasma/kpipewire.git` |
| dolphin | `https://invent.kde.org/system/dolphin.git` |
| konsole | `https://invent.kde.org/utilities/konsole.git` |
| gobject-introspection | `https://gitlab.gnome.org/GNOME/gobject-introspection.git` |
| pango | `https://gitlab.gnome.org/GNOME/pango.git` |
| harfbuzz | `https://github.com/harfbuzz/harfbuzz.git` |
| fontconfig | `https://gitlab.freedesktop.org/fontconfig/fontconfig.git` |
| freetype | `https://gitlab.freedesktop.org/freetype/freetype.git` |
| gdk-pixbuf | `https://gitlab.gnome.org/GNOME/gdk-pixbuf.git` |
| librsvg | `https://gitlab.gnome.org/GNOME/librsvg.git` |
| libadwaita | `https://gitlab.gnome.org/GNOME/libadwaita.git` |
| gsettings-desktop-schemas | `https://gitlab.gnome.org/GNOME/gsettings-desktop-schemas.git` |
| gnome-session | `https://gitlab.gnome.org/GNOME/gnome-session.git` |
| gdm | `https://gitlab.gnome.org/GNOME/gdm.git` |
| gnome-settings-daemon | `https://gitlab.gnome.org/GNOME/gnome-settings-daemon.git` |
| gvfs | `https://gitlab.gnome.org/GNOME/gvfs.git` |
| nautilus | `https://gitlab.gnome.org/GNOME/nautilus.git` |
| gnome-keyring | `https://gitlab.gnome.org/GNOME/gnome-keyring.git` |
| libsecret | `https://gitlab.gnome.org/GNOME/libsecret.git` |
| dconf | `https://gitlab.gnome.org/GNOME/dconf.git` |
| fcitx5-qt | `https://github.com/fcitx/fcitx5-qt.git` |
| fcitx5-gtk | `https://github.com/fcitx/fcitx5-gtk.git` |
| fcitx5-chinese-addons | `https://github.com/fcitx/fcitx5-chinese-addons.git` |
| fcitx5-rime | `https://github.com/fcitx/fcitx5-rime.git` |
| ibus | `https://github.com/ibus/ibus.git` |
| ibus-libpinyin | `https://github.com/libpinyin/ibus-libpinyin.git` |
| libpinyin | `https://github.com/libpinyin/libpinyin.git` |
| noto-cjk | `https://github.com/notofonts/noto-cjk.git` |
| liberation-fonts | `https://github.com/liberationfonts/liberation-fonts.git` |

## Printing, Scanning, Laptop Devices

| Component | URL |
|---|---|
| cups | `https://github.com/OpenPrinting/cups.git` |
| cups-filters | `https://github.com/OpenPrinting/cups-filters.git` |
| libcupsfilters | `https://github.com/OpenPrinting/libcupsfilters.git` |
| pappl | `https://github.com/michaelrsweet/pappl.git` |
| system-config-printer | `https://github.com/OpenPrinting/system-config-printer.git` |
| sane-backends | `https://gitlab.com/sane-project/backends.git` |
| simple-scan | `https://gitlab.gnome.org/GNOME/simple-scan.git` |
| switcheroo-control | `https://gitlab.freedesktop.org/hadess/switcheroo-control.git` |
| rtkit | `https://github.com/heftig/rtkit.git` |
| thermald | `https://github.com/intel/thermal_daemon.git` |
| TLP | `https://github.com/linrunner/TLP.git` |
| bolt | `https://gitlab.freedesktop.org/bolt/bolt.git` |
| fprintd | `https://gitlab.freedesktop.org/libfprint/fprintd.git` |
| libfprint | `https://gitlab.freedesktop.org/libfprint/libfprint.git` |
| iio-sensor-proxy | `https://gitlab.freedesktop.org/hadess/iio-sensor-proxy.git` |
| brightnessctl | `https://github.com/Hummer12007/brightnessctl.git` |
| acpid | `https://git.code.sf.net/p/acpid2/code` |

## Virtualization, Containers, Gaming Adjuncts

| Component | URL |
|---|---|
| virt-manager | `https://github.com/virt-manager/virt-manager.git` |
| virt-viewer | `https://gitlab.com/virt-viewer/virt-viewer.git` |
| spice | `https://gitlab.freedesktop.org/spice/spice.git` |
| spice-gtk | `https://gitlab.freedesktop.org/spice/spice-gtk.git` |
| usbredir | `https://gitlab.freedesktop.org/spice/usbredir.git` |
| edk2 | `https://github.com/tianocore/edk2.git` |
| seabios | `https://gitlab.com/qemu-project/seabios.git` |
| swtpm | `https://github.com/stefanberger/swtpm.git` |
| cni | `https://github.com/containernetworking/cni.git` |
| cni-plugins | `https://github.com/containernetworking/plugins.git` |
| netavark | `https://github.com/containers/netavark.git` |
| aardvark-dns | `https://github.com/containers/aardvark-dns.git` |
| containers/storage | `https://github.com/containers/storage.git` |
| containers/image | `https://github.com/containers/image.git` |
| composefs | `https://github.com/containers/composefs.git` |
| umu-launcher | `https://github.com/Open-Wine-Components/umu-launcher.git` |
| umu-protonfixes | `https://github.com/Open-Wine-Components/umu-protonfixes.git` |
| protontricks | `https://github.com/Matoking/protontricks.git` |
| winetricks | `https://github.com/Winetricks/winetricks.git` |
| lutris | `https://github.com/lutris/lutris.git` |
| Bottles | `https://github.com/bottlesdevs/Bottles.git` |
| OpenXR-SDK | `https://github.com/KhronosGroup/OpenXR-SDK.git` |
| Monado | `https://gitlab.freedesktop.org/monado/monado.git` |
| libstrangle | `https://gitlab.com/torkel104/libstrangle.git` |
