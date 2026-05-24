# Research: sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519_sk-cert.pub

Source group: `group-004292-9aa286c38601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/README`
- **Purpose:** Declares this directory as fixed preparatory input for fuzzing tests and seed corpus generation.
- **Important symbols/configuration:** Contract statement: files correspond to `../fixed-keys`; changing them requires regenerating affected seed corpora.
- **Dependencies/integration role:** Governs maintenance workflow for fuzz harness inputs used by OpenSSH regress fuzz tests.
- **Risks:** Silent fixture drift if keys/scripts change without corpus refresh; can invalidate fuzz reproducibility.
- **Study notes:** Treat this as a “fixture immutability” rule for the whole directory.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/create-agent-corpus.sh`
- **Purpose:** Drives `ssh-agent`/`ssh-add` through multiple request types to emit agent message samples for fuzz corpus seeding.
- **Important symbols/configuration:** `set -xe`; `SSH_AUTH_SOCK=$PWD/sock`; agent launched as `../../../../ssh-agent -D -a ...`; `PRIV="id_ecdsa id_ecdsa_sk id_ed25519 id_ed25519_sk id_rsa"`; cleanup trap `kill $AGENT_PID`.
- **Dependencies/integration role:** Depends on local test keys, `ssh-agent`, `ssh-add`, and a specially hacked agent build (comment notes `sk-dummy.o`/`ssh-sk.o` and request dumping). Exercises add, sign (`-T`), list (`-l`/`-L`), delete (`-d`/`-D`), constrained add (`-c -t 3h`), PKCS#11 add/remove error paths (`-s/-e /fake`).
- **Risks:** Environment-sensitive (`sleep 1` race, relative path assumptions); requires nonstandard agent instrumentation; missing any referenced key breaks flow.
- **Study notes:** This file is the main behavioral map of desired agent protocol coverage for corpus generation.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_dsa`
- **Purpose:** Static DSA private key fixture for parser/agent fuzz inputs.
- **Important symbols/configuration:** PEM-like OpenSSH private-key envelope (`BEGIN OPENSSH PRIVATE KEY`), unencrypted test material.
- **Dependencies/integration role:** Companion to `id_dsa.pub`; may be used by broader fixed-key fixtures even if not in current `PRIV` list.
- **Risks:** DSA is legacy/deprecated in many contexts; easy to break pair consistency if regenerated alone.
- **Study notes:** Validate pairing with `ssh-keygen -y/-lf` when updating fixtures.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_dsa.pub`
- **Purpose:** Public counterpart fixture for `id_dsa`.
- **Important symbols/configuration:** Key type prefix `ssh-dss`.
- **Dependencies/integration role:** Used for public-key parsing and possible sign/verify paths tied to matching private key.
- **Risks:** If detached from `id_dsa`, tests can fail in non-obvious ways.
- **Study notes:** Keep as immutable test vector unless corpus/key set refresh is intentional.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ecdsa`
- **Purpose:** ECDSA (nistp256) private key fixture.
- **Important symbols/configuration:** OpenSSH private-key format; algorithm family implied by paired `.pub`.
- **Dependencies/integration role:** Included in script `PRIV`; actively used in agent add/sign/remove corpus generation.
- **Risks:** Any format/content mutation changes agent request bytes and invalidates seed assumptions.
- **Study notes:** One of the primary corpus-driving keys.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ecdsa-cert.pub`
- **Purpose:** SSH certificate fixture for ECDSA key-path parsing.
- **Important symbols/configuration:** Type `ecdsa-sha2-nistp256-cert-v01@openssh.com`; comment ends with `id_ecdsa.pub`.
- **Dependencies/integration role:** Extends coverage beyond raw keys into certificate wire format handling.
- **Risks:** Cert metadata/signature are opaque in-line; regenerating base key without cert refresh causes mismatch.
- **Study notes:** Use `ssh-keygen -L -f` to inspect principals/options/validity during maintenance.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ecdsa.pub`
- **Purpose:** Public ECDSA fixture paired with `id_ecdsa`.
- **Important symbols/configuration:** Prefix `ecdsa-sha2-nistp256`.
- **Dependencies/integration role:** Used by `ssh-add -T *.pub` in corpus script.
- **Risks:** Pair drift with private or cert files reduces determinism.
- **Study notes:** Central to sign-test step in `create-agent-corpus.sh`.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ecdsa_sk`
- **Purpose:** Security-key (FIDO/U2F-style) ECDSA private key fixture.
- **Important symbols/configuration:** SK algorithm family (`sk-ecdsa-sha2-nistp256@openssh.com` via pairing); includes application string marker (`ssh:` visible in encoded payload context).
- **Dependencies/integration role:** Included in `PRIV`; relies on agent build assumptions about `ssh-sk`/dummy SK support.
- **Risks:** SK flows are implementation-sensitive; without dummy SK wiring this path may fail or reduce coverage.
- **Study notes:** Important for exercising hardware-backed key protocol handling without real hardware.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ecdsa_sk-cert.pub`
- **Purpose:** Certificate fixture for SK-ECDSA key type.
- **Important symbols/configuration:** Type `sk-ecdsa-sha2-nistp256-cert-v01@openssh.com`; has user-style comment suffix.
- **Dependencies/integration role:** Adds cert parsing coverage for SK key namespace.
- **Risks:** Coupled to both SK key material and cert signer; fragile if any component is regenerated alone.
- **Study notes:** Useful for checking cert parser behavior across nonstandard key families.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ecdsa_sk.pub`
- **Purpose:** Public SK-ECDSA fixture paired to `id_ecdsa_sk`.
- **Important symbols/configuration:** Prefix `sk-ecdsa-sha2-nistp256@openssh.com`; comment `djm@...`.
- **Dependencies/integration role:** Used in public-key verification/sign-test style flows.
- **Risks:** Comment/token formatting changes can alter parser-path coverage.
- **Study notes:** Keep exact spacing and field count stable for deterministic corpus bytes.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519`
- **Purpose:** Ed25519 private key fixture.
- **Important symbols/configuration:** OpenSSH private-key envelope; modern non-RSA/non-ECDSA algorithm coverage.
- **Dependencies/integration role:** Included in `PRIV`; directly exercised by add/sign/delete steps.
- **Risks:** Mutation impacts high-frequency test path because Ed25519 is commonly used in modern configs.
- **Study notes:** Good baseline key for minimal-format modern algorithm behavior.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519-cert.pub`
- **Purpose:** SSH certificate fixture for Ed25519.
- **Important symbols/configuration:** Type `ssh-ed25519-cert-v01@openssh.com`; comment references `id_ed25519.pub`.
- **Dependencies/integration role:** Covers cert parsing for modern key type.
- **Risks:** Hidden cert internals can go stale versus underlying key/signer.
- **Study notes:** Inspect with `ssh-keygen -L` when validating fixture integrity.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519.pub`
- **Purpose:** Public Ed25519 counterpart.
- **Important symbols/configuration:** Prefix `ssh-ed25519`.
- **Dependencies/integration role:** Included by wildcard `*.pub` sign-test operation in corpus script.
- **Risks:** Small formatting edits (whitespace/newlines) may still affect corpus bytes.
- **Study notes:** Keep byte-for-byte stable for reproducible fuzz seeds.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519_sk`
- **Purpose:** Security-key Ed25519 private fixture.
- **Important symbols/configuration:** SK algorithm family (`sk-ssh-ed25519@openssh.com` via pairing), OpenSSH private wrapper.
- **Dependencies/integration role:** Included in `PRIV`; exercises SK-specific agent operations under dummy SK setup.
- **Risks:** Strong dependency on special test agent behavior noted in script header.
- **Study notes:** Key file for fuzzing agent handling of SK metadata/pathways.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519_sk-cert.pub`
- **Purpose:** Certificate fixture for SK-Ed25519.
- **Important symbols/configuration:** Type `sk-ssh-ed25519-cert-v01@openssh.com`; comment `djm@...`.
- **Dependencies/integration role:** Expands cert parsing matrix to include SK + Ed25519 combination.
- **Risks:** Multi-way coupling (SK key + cert + signer) makes partial updates risky.
- **Study notes:** High-value fixture for protocol edge coverage in cert parsers.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_ed25519_sk.pub`
- **Purpose:** Public SK-Ed25519 counterpart fixture.
- **Important symbols/configuration:** Prefix `sk-ssh-ed25519@openssh.com`.
- **Dependencies/integration role:** Supports public key parsing and sign-test wildcard coverage.
- **Risks:** Field-order/spacing sensitivity for strict parsers and corpus reproducibility.
- **Study notes:** Keep aligned with `id_ed25519_sk` and SK cert fixture.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_rsa`
- **Purpose:** RSA private key fixture for legacy/widely deployed algorithm coverage.
- **Important symbols/configuration:** OpenSSH private-key envelope with large RSA parameters.
- **Dependencies/integration role:** Included in `PRIV`; actively used in corpus script request sequence.
- **Risks:** Large key blob materially influences fuzz seed diversity; accidental regeneration causes broad corpus drift.
- **Study notes:** Keep synchronized with `id_rsa.pub` and `id_rsa-cert.pub`.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_rsa-cert.pub`
- **Purpose:** SSH certificate fixture for RSA keys.
- **Important symbols/configuration:** Type `ssh-rsa-cert-v01@openssh.com`; comment references `id_rsa.pub`.
- **Dependencies/integration role:** Provides cert-format coverage for RSA branch in parser logic.
- **Risks:** RSA cert path can regress independently from raw RSA key path; stale cert/key pairing is common maintenance pitfall.
- **Study notes:** Verify cert metadata with `ssh-keygen -L` during any fixture refresh.

### FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/testdata/id_rsa.pub`
- **Purpose:** Public RSA counterpart fixture.
- **Important symbols/configuration:** Prefix `ssh-rsa`.
- **Dependencies/integration role:** Used by wildcard `.pub` sign-test and parser coverage.
- **Risks:** Any mismatch with `id_rsa` can break add/sign expectations in corpus generation.
- **Study notes:** Treat as immutable corpus seed input unless doing coordinated key+corpus regeneration.

