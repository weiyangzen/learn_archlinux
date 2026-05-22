# Research: sources/arch-packaging/packages/gnupg/0016-gpg-Reintroduce-openpgp-as-distinct-from-rfc4880.patch

## Purpose
Separate `--openpgp` compliance mode from `--rfc4880`, introducing distinct modern OpenPGP vs legacy RFC4880 behavior labels/state.

## Important Symbols/Config
- Adds enum `CO_OPENPGP` in `common/compliance.h` and associated caches/string mappings.
- `g10/options.h` introduces `OPENPGP` macro.
- `g10/gpg.c` defines dedicated `oOpenPGP` setup path.
- `g10/misc.c` updates compliance-failure wording for clearer mode names.
- Docs rewrite clarifies `--openpgp` vs `--rfc4880` semantics.

## Dependencies
- Compliance parser/status codepaths and all mode-conditioned macros.

## Integration Role
Enables policy matrix where modern OpenPGP defaults differ from strict RFC4880 compatibility.

## Risks
- Adds another compliance state; incomplete condition updates elsewhere could cause inconsistent behavior.

## Study Notes
- Foundation for later default-mode change and LibrePGP gating patches.
