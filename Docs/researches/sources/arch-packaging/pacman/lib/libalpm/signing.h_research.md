# signing.h Research

## Purpose
Declares internal signing and key-management functions used across libalpm transaction/sync logic.

## Important Symbols / Config
- Signature path/verification: `_alpm_sigpath`, `_alpm_gpgme_checksig`
- Policy helpers: `_alpm_check_pgp_helper`, `_alpm_process_siglist`
- Key operations: `_alpm_key_in_keychain`, `_alpm_key_import`

## Dependencies
- ALPM core types (`alpm_handle_t`, `alpm_siglist_t`).

## Integration Role
Acts as bridge between core transaction code and GPGME-backed verification/key import implementation.

## Risks
- Function contracts combine verification and policy flags; misuse can unintentionally relax trust requirements.

## Study Notes
Use `_alpm_check_pgp_helper` for common policy handling instead of calling raw `_alpm_gpgme_checksig` unless low-level signature metadata is explicitly needed.
