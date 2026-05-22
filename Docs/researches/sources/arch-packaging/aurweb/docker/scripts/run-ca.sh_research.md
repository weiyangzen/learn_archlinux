# Research: `sources/arch-packaging/aurweb/docker/scripts/run-ca.sh`

## Purpose
Starts the `step-ca` certificate authority service using config and password paths derived from `step-cli`.

## Important symbols and config
- `STEP_DIR="$(step-cli path)"`: discovers step runtime directory.
- `STEP_PASSWD_FILE="$STEP_DIR/password.txt"`: password source for CA startup.
- `STEP_CA_CONFIG="$STEP_DIR/config/ca.json"`: CA server config path.
- `exec step-ca "$STEP_CA_CONFIG" --password-file="$STEP_PASSWD_FILE"`: process replacement for container main process.

## Dependencies
- External commands: `step-cli`, `step-ca`.
- Existing initialized step directory layout containing `password.txt` and `config/ca.json`.

## Integration role
- Provides local TLS CA service supporting HTTPS-enabled development stack (referenced by nginx messaging and config mutation script).
- Likely paired with `update-step-config` and nginx certificates in Docker setup.

## Risks
- No validation for missing files; startup fails if step state not initialized.
- Password file exposure risk if directory permissions are weak.
- Script assumes default `step-cli` path semantics; custom layouts may break.

## Study notes
- Minimal launcher by design; all policy/state management is externalized to step config generation and provisioning steps.
