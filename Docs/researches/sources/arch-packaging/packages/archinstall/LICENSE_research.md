# Research: sources/arch-packaging/packages/archinstall/LICENSE

## Purpose
Repository/package-level license text for this packaging directory.

## Important symbols/config
- Copyright: `Arch Linux Contributors`
- License grant and disclaimer text matches `0BSD` style wording (permission without conditions + full warranty disclaimer).

## Dependencies
Referenced by compliance tooling and should align with `REUSE.toml` annotations.

## Integration role
Provides authoritative legal text for files marked under the packaging repo licensing model.

## Risks
- Potential confusion with `PKGBUILD` package field (`GPL-3.0-only`) if readers mix packaging-script license with upstream software license.
- Compliance ambiguity if file-level annotations diverge from this canonical text.

## Study notes
This LICENSE applies to packaging repository content; packaged upstream software can legitimately carry different licensing.
