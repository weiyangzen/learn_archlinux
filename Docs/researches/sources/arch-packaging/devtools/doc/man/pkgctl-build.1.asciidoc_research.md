# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-build.1.asciidoc`

## Purpose
- Build packages in clean chroot environment, offering various options and functionalities to customize the package building process.

## Important Symbols/Config
- Command identity: `pkgctl-build - Build packages inside a clean chroot`
- Invocation pattern: `pkgctl build [OPTIONS] [PATH...]`
- Key flags/subcommands: `--arch* 'ARCH'`, `--repo* 'REPO'`, `-s, --staging`, `-t, --testing`, `-o, --offload`, `--offload-host* 'HOST'`, `-c, --clean`, `--inspect* 'WHEN'` ...
- Hardcoded/mentioned paths: `/var/lib/archbuild/`
- Environment/config symbols: `PATH`

## Dependencies
- Related tools/manpages: `pkgctl-build(1)`, `pkgctl-db-update(1)`, `pkgctl-release(1)`
- See-also links: `pkgctl-release(1)`, `pkgctl-db-update(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Force-mode options can overwrite or bypass safeguards if used casually.
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-build.1.asciidoc` | size `3272` bytes | type `text/asciidoc`.
