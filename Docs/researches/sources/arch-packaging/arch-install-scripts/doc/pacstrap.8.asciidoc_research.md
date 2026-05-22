# Research: `pacstrap.8.asciidoc`

## Source Metadata
- Path: `sources/arch-packaging/arch-install-scripts/doc/pacstrap.8.asciidoc`
- Size: 1423 bytes
- Type: text (Asciidoc man page source)

## Purpose
Documents `pacstrap(8)`, the installer helper used to install package sets into a new root directory and bootstrap a fresh Arch system environment.

## Important Symbols / Config
- Command contract: `pacstrap [options] root [packages...]`
- Default package behavior: installs `base` metapackage when no package list is provided.
- Key options:
  - `-C <config>`: alternate `pacman` config.
  - `-c`: use host cache instead of target cache.
  - `-D`: skip dependency checks.
  - `-G`: do not copy host keyring.
  - `-i`: interactive confirmations.
  - `-K`: initialize empty target keyring (implies `-G`).
  - `-M`: do not copy host mirrorlist.
  - `-N`: unshare mode via user/mount namespaces.
  - `-P`: copy host pacman config.
  - `-U`: use `pacman -U` install mode.
  - `-h`: help output.

## Dependencies
- Runtime dependency on `pacman` and related keyring/mirrorlist infrastructure.
- Namespace mode depends on `unshare`.
- Doc cross-references rely on `linkman:` macro configuration.

## Integration Role
- Primary package bootstrap step in Arch installation sequence; typically follows disk/mount prep and precedes `arch-chroot` configuration work.
- Encapsulates trust/bootstrap decisions (keyring, mirrorlist, config inheritance) that shape target system behavior.

## Risks / Caveats
- `-D` can create inconsistent installs by bypassing dependency validation.
- Keyring/mirrorlist flags (`-G`, `-K`, `-M`) can break package verification or repository access if not handled deliberately.
- Host-copy options (`-P`, default keyring/mirrorlist seeding) may leak host-specific assumptions into target systems.

## Study Notes
- Option surface is security- and reproducibility-sensitive; automation should pin a consistent flag policy.
- `-U` mode can be useful for controlled local package sets but changes normal repository resolution behavior.
