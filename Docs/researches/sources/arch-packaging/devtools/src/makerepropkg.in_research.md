# Research: sources/arch-packaging/devtools/src/makerepropkg.in

## Purpose
Reproducibility validator: rebuilds package(s) in a clean environment reconstructed from reference package `.BUILDINFO`, then compares byte-level artifacts.

## Important Symbols / Config
- `parse_buildinfo()`: captures scalar metadata plus arrays (`buildenv`, `options`, `installed`).
- `get_pkgfile()`: resolves package and signature from cache or archive (`archive.archlinux.org`).
- `get_makepkg_conf()`: extracts historical `makepkg` config from matching `devtools` package when needed.
- Rebuild namespace: `/var/lib/archbuild/reproducible/<chroot>`.
- Environment pinning: exports `SOURCE_DATE_EPOCH`, `PACKAGER`, `BUILDDIR`, `BUILDTOOL`, `BUILDTOOLVER`, `PKGEXT`; appends options/buildenv into chroot `makepkg.conf`.
- Build execution via `makechrootpkg` prep + `arch-nspawn /chrootbuild`.
- Result check: `cmp` and optional `diffoscope` for mismatches.

## Dependencies
`lib/common.sh`, `lib/archroot.sh`, makepkg config/message libs, `pacman`, `curl`, `bsdtar`, `mkarchroot`, `makechrootpkg`, `arch-nspawn`, `diffoscope` (optional).

## Integration Role
Specialized QA path for reproducible-build verification and root-cause analysis of non-determinism.

## Risks
- Large dependency closure download/restore can be slow and brittle.
- Unknown/unsupported historical build tool metadata falls back to current config, reducing fidelity.
- Uses `sudo pacman -Swdd` during package acquisition path.

## Study Notes
Its main strength is metadata-driven environment recreation from `.BUILDINFO`, not just rebuilding with current host tooling.
