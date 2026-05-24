# Research: sources/base-system/openssh-portable/regress/misc/ssh-verify-attestation/ssh-verify-attestation.c

Source group: `group-004294-0e99ba94c4f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/regress/misc/ssh-verify-attestation/Makefile`

- **Purpose**: Builds a standalone regression utility `ssh-verify-attestation` used to validate FIDO attestation blobs produced during `ssh-keygen` security-key enrollment.
- **Important symbols/configuration**:
- `PROG=ssh-verify-attestation`, `NOMAN=`: test/helper binary, no manpage.
- `SSHREL` + `.PATH`: pulls many sources from `usr.bin/ssh`, effectively reusing OpenSSH core code in this regress tool.
- `OPENSSL?=yes` and conditional `-DWITH_OPENSSL`: OpenSSL-backed digest/ed25519 path enabled by default.
- `SRCS`: includes local verifier plus broad OpenSSH internals (`sshkey`, `authfile`, `krl`, `sshbuf*`, `*-sk`, etc.).
- Hardening/strictness: `-fstack-protector-all`, `-Wall -Wextra -Werror` plus many specific diagnostics.
- Linkage: `-lcrypto` (conditional), `-lfido2 -lcbor`, and `-lutil`.
- **Dependencies**: OpenBSD bsd.*.mk build system semantics; OpenSSL/libcrypto; libfido2; libcbor; util library; OpenSSH internal source layout compatibility.
- **Integration role**: Acts as a regression-side consumer of OpenSSH’s internal SK/crypto/key parsing code to verify attestation artifacts outside normal `ssh-keygen` execution flow.
- **Risks**:
- Tight coupling to internal `usr.bin/ssh` file set and APIs can break on refactors.
- `-Werror` may cause portability/build friction across compilers/platforms.
- Optional OpenSSL path implies behavior/build differences if disabled.
- **Study notes**:
- Compare this target’s `SRCS` with `usr.bin/ssh` SK-related objects to understand minimal required subset.
- Track whether libfido2/cbor ABI changes require Makefile updates.

## FILE: `sources/base-system/openssh-portable/regress/misc/ssh-verify-attestation/ssh-verify-attestation.c`

- **Purpose**: CLI verifier for SSH FIDO attestation blobs (`ssh-sk-attest-v01`) plus challenge and public key, confirming attestation cryptographic validity and that credential authdata matches the SSH public key.
- **Important symbols/configuration**:
- `ATTEST_MAGIC`: strict format gate for serialized attestation blob.
- `prepare_fido_cred(...)`: parses blob fields into `fido_cred_t` and sets RP/clientdata/authdata/x509/signature.
- `cred_matches_key_ecdsa(...)` and `cred_matches_key_ed25519(...)`: reconstruct SSH SK-style public key from FIDO credential and compare via `sshkey_equal_public`.
- `cred_matches_key(...)`: key-type dispatcher (`KEY_ECDSA_SK` P-256 only, `KEY_ED25519_SK`).
- `main(...)` flags: `-U` (`fido-u2f` format), `-A` (print attestation cert PEM), `-v` verbosity escalation.
- Attestation verification path: `fido_cred_verify` for x5c/basic attestation, else `fido_cred_verify_self`.
- **Dependencies**: OpenSSH internals (`sshbuf`, `sshkey`, logging, misc, errors); libfido2 credential API; OpenSSL EC/X509/PEM/BIGNUM APIs; OpenBSD compat glue.
- **Integration role**: Regression/test utility validating that recorded enrollment artifacts are structurally correct, cryptographically verifiable, and bound to expected SSH SK public key/application (RP ID).
- **Risks**:
- Explicit limitations documented in file: no auto attestation-format detection, assumptions around RK/UV/extensions, potential bugs.
- Narrow algorithm support (ECDSA P-256 SK and ED25519 SK); unsupported types fail hard.
- Several `fido_cred_set_*` calls are unchecked for return status, so setup errors may surface later with less precise diagnostics.
- Uses duplicated assembly logic (“copied from ...” comments), creating drift risk versus upstream SK assembly implementations.
- **Study notes**:
- Validate blob layout against producer path in `ssh-keygen -Owrite-attestation`.
- Review how `k->sk_application` is used as RP ID binding and why mismatch detection depends on it.
- If extending support, add new COSE/key-type branches and keep parity with OpenSSH SK assembly/validation logic.

