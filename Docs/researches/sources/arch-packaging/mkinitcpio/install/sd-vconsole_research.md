# Research: sources/arch-packaging/mkinitcpio/install/sd-vconsole

- Purpose: Systemd-mode virtual console setup hook that bundles keymaps/fonts/unimaps and loads them early.
- Important symbols/config: Adds `systemd-vconsole-setup.service` + binary, `loadkeys`, `setfont`, `90-vconsole.rules`, optional `/etc/vconsole.conf`; recursive `add_keymap_file()` resolves `include` directives and decompresses `.gz/.bz2/.zst`; `add_font_file()` handles partial-font composition; validates `FONT_MAP` and `FONT_UNIMAP` file presence.
- Dependencies: systemd vconsole stack, kbd data under `/usr/share/kbd`, decompressors (`zcat`, `bzcat`, `zstdcat`), vconsole config.
- Integration role: Systemd replacement/expansion of classic `keymap` + `consolefont` behavior.
- Risks: Config typos cause build-time errors; recursive include parsing can pull many assets and increase image size.
- Study notes: Most feature-rich locale/display hook in this directory.
