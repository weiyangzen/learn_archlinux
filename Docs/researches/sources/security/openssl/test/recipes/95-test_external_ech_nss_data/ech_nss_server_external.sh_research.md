# Research: sources/security/openssl/test/recipes/95-test_external_ech_nss_data/ech_nss_server_external.sh

Source group: `group-027210-e55851bb87e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/95-test_external_ech_nss_data/ech_nss_external.sh`

- **Purpose**: Runs an external interoperability test where OpenSSL acts as TLS 1.3 + ECH server (`s_server`) and NSS `tstclnt` acts as ECH-capable client.
- **Important symbols/config**:
  - `SRCTOP`, `BLDTOP`: normalized and required to be equal (in-tree build only).
  - `O_EXE`, `O_LIB`, `PATH`, `LD_LIBRARY_PATH`, `OPENSSL_ROOT_DIR`: force use of just-built OpenSSL artifacts.
  - `ECHCONFIGFILE`: `test/certs/echdir/ech-eg.pem` source for ECHConfig.
  - `httphost=server.example`, port `8443`, TLS restricted to `-tls1_3`.
  - NSS locations derived via `nss/dist/latest` into `LDIR` (binaries) and `NLIB` (libs).
- **Dependencies**:
  - OpenSSL app binary at `$SRCTOP/apps/openssl`.
  - NSS tools: `tstclnt`, `certutil`; NSS/NSPR build/install expected under `$SRCTOP/nss/dist/...`.
  - Test cert/key material under `test/certs/`.
  - Shell utilities: `awk`, `tail`, `head`, `tr`, `ps`, `grep`.
- **Integration role**:
  - Prepares NSS trust DB (`$SRCTOP/nss/ca`) with OpenSSL test root cert.
  - Launches OpenSSL `s_server` with ECH key material and dual cert/key options (`-key/-cert`, `-key2/-cert2`).
  - Extracts base64 ECHConfig body from PEM and passes to NSS client via `-N`.
  - Returns NSS client exit code as test result.
- **Risks / fragility**:
  - Process detection via `ps | grep s_server` is broad and can match unrelated processes.
  - Server cleanup is missing; background `s_server` can linger if client fails/returns early.
  - No robust quoting on many path variables; spaces in paths could break.
  - `httpreq` is defined but not used.
  - Assumes exact ECH PEM structure (`tail/head` slice) for extraction.
- **Study notes**:
  - This script validates “NSS client -> OpenSSL ECH server” handshake path.
  - Exit codes are meaningful: `1` (unsupported build layout), `88/99` (runtime prereq failures), otherwise client result.

## FILE: `sources/security/openssl/test/recipes/95-test_external_ech_nss_data/ech_nss_server_external.sh`

- **Purpose**: Runs the inverse interoperability test where NSS `selfserv` is ECH-enabled server and OpenSSL `s_client` is ECH client.
- **Important symbols/config**:
  - `set -x`: command tracing enabled for debugging.
  - Same in-tree build enforcement (`SRCTOP == BLDTOP`) and OpenSSL env wiring as sibling script.
  - `ECHCONFIGFILE` is printed but not used for server startup; NSS generates ECH data at runtime.
  - `httphost=server.example`, request path `/`, connect target `localhost:8443`.
  - NSS DB path: `$SRCTOP/nss/server`.
- **Dependencies**:
  - NSS tools: `selfserv`, `certutil`, `pk12util`.
  - OpenSSL tools: `openssl pkcs12`, `openssl s_client`.
  - Test cert/key/root cert files from `test/certs/`.
  - `stdbuf -o0` required to get unbuffered `selfserv` output into `ss-echfile`.
- **Integration role**:
  - Initializes NSS server DB and imports trust anchor.
  - Converts OpenSSL server key/cert to PKCS#12 (`tmp.p12`) and imports into NSS DB (`pk12util`).
  - Starts NSS `selfserv` with ECH public name extension (`-X "publicname:example.com"`), captures emitted ECH config into `ss-echfile`.
  - Feeds captured ECH list to OpenSSL `s_client` via `-ech_config_list`, enforcing TLS >=1.3 by disabling older protocols.
  - Kills `selfserv` and exits with OpenSSL client status.
- **Risks / fragility**:
  - Credentials/artifacts cleanup is disabled (`sillypassfile`, `tmp.p12` kept; password echoed with `cat`).
  - Process lookup (`ps | grep selfserv`) can capture unrelated processes.
  - `ECH=$(cat ss-echfile)` assumes output is complete/valid immediately; race conditions possible despite `stdbuf`.
  - Extensive unquoted vars/path handling can break on unusual filesystem names.
- **Study notes**:
  - This script validates “OpenSSL client -> NSS ECH server” path and complements the first script.
  - Inline comment references a known NSS limitation/bug for supplying explicit ECH key/config rather than generated server-side output.

