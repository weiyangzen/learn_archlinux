# Research: sources/arch-packaging/mkinitcpio/install/sd-shutdown

- Purpose: Provides systemd shutdown binary for initramfs reuse at shutdown time.
- Important symbols/config: Adds `/usr/lib/libmount.so`; installs `/usr/lib/systemd/systemd-shutdown` as `/shutdown`; conditionally adds `kexec` binary.
- Dependencies: systemd shutdown binary, libmount, optional kexec tool.
- Integration role: Shutdown-path counterpart in systemd initramfs scenarios, especially when `/run/initramfs` is used.
- Risks: Comment notes temporary dependency handling (`TODO`); missing optional tools may limit reboot/kexec behaviors.
- Study notes: Minimal focused hook with runtime-path remap to `/shutdown`.
