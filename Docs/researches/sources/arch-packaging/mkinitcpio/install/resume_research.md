# Research: sources/arch-packaging/mkinitcpio/install/resume

- Purpose: Adds support for resuming from hibernation (swsusp) during initramfs stage.
- Important symbols/config: Adds `crypto-lzo` and `crypto-lz4` modules; if `systemctl --version` reports systemd >= 255, includes `/usr/lib/systemd/systemd-hibernate-resume`; installs runscript.
- Dependencies: Kernel crypto compression modules, optional `systemctl` and systemd binary availability.
- Integration role: Hibernate resume hook for non-systemd init flow, with conditional bridge to newer systemd helper.
- Risks: Version parsing assumes expected `systemctl --version` format; missing resume binaries can degrade to no-op resume path.
- Study notes: Demonstrates runtime-version-sensitive packaging logic.
