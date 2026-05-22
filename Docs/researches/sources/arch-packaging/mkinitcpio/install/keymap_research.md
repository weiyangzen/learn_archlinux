# Research: sources/arch-packaging/mkinitcpio/install/keymap

- Purpose: Compiles and embeds console keymap binary for non-systemd early userspace.
- Important symbols/config: Sources templated `@VCONSOLE_CONF@` and `/etc/locale.conf`; derives UTF-8 mode from `LOCALE`; emits marker `/keymap.utf8`; runs `loadkeys -b` to generate `/keymap.bin`; skips when `KEYMAP=@kernel`; adds runscript only on success.
- Dependencies: `loadkeys`, vconsole/locale configuration files.
- Integration role: Localization/input correctness hook, typically paired with `keyboard` and `encrypt`.
- Risks: Bad keymap name causes build-time failure of subshell path and drops runtime script; locale parsing assumptions are simple pattern-based.
- Study notes: Uses LANG save/restore to avoid locale side effects during build.
