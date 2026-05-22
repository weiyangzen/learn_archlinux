# Research: sources/arch-packaging/aurweb/test/test_adduser.py

## Purpose
Tests `aurweb.scripts.adduser` CLI behavior for argument handling, default user creation, PM type assignment, and SSH public key ingestion.

## Important Symbols / Config
- `run_main(args)` patches `sys.argv` to invoke `adduser.main()`.
- `TEST_SSH_PUBKEY` fixture string used for key import path.
- Cases:
  - missing args raises `SystemExit`
  - normal user can authenticate via `User.login`
  - `-t PACKAGE_MAINTAINER` sets expected `AccountTypeID`
  - `--ssh-pubkey` persists pubkey relation

## Dependencies
- `unittest.mock`, pytest.
- Models: `User`, account type constants.
- Request helper (`aurweb.testing.requests.Request`) for login verification.

## Integration Role
Validates administrative user-provisioning script used outside web routes.

## Risks
- Direct DB state assertions without explicit teardown rely on per-test DB reset fixture.

## Study Notes
- Practical CLI regression coverage; could be extended with duplicate username/email failure tests.
