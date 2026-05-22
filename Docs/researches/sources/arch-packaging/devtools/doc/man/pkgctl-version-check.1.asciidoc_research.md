# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-version-check.1.asciidoc`

## Purpose
- Compares the versions of packages in the local packaging repository against their latest upstream versions.

## Important Symbols/Config
- Command identity: `pkgctl-version-check - Compares local package versions against upstream`
- Invocation pattern: `pkgctl version check [OPTIONS] [PKGBASE...]`
- Key flags/subcommands: `-h, --help`, `-v, --verbose`, `--json`, `-F, --format* 'FORMAT'`

## Dependencies
- Related tools/manpages: `nvchecker(1)`, `pkgctl-version(1)`, `pkgctl-version-check(1)`
- See-also links: `pkgctl-version(1)`, `nvchecker(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Configuration section is normative for setup; treat missing config files as first troubleshooting checkpoint.
- Exit-code contract is documented; automation should branch on non-zero semantic codes, not only generic failure.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-version-check.1.asciidoc` | size `1672` bytes | type `text/asciidoc`.
