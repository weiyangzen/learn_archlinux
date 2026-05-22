# Research: sources/arch-packaging/mkinitcpio/install/consolefont

- Purpose: Embeds configured console font and applies it in early userspace.
- Important symbols/config: Sources templated `@VCONSOLE_CONF@`; reads `FONT`; supports `.gz`/`.zst` font files and normal files; normalizes output to `/consolefont.<ext>`; only adds runscript on successful font resolution.
- Dependencies: `setfont`, `gzip`, `zstd`, font files under `/usr/share/kbd/consolefonts`.
- Integration role: UX/locale hook for readable early console before root handoff.
- Risks: Missing font yields warning/error and skips runtime script; decompressor availability affects compressed font support.
- Study notes: Uses subshell to avoid leaking config vars into surrounding hook environment.
