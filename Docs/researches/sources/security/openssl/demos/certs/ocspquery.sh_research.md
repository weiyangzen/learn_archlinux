# Research: sources/security/openssl/demos/certs/ocspquery.sh

Source group: `group-026946-93b2b47d8567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/certs/README.txt`
**Purpose**
- Describes a demo workflow for scripted certificate lifecycle testing with OpenSSL.
- Frames common pitfalls it tries to avoid: malformed CA certs, obsolete v1 certs, duplicate serials, CLI complexity.

**Important symbols/config**
- `mkcerts.sh`: builds a root CA, intermediate CA, end-entity certs, index/CRL state, and a revocation scenario.
- `ocsprun.sh`: starts test OCSP responder on port `8888`.
- `ocspquery.sh`: queries responder for cert status.

**Dependencies**
- Assumes OpenSSL CLI and the companion demo scripts/files in this directory.

**Integration role**
- Serves as the operator map tying cert generation, CRL generation, revocation, OCSP serving, and OCSP querying into one reproducible demo chain.

**Risks**
- It is descriptive only; no guardrails for accidental production use of demo artifacts or settings.

**Study notes**
- Treat this as the scenario definition; detailed behavior lives in `ca.cnf` and the shell scripts.

---

## `sources/security/openssl/demos/certs/ca.cnf`
**Purpose**
- OpenSSL config used by scripted cert/request generation and minimal CA database/CRL handling.

**Important symbols/config**
- Global: `HOME=.`, `CN="Not Defined"`, `default_ca=ca`, `config_diagnostics=1`.
- `[req]`: `prompt=no`, `distinguished_name=req_distinguished_name`, `x509_extensions=v3_ca`, `string_mask=utf8only`.
- `[req_distinguished_name]`: fixed `countryName=UK`, `organizationName=OpenSSL Group`, `commonName=$ENV::CN` (script-injected CN).
- Extension profiles:
- `[usr_cert]`: `CA:FALSE`, key usage for typical end-entity signing/encryption.
- `[ocsp_cert]`: same plus `extendedKeyUsage=OCSPSigning`.
- `[dh_cert]`: `keyUsage=keyAgreement`.
- `[v3_ca]`: CA constraints and cert/crl signing usage.
- `[ca]`: `database=index.txt`, `crlnumber=crlnum.txt`.

**Dependencies**
- Consumed by `openssl req/x509/ca` in `mkcerts.sh`; CA DB files must exist for CRL operations.

**Integration role**
- Central policy file controlling DN defaults and extension sets for all generated cert types in this demo.

**Risks**
- `[req] default_bits=1024` is weak by current standards (though script sometimes overrides to 2048).
- Hardcoded DN defaults (`UK`, `OpenSSL Group`) may leak into tests if not overridden.
- Strict `config_diagnostics=1` can break scripts on minor config/env mistakes (useful but brittle).

**Study notes**
- Key mechanism: CN is passed via environment (`CN=...`) instead of interactive prompts.
- Understand how each `-extensions` argument in scripts maps to profile sections here.

---

## `sources/security/openssl/demos/certs/mkcerts.sh`
**Purpose**
- End-to-end demo builder for PKI test assets: CA chain, leaf certs, OCSP responder cert, DH cert variants, CRLs, and revocation state.

**Important symbols/config**
- `opensslcmd()` wrapper: runs `../../apps/openssl` with `LD_LIBRARY_PATH=../..`.
- `OPENSSL_CONF=../../apps/openssl.cnf`.
- Chain creation:
- Self-signed root: `root.pem`.
- Intermediate request/key then signed cert: `intreq.pem`, `intkey.pem`, `intca.pem`.
- Leaf certs signed by intermediate: `server.pem`, `client.pem`, `rev.pem`, `resp.pem`.
- Uses `-extensions usr_cert|ocsp_cert|dh_cert|v3_ca` from `ca.cnf`.
- DH flow:
- `dhp.pem` params, DH keys/public keys, `-force_pubkey` during signing to produce DH certs.
- CRL flow:
- Initializes `index.txt`, `crlnum.txt`, marks certs `-valid`, generates `crl1.pem`, revokes `rev.pem`, generates `crl2.pem`.

**Dependencies**
- OpenSSL app binary and libs in relative demo build tree.
- `ca.cnf` profiles.
- Writable local files for all PEM/state outputs.

**Integration role**
- Produces all artifacts consumed by `ocsprun.sh` and `ocspquery.sh` (`index.txt`, `intca.pem`, `resp.pem`, `respkey.pem`, certs with revoked/non-revoked states).

**Risks**
- Mix of key sizes (2048 for CA, 1024 for many leaf/DH params) is legacy/weak.
- Uses `-md sha1` in `openssl ca` operations (legacy).
- One command uses `openssl ca -revoke ...` instead of `opensslcmd`, potentially bypassing intended local binary/lib path consistency.
- Serial handling relies on `-CAcreateserial`; repeated runs may leave stale `.srl` artifacts and affect determinism.
- Private keys are generated unencrypted (`-nodes`).

**Study notes**
- This script demonstrates stateful CA operations without using `ca` for issuance (uses `x509 -req` for issuance, then `ca -valid` to populate DB).
- Good reference for constructing revocation/OCSP test fixtures quickly.

---

## `sources/security/openssl/demos/certs/ocspquery.sh`
**Purpose**
- Queries OCSP status for demo certificates from local test responder.

**Important symbols/config**
- Uses same `opensslcmd()` wrapper and `OPENSSL_CONF`.
- Queries issuer `intca.pem`, checks `client.pem`, `server.pem`, `rev.pem`.
- Trust anchor input: `-CAfile root.pem`.
- Responder URL: `http://127.0.0.1:8888/`.
- Shows both per-cert requests and a single multi-cert request.

**Dependencies**
- Requires `ocsprun.sh` responder running and prior artifacts from `mkcerts.sh`.

**Integration role**
- Validation client in the demo pipeline; confirms revoked vs valid behavior after CRL/index setup.

**Risks**
- Hardcoded loopback/port and filenames reduce portability.
- No explicit error handling or retries.

**Study notes**
- Useful minimal template for OCSP client invocation patterns in OpenSSL CLI.

---

## `sources/security/openssl/demos/certs/ocsprun.sh`
**Purpose**
- Launches OpenSSL test OCSP responder backed by local CA index state.

**Important symbols/config**
- `PORT=8888`.
- `opensslcmd ocsp` responder args:
- `-index index.txt` (certificate status DB)
- `-CA intca.pem` and `-rother intca.pem` (issuer chain material)
- `-rsigner resp.pem -rkey respkey.pem` (responder signing identity)
- Pass-through `"$@"` for extra runtime flags.

**Dependencies**
- Requires generated artifacts from `mkcerts.sh` and OpenSSL local binary/lib paths.

**Integration role**
- Runtime service endpoint consumed by `ocspquery.sh`; ties cert DB state to OCSP responses.

**Risks**
- Demo responder likely unauthenticated/unencrypted transport (HTTP on localhost).
- No process supervision/log rotation/health checks; meant for ad hoc testing only.

**Study notes**
- Key coupling is `index.txt` status content plus responder cert with `OCSPSigning` EKU from `ocsp_cert` profile.

