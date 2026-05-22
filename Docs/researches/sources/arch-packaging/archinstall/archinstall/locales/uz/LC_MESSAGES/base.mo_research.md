# Research: sources/arch-packaging/archinstall/archinstall/locales/uz/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Uzbek (`uz`) translations used by `archinstall` runtime. This is the machine-consumed localization artifact loaded by Python gettext APIs.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/uz/LC_MESSAGES/base.mo`
- Size: `53452` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog entries (from `file`): `534 messages`
- SHA-256: `b60781396adcfcac61d50bc86cd3720280afb6b37af33ea2ea1f40628afb6e3a`
- Neighbor context: generated from sibling source `base.po` in same directory.

## Important Symbols / Config
- Gettext header values embedded in the catalog include:
  - `Project-Id-Version: archinstall`
  - `Language: uz`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Message keys include core installer prompts, partitioning workflows, profile selection, encryption and seat-access options (Sway/Hyprland/labwc/niri).

## Dependencies
- Runtime dependency on Python gettext loading path for locale `uz` and domain `base`.
- Build dependency on gettext tooling (typically `msgfmt`) to compile from `base.po`.
- Functional dependency on exact `msgid` matches in archinstall source code.

## Integration Role
Acts as the production localization bundle consumed during interactive installer execution. Any string lookup for Uzbek resolves here at runtime; if missing or stale, fallback behavior typically returns source `msgid` (English).

## Risks
- Drift risk: if `base.po` is updated without recompiling, runtime translations become stale.
- Placeholder safety: format placeholders (e.g., `{}`, `{max_downloads}`) must stay structurally compatible with code expectations.
- Reviewability: binary format is hard to diff directly; QA should validate against `base.po` and UI rendering.

## Study Notes
- Use `msgunfmt base.mo` for inspectable text-level verification.
- Maintain reproducibility with hash checks and compile pipeline validation after translation edits.
