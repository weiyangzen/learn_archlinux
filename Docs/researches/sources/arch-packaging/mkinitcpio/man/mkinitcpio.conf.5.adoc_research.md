# Research: sources/arch-packaging/mkinitcpio/man/mkinitcpio.conf.5.adoc

## Purpose
Defines the `mkinitcpio.conf(5)` configuration reference, documenting image-content and compression-related variables consumed by `mkinitcpio`.

## Important symbols/config
- Config path model:
- Main file: `@SYSCONFDIR@/mkinitcpio.conf`.
- Drop-ins: `@SYSCONFDIR@/mkinitcpio.conf.d/*.conf` with higher precedence.
- Core arrays:
- `MODULES`: extra modules to include and load.
- `FILES`: arbitrary files copied into initramfs.
- `BINARIES`: binaries + dependent shared libs.
- `HOOKS`: ordered build/boot hook list.
- Compression controls:
- `COMPRESSION`: compressor program (or `cat` for uncompressed).
- `COMPRESSION_OPTIONS`: extra compressor arguments (explicitly warned as dangerous).
- `MODULES_DECOMPRESS`: whether modules/firmware stay compressed vs uncompressed placement strategy.

## Dependencies
- Consumed directly by `mkinitcpio(8)` execution flow.
- Effective values depend on kernel support for chosen compression format.
- Drop-in behavior depends on filesystem content and parser loading order.

## Integration role
- Main operator-facing configuration contract for default initramfs composition.
- Feeds hook pipeline and image assembly decisions before any preset-specific CLI overrides.
- Works with `mkinitcpio` presets and command-line options as layered configuration.

## Risks
- Misordered or incorrect `HOOKS` can make systems unbootable.
- `COMPRESSION`/`COMPRESSION_OPTIONS` may generate syntactically valid but unusable images.
- Drop-in precedence can hide effective config source and complicate troubleshooting.
- Enabling `MODULES_DECOMPRESS` trades boot-time RAM for potential size gains; easy to mis-tune.

## Study notes
- The page emphasizes that successful build output is not proof of boot correctness.
- Treat drop-ins as override layers; audit merged effective config, not just the main file.
- Best read together with `mkinitcpio(8)` for option-level override interactions.
