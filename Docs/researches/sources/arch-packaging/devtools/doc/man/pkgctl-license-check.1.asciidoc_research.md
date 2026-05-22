# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-license-check.1.asciidoc`

## Purpose
- Checks package licensing compliance using REUSE and also verifies whether a LICENSE file with the expected Arch Linux-specific 0BSD license text exists.

## Important Symbols/Config
- Command identity: `pkgctl-license-check - Checks package licensing compliance using REUSE`
- Invocation pattern: `pkgctl license check [OPTIONS] [PKGBASE...]`
- Key flags/subcommands: `-h, --help`

## Dependencies
- Related tools/manpages: `PKGBUILD(5)`, `pkgctl-license(1)`, `pkgctl-license-check(1)`, `reuse(1)`
- See-also links: `pkgctl-license(1)`, `reuse(1)`, `PKGBUILD(5)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Configuration section is normative for setup; treat missing config files as first troubleshooting checkpoint.
- Exit-code contract is documented; automation should branch on non-zero semantic codes, not only generic failure.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-license-check.1.asciidoc` | size `1004` bytes | type `text/asciidoc`.
