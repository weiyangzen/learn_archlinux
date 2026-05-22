# Research: `sources/arch-packaging/pacman/doc/makepkg-template.1.asciidoc`

## Purpose
Manual for `makepkg-template`, a utility that inlines reusable PKGBUILD template fragments and updates marker-delimited sections.

## Important Symbols / Config
- Marker syntax:
- Start: `# template start; name=...; version=...;`
- End: `# template end;`
- One-shot input marker: `# template input; ...;`
- Template file naming: `$name-$version.template` plus `$name.template` symlink to latest
- Options: `--input`, `--output`, `--newest`, `--template-dir`

## Dependencies
- Domain-coupled to PKGBUILD syntax and `makepkg` workflows.

## Integration Role
Supports maintainers managing multiple similar PKGBUILDs while reducing duplication.

## Risks
- Marker parsing relies on strict comment format.
- Unpinned template version usage can reduce reproducibility of third-party review.

## Study Notes
- Document encourages pinning marker version for trust/review repeatability.
