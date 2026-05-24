# Research: sources/desktop/qtbase/tests/manual/network/ssl/client-auth/certs/accepted-client.conf

Source group: `group-017216-eaffa4e9b3e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/network/ssl/client-auth/certs/.gitignore`
- **Purpose**: Keeps the cert fixture directory clean in git by ignoring generated artifacts while allowing only control files to be tracked.
- **Important configuration**:
  - `*` ignores everything in the directory.
  - `!/.gitignore`, `!/generate.sh`, `!/accepted-client.conf` explicitly re-include the three source files.
- **Dependencies**: Indirectly tied to `generate.sh` outputs (all generated PEM/CSR/SRL files remain untracked).
- **Integration role**: Supports manual SSL client-auth test workflow by preventing accidental commit of ephemeral/private key material.
- **Risks**:
  - Easy to lose locally generated certs/keys if user expects them to be versioned.
  - Broad ignore pattern can hide unintended files unless explicitly un-ignored.
- **Study notes**: This is a classic “ignore-all + allowlist” pattern for test fixture generation directories.

### `sources/desktop/qtbase/tests/manual/network/ssl/client-auth/certs/accepted-client.conf`
- **Purpose**: OpenSSL request config for generating a client certificate intended to be accepted by the test server.
- **Important symbols/configuration**:
  - `default_md = sha512` enforces SHA-512 for CSR signing digest.
  - `basicConstraints = CA:FALSE` marks cert as end-entity, not CA.
  - `extendedKeyUsage = clientAuth` scopes cert for TLS client auth.
  - `prompt = no` + fixed DN block makes certificate generation non-interactive/reproducible.
  - Subject DN fields identify a fake Qt client cert.
- **Dependencies**: Consumed by `openssl req ... -config accepted-client.conf` in `generate.sh`.
- **Integration role**: Defines semantic properties of the “accepted client” identity used in manual client-auth scenarios.
- **Risks**:
  - File has duplicate `[req]` sections; OpenSSL behavior depends on parser precedence and may be surprising.
  - Static subject values can collide across environments if uniqueness matters.
- **Study notes**: EKU `clientAuth` is the key functional flag for mutual TLS acceptance logic tests.

### `sources/desktop/qtbase/tests/manual/network/ssl/client-auth/certs/generate.sh`
- **Purpose**: Bootstraps local cert material for manual Qt SSL client-auth testing (server certs via `mkcert`, plus a custom CA and accepted client cert via OpenSSL).
- **Important symbols/configuration**:
  - Safety helpers: `warn`, `die`.
  - Preconditions: checks `mkcert` and `openssl` exist.
  - Path handling: resolves script dir and runs in-place (`pushd "$SCRIPTPATH"`).
  - `mkcert 127.0.0.1` and `mkcert -client 127.0.0.1` generate localhost/server+client certs.
  - Generates CA: `ca-key.pem` + `rootCA.pem` (`openssl req -new -x509 -noenc -days 365 ...`).
  - Generates accepted client cert: key + CSR from config + signed cert (`accepted-client.pem`, 45 days).
  - Cleanup removes CSR and serial file.
- **Dependencies**:
  - External tools: `mkcert`, `openssl`, shell utilities (`realpath`, `dirname`, `pushd/popd`).
  - Local config: `accepted-client.conf`.
- **Integration role**: Produces the concrete certificate/key files used by the manual `client-auth` Qt network SSL test assets.
- **Risks**:
  - Private keys are unencrypted on disk (`-noenc`, generated key files) and should remain local.
  - Script is non-idempotent regarding existing files (overwrites without prompts depending on tool behavior).
  - Uses short cert lifetime for accepted client (45 days), causing periodic test breakage if stale.
  - Relies on user trust-store setup (`mkcert -install` reminder only).
- **Study notes**:
  - Test setup appears to mix mkcert-generated certs with a separately generated CA/client chain, likely to exercise acceptance/rejection paths in manual mTLS testing.
  - Because this is under `tests/manual`, operation is expected to be developer-driven rather than CI-automated.

