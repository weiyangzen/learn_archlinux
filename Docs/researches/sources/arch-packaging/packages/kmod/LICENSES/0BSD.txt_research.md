# Research: sources/arch-packaging/packages/kmod/LICENSES/0BSD.txt

## Purpose
Provides the local text for the `0BSD` license used by the Arch Linux `kmod` packaging subtree. It exists to satisfy license disclosure and machine-readable compliance workflows.

## Important Symbols / Config
- License header: `Copyright Arch Linux Contributors`.
- Grant clause: permission to use/copy/modify/distribute for any purpose, with or without fee.
- Warranty/liability disclaimer: software is provided "AS IS" with broad exclusion of warranties and damages.
- File-system detail: `sources/arch-packaging/packages/kmod/LICENSES/0BSD.txt` is a symlink to `../LICENSE`, so the canonical license text is shared.

## Dependencies
- Compliance mapping in `sources/arch-packaging/packages/kmod/REUSE.toml` references `SPDX-License-Identifier = "0BSD"`.
- Packaging metadata and downstream tooling depend on this text being present and aligned with SPDX expectations.

## Integration Role
- Acts as the license payload for the `kmod` package source tree.
- Supports REUSE/SPDX-oriented scanners and repository policy checks by giving a stable, discoverable license artifact under `LICENSES/`.

## Risks
- Symlink sensitivity: tools that do not follow symlinks may miss the effective content.
- Drift risk: if `REUSE.toml` SPDX tags or packaging declarations change without updating license assets, compliance checks may fail.
- Typography compatibility: this text uses curly quotes around “AS IS”; extremely strict ASCII-only parsers could mis-handle encoding if not UTF-8 aware.

## Study Notes
- Size observed: 646 bytes.
- File type observed: UTF-8 Unicode text.
- Content corresponds to the common Zero-Clause BSD-style grant/disclaimer form used in Arch packaging metadata.
