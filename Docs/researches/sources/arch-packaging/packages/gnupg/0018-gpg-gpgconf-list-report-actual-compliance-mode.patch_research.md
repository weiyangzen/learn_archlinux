# Research: sources/arch-packaging/packages/gnupg/0018-gpg-gpgconf-list-report-actual-compliance-mode.patch

## Purpose
Make `--gpgconf-list` report real active compliance mode instead of hardcoded `gnupg`.

## Important Symbols/Config
- `g10/gpg.c:gpgconf_list` now prints `gnupg_compliance_label(opt.compliance)`.

## Dependencies
- Helper introduced in patch `0015` (`gnupg_compliance_label`).

## Integration Role
Improves observability for tooling and users debugging compliance-induced behavior.

## Risks
- Minimal; depends on compliance label mapping correctness.

## Study Notes
- Small but important introspection correctness fix (bug `7518`).
