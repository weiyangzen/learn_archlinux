# Research: sources/arch-packaging/archinstall/tests/data/test_creds.json

## Purpose
Credential fixture for standard (non-encrypted-container) credentials parsing and credentials roundtrip save tests.

## Important Symbols / Config
- `root_enc_password`: string hash placeholder.
- `users`: list with one user object containing `enc_password`, `sudo`, `username`, `groups`.

## Dependencies
- Provided by `creds_fixture` in `tests/conftest.py`.
- Parsed in `tests/test_args.py` when passed through `--creds`.
- Used in `tests/test_configuration_output.py::test_creds_roundtrip` for save/read equality.

## Integration Role
- Baseline credentials schema fixture for `AuthenticationConfiguration` and `User` mapping.
- Verifies output serializer preserves credentials content structure.

## Risks
- Uses placeholder hashes that are structurally simple; may not represent all accepted hash formats.
- Single-user coverage only; does not stress multi-user or edge-group cases.

## Study Notes
- This fixture is intentionally compact and stable, making it useful for deterministic roundtrip assertions.
