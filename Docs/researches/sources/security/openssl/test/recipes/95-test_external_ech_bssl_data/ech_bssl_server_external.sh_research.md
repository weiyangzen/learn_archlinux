# Research: sources/security/openssl/test/recipes/95-test_external_ech_bssl_data/ech_bssl_server_external.sh

Source group: `group-027209-1a388a27fb4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/95-test_external_ech_bssl_data/ech_bssl_external.sh`

- **Purpose**: End-to-end interoperability test where **OpenSSL `s_server`** is tested using a **BoringSSL `bssl s_client`** with ECH enabled; passes only if client output contains `Encrypted ClientHello: yes`.
- **Important symbols/configuration**:
  - `SRCTOP`, `BLDTOP`: canonicalized and required to be equal (in-tree build only).
  - Runtime env: `PATH`, `LD_LIBRARY_PATH`, `OPENSSL_ROOT_DIR`, `unset OPENSSL_CONF`.
  - `ECHCONFIGFILE`: `test/certs/echdir/ech-eg.pem`.
  - HTTP probe: `GET /stats ... Host: server.example`.
  - OpenSSL server flags: `-ech_key`, `-tls1_3`, `-WWW`, `-naccept 1`, `-servername server.example`.
  - BoringSSL client flag: `-ech-config-list <binary file>`.
- **Dependencies**:
  - Built OpenSSL apps in-tree (`$SRCTOP/apps/openssl`).
  - Local BoringSSL install at `$SRCTOP/boringssl/.local/bin/bssl`.
  - Cert/key fixtures under `test/certs/*`, `base64`, `awk`, `mktemp`, `ps`.
- **Integration role**: Validates OpenSSL server-side ECH behavior against a non-OpenSSL client, reducing implementation bias in TLS/ECH testing.
- **Risks / fragility**:
  - Process detection via `ps | grep s_server` is broad and can match unrelated processes.
  - ECH PEM extraction assumes fixed base64 line layout (`tail -n+2 | head -n+2`), brittle if formatting changes.
  - No explicit server teardown; relies on `-naccept 1` to exit.
  - Linux/GNU assumptions (`ps -ef`, `base64 -d` behavior).
- **Study notes**:
  - Key assertion is text-based (`grep`), not protocol-structured.
  - Good reference for converting PEM-embedded ECH material into binary `ECHConfigList` for BoringSSL CLI input.

### `sources/security/openssl/test/recipes/95-test_external_ech_bssl_data/ech_bssl_server_external.sh`

- **Purpose**: Reverse interop test: **BoringSSL `s_server`** (with generated ECH keys) is validated using **OpenSSL `s_client`**.
- **Important symbols/configuration**:
  - Same in-tree env/bootstrap pattern as above (`SRCTOP==BLDTOP`, env exports).
  - Generates ECH artifacts via `bssl generate-ech`:
    - `-out-ech-config-list`, `-out-ech-config`, `-out-private-key`
    - `-public-name example.com -config-id 222 -max-name-length 0`
  - Converts config list to base64 (`base64 -w0`) for OpenSSL `-ech_config_list`.
  - BoringSSL server flags: `-ech-config`, `-ech-key`, `-www`, `-loop`.
  - OpenSSL client flags: `-ech_config_list <base64>`, `-tls1_3`, `-ignore_unexpected_eof`.
- **Dependencies**:
  - Same OpenSSL + BoringSSL build prerequisites.
  - Tempfile tools and GNU-style `base64 -w0`.
  - OpenSSL trust anchor `test/certs/rootcert.pem`.
- **Integration role**: Confirms OpenSSL client can consume BoringSSL-generated ECH config and negotiate against BoringSSL server, covering cross-implementation client path.
- **Risks / fragility**:
  - `ps | grep 'bssl s_server'` can misidentify processes.
  - Portability issue: `base64 -w0` is GNU-specific.
  - Cleanup depends on normal flow; no trap handler for abrupt failures.
  - Inline comment says “`s_client` returns 1 if ok” but script exits raw `$success` (actual shell success is `0`), so comment appears inaccurate.
- **Study notes**:
  - Useful example of CLI-level ECH key/config generation and handoff format transformation for OpenSSL.
  - Complements the first script by testing opposite traffic direction (OpenSSL server vs OpenSSL client roles).

