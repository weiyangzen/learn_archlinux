# Research: sources/arch-packaging/archinstall/tests/data/test_encrypted_creds.json

## Purpose
Encrypted credentials payload fixture used to test decryption flow when credentials are supplied as an encrypted blob.

## Important Symbols / Config
- Entire file is a single serialized ciphertext-like string beginning with `$argon2id$...` and followed by a long encoded payload.
- No JSON object envelope; parser path must detect encrypted format directly.

## Dependencies
- Provided by `encrypted_creds_fixture` in `tests/conftest.py`.
- Consumed in `tests/test_args.py` encrypted credential tests:
  - `test_encrypted_creds_with_arg` (`--creds-decryption-key master`)
  - `test_encrypted_creds_with_env_var` (`ARCHINSTALL_CREDS_DECRYPTION_KEY=master`)

## Integration Role
- Validates decryption key plumbing (CLI argument and environment variable).
- Confirms decrypted output maps to expected `AuthenticationConfiguration` with hashed passwords.

## Risks
- Static encrypted blob couples tests to a specific encryption/decryption compatibility contract.
- If crypto format metadata or KDF defaults change, tests can fail even when core parsing logic is correct.

## Study Notes
- Fixture is sensitive test data structure, but contents appear synthetic and used only for deterministic decryption assertions.
