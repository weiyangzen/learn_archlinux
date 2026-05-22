# Research: sources/arch-packaging/mkinitcpio/man/lsinitcpio.1.adoc

## Purpose
Defines the `lsinitcpio(1)` man page in AsciiDoc. It documents how to inspect mkinitcpio-generated initramfs images, including listing, extracting, and split-viewing early/main CPIO sections.

## Important symbols/config
- Manpage metadata attributes: `:manmanual:`, `:mansource:`, `:manversion:` with `@VERSION@` substitution.
- Core actions:
- `-a`/`--analyze`: human-readable size/content analysis.
- `-c`/`--config`: print embedded build config.
- `-l`/`--list`: list archive contents (default action).
- `-x`/`--extract`: extract into current directory.
- Core options: `-v`, `--cpio`, `--early`, `-n`, `-V`, `-h`.
- Cross-reference to `mkinitcpio(8)` for early CPIO semantics.

## Dependencies
- Build-time rendering via doc toolchain (`asciidoctor` or `a2x`, configured in `man/meson.build`).
- Runtime dependency in docs: assumes images follow mkinitcpio layout with optional early CPIO.

## Integration role
- Installed as one of mkinitcpio’s shipped man pages.
- Serves operational debugging/inspection workflows for generated initramfs artifacts.
- Complements `mkinitcpio(8)` and `mkinitcpio.conf(5)` by documenting post-build introspection.

## Risks
- Bug section includes a hardcoded issue tracker URL; if project hosting changes, doc stales.
- If CLI behavior changes without doc update (especially `--cpio`/`--early` split behavior), operators may mis-inspect images.
- Extraction to current directory can be unsafe if user expects sandboxing; page does not stress that strongly.

## Study notes
- This page is concise and action-focused; no internal implementation details are exposed.
- Metadata placeholders (`@VERSION@`) indicate this file must pass through Meson substitution.
- Useful pairing sequence for users: `mkinitcpio -g/-U` then `lsinitcpio -l/-a` for verification.
