# Research: sources/arch-packaging/archinstall/archinstall/locales/ta/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Tamil (`ta`) UI/runtime strings used by `archinstall`.

## File metadata and provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ta/LC_MESSAGES/base.mo`
- Size: `76381` bytes
- Type: `GNU message catalog (little endian), revision 0.0, 391 messages`
- Hash (sha256): `d627815a2db8af555f1f0cfe7522f97f9d47850cfda919d20969a3fd141e8930`
- Binary status: not directly human-readable; validated via `msgunfmt` decode.

## Important symbols/config
- Catalog language inferred from header decode: `Language: ta`.
- Encoded gettext key/value map for installer prompts, warnings, disk/network/profile/setup flow labels.
- Message count aligns with runtime compiled set: `390 translated messages` (from `msgunfmt | msgfmt --statistics`).

## Dependencies
- Produced from corresponding PO source (`base.po`) via gettext toolchain (`msgfmt`).
- Loaded by Python gettext/i18n logic in `archinstall` locale discovery (`locales/ta/LC_MESSAGES/base.mo` naming convention).

## Integration role
- Runtime localization artifact consumed during installation UI rendering.
- Acts as deployable translation payload; avoids parsing `.po` at runtime and improves lookup speed.

## Risks
- Binary drift risk: if `.po` changes without recompiling `.mo`, user-visible Tamil strings become stale.
- Binary-only reviewability: correctness cannot be audited line-by-line without decode tools.
- Partial localization coverage in source (`base.po` has fuzzy/untranslated entries) propagates to mixed-language UI behavior.

## Study notes
- Decoding confirms installer-domain strings include newer features (HSM, U2F, Wi-Fi flow, removable bootloader location) are present in the compiled catalog.
- For maintenance, treat `.po` as canonical review target and regenerate `.mo` during release packaging/CI.
