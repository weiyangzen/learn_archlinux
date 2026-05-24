**CHUNK: `sources/security/gnupg/g10/ChangeLog-2011` (partial view)**
**Purpose**
- Historical maintenance log for GnuPG `g10` (OpenPGP engine), spanning roughly 2001–2011 in this chunk.
- Captures behavior changes, security fixes, API migrations, CLI option evolution, and interoperability work.
- Key meta-note: on **2011-12-01**, manual ChangeLog maintenance ended; future detail moved to Git commit history.

**Important symbols/configuration surfaced in this chunk**
- Agent/card flow: `call-agent.c`, `card-util.c`, `scdaemon`, `gpg-agent`, options around passphrase/card operations (`--use-agent`, `--no-use-agent`, `--gpg-agent-info`, `--change-pin`, `--card-edit`).
- Keyserver stack: migration from helper/spawn-heavy paths toward `dirmngr` (`call-dirmngr.c`, `keyserver_fetch`, `keyserver_import_*`, keyserver options like `try-dns-srv`, `include-subkeys`).
- Crypto algorithm policy/compliance: ECC/ECDSA/ECDH integration (2011), DSA2 handling, MDC behavior, PGP compatibility switches (`--pgp2`, `--pgp6`, `--pgp7`, `--rfc2440`, `--rfc4880`).
- Trust and validity handling: `trustdb.c` model/options (`classic`, `openpgp`, `always`), disabled/expired key logic, trust signatures/regexp handling.
- Packet/parser internals: repeated hardening in `parse-packet.c`, `build-packet.c`, `pubkey-enc.c`, `seskey.c`, and status/reporting codes (`STATUS_ERROR`, `VALIDSIG` enrichments, expiration statuses).

**Dependencies and external interfaces**
- Tight coupling to `libgcrypt` API changes (MPI types, digest handling, ECC support).
- `libassuan`/assuan API migrations for agent/server IPC.
- `libgpg-error` normalization (`gpg_error`, `gpg_strerror`, standardized error codes).
- External keyserver helpers and later `dirmngr` integration as network boundary.
- Cross-platform conditionals for W32/Cygwin/RISC OS are frequent and materially affect behavior.

**Integration role in the repository**
- Serves as an archaeology index for why current `g10` codepaths, flags, and data structures look the way they do.
- Especially useful for tracing large subsystem transitions: secret-key handling via agent, keyserver architecture, ECC enablement, and trustdb semantics.

**Risks / caveats**
- Not executable spec; entries are terse and sometimes typo-prone.
- This is a partial chunk; context can be split across missing bytes and later commits.
- After 2011-12-01, this file is intentionally incomplete by design; relying on it alone misses later behavior.

**Study notes**
- For modern behavior, pair these notes with Git history around transition points: 2006 (agent requirement), 2010 (secret/public key unification work), 2011 (ECC + dirmngr changes).
- Prioritize reading `parse-packet.c`, `keyserver.c`, `call-agent.c`, `trustdb.c`, and `keygen.c` when mapping current security/integration behavior back to this history.
