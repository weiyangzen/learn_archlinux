# Research: sources/arch-packaging/mkinitcpio/install/kms

- Purpose: Adds Kernel Mode Setting graphics modules early to improve display handoff and support privacy screen devices.
- Important symbols/config: Includes AGP/DRM module trees; parses `KERNELVERSION` and conditionally adds modules exposing symbol `drm_privacy_screen_register` for kernel >= 5.17.
- Dependencies: Kernel version format, module symbol database, mkinitcpio `add_checked_modules_from_symbol`.
- Integration role: Graphics initialization enhancement hook, frequently useful for encrypted prompt visibility and smooth boot visuals.
- Risks: Larger module set on generic images; symbol-based lookup may fail if kernel packaging diverges.
- Study notes: Shows version-gated behavior inside a tiny hook.
