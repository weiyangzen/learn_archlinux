# signing.c Research

## Purpose
Central signature subsystem: decodes base64 signatures, verifies package/db signatures through GPGME, processes trust/validity outcomes, and handles key lookup/import flows.

## Important Symbols / Config
- `alpm_decode_signature`: base64 decode helper.
- `init_gpgme`: one-time init, keyring sanity logs, engine setup.
- `_alpm_key_in_keychain`, `_alpm_key_import`: local lookup + interactive import (WKD first, then keyserver fallback).
- `_alpm_gpgme_checksig`: core signature verification and result materialization into `alpm_siglist_t`.
- `_alpm_check_pgp_helper`, `_alpm_process_siglist`: policy adapters for optional/marginal/unknown trust and retry behavior.
- Exported wrappers: `alpm_pkg_check_pgp_signature`, `alpm_db_check_pgp_signature`, `alpm_siglist_cleanup`.
- `alpm_extract_keyid`: parser for OpenPGP packet/subpacket issuer key IDs.
- Compile-time fallback stubs return `ALPM_ERR_MISSING_CAPABILITY_SIGNATURES` without GPGME.

## Dependencies
- `gpgme` (optional), `base64`, package/db handles, ALPM question/event/log interfaces.

## Integration Role
Used by sync validation and keyring preparation; directly participates in package/database trust enforcement.

## Risks
- Security-critical parsing and trust-state mapping; subtle parser bugs affect key discovery.
- Keyserver/WKD network dependencies create operational fragility.
- Legacy comments/branches indicate historical interoperability quirks with gpg/keyservers.

## Study Notes
There are two layers: cryptographic verification results, then policy interpretation. Keep those conceptually separate when auditing behavior.
