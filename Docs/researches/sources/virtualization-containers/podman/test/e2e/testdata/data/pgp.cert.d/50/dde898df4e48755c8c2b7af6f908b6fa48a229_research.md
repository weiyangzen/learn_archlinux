# Research: sources/virtualization-containers/podman/test/e2e/testdata/data/pgp.cert.d/50/dde898df4e48755c8c2b7af6f908b6fa48a229

Source group: `group-034866-aa1475342a1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/e2e/testdata/data/pgp.cert.d/50/dde898df4e48755c8c2b7af6f908b6fa48a229`

- **Purpose**
  - Binary OpenPGP certificate fixture used by Podman e2e Sequoia-signing tests (not source code).
  - Represents the cert for fingerprint `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229`, which is the test constant used in push signing tests.

- **Important symbols / configuration**
  - Primary fingerprint: `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229`.
  - Primary keyid in packets: `F6F908B6FA48A229`.
  - User ID: `Skopeo Sequoia testing key`.
  - Contains Sequoia-style notation `salt@notations.sequoia-pgp.org`.
  - Stored in Sequoia cert-store layout `pgp.cert.d/<first-byte>/<rest-lowercase-fingerprint>`.

- **Dependencies**
  - Consumed indirectly via `SEQUOIA_HOME=testdata` in Sequoia signing flow in [push_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/e2e/push_test.go:307).
  - Fingerprint must match [testSequoiaKeyFingerprint](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/e2e/push_test.go:21).
  - Works with sibling fixture stores under `testdata/data/keystore/softkeys/*.pgp` and other `pgp.cert.d/*` entries.

- **Integration role**
  - Supports `podman push --sign-by-sq-fingerprint <fingerprint>` / pull verification path for image signature policy tests in [push_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/e2e/push_test.go:315).
  - Policy wiring for the signed pull expectation is generated in [common_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/e2e/common_test.go:1494).

- **Risks**
  - Opaque binary fixture: accidental edits/newline transforms will silently break tests.
  - Any key rotation requires synchronized updates across fingerprint constant, `sequoia-key.pub`, `pgp.cert.d`, and `keystore/softkeys`.
  - Environment sensitivity: tests depend on Sequoia availability and writable config paths; failures may appear as skips rather than hard failures.

- **Study notes**
  - Fast validation commands: `file <path>`, `gpg --list-packets <path>`, `strings -n 8 <path>`.
  - `rg` won’t find this fingerprint in this file because it is binary; trace usage from test code constants/env setup instead.

