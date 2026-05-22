# Research: sources/arch-packaging/aurweb/docker/ca-entrypoint.sh

## Purpose
Bootstraps a local `step-ca`, generates a root CA and localhost leaf cert/key pair in `/data`, and prepares cert trust for nginx/FastAPI TLS in Docker.

## Important Symbols / Config
- Data outputs: `/data/root_ca.crt`, `/data/localhost.cert.pem`, `/data/localhost.key.pem`.
- CA identity/config: `STEP_CA_NAME='aurweb'`, `STEP_CA_DNS='localhost'`, `STEP_CA_URL='https://localhost:8443'`.
- Password handling: random password file at `$(step-cli path)/password.txt` used for CA init/provisioner.
- Certificate issuance: `step-cli ca certificate --not-after=8800h ...`.
- State gate: if `/root/.step/config` missing, script regenerates CA/certs; otherwise defers to command.

## Dependencies
- CLI tools: `step-cli`, `step-ca`, `openssl`, `update-step-config`, `killall`.
- Writable `/data` mount for persisted cert artifacts.
- TCP readiness check uses bash `/dev/tcp` to wait on port `8443`.

## Integration Role
Provides internal PKI for the Docker stack; downstream `nginx-entrypoint.sh` consumes generated files to expose HTTPS locally.

## Risks
- Uses permissive file modes (`chmod 666` cert/key, `chmod 777 /data`), acceptable for local dev but unsafe for production.
- CA regeneration on config inconsistency requires browser trust re-import and can break active sessions.
- `killall step-ca` may terminate unrelated processes if reused in non-isolated contexts.

## Study Notes
- Script mixes idempotent checks with destructive reset (`rm -rf $STEP_DIR/*` and deleting `/data` certs).
- Startup behavior hinges on step config directory existence, not solely `/data` artifacts.
