# Research: sources/arch-packaging/mkinitcpio/install/keyboard

- Purpose: Ensures kernel input modules required for keyboard availability in early userspace are present.
- Important symbols/config: Adds USB host controller matches, mandatory `usbhid`, and checked modules under HID/input serio/keyboard paths.
- Dependencies: Kernel HID/input module tree and mkinitcpio module helpers.
- Integration role: Critical companion for `encrypt`/`fsck` when passphrase or interactive shell input is required.
- Risks: Runtime detection may still miss edge hardware if module matching is incomplete; can pull non-keyboard input modules as side effect.
- Study notes: Lightweight but high practical importance for interactive early-boot flows.
