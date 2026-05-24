## CHUNK Notes: `sources/security/gnupg/g10/ChangeLog-2011` (chunk 2/2)

### Purpose
This chunk is a historical maintenance log (mostly 1998–2001 entries) for GnuPG `g10`, documenting security fixes, protocol compliance work, key management redesigns, portability changes, and many new CLI/status interfaces. It is not executable code, but it is a primary source for why behavior/options exist.

### Important symbols and configuration surfaced
- Core modules repeatedly changed: `g10.c`, `options.h`, `parse-packet.c`, `build-packet.c`, `sign.c`, `mainproc.c`, `getkey.c`, `trustdb.c`, `keydb.c`, `keyring.c`, `status.c`, `passphrase.c`, `hkp.c`, `keyserver.c`.
- Large option surface introduced/modified in this range, including examples like:
  - Trust/validation: `--no-auto-check-trustdb`, `--no-expensive-trust-checks`, `--max-cert-depth`
  - Compatibility modes: `--pgp2`, `--rfc1991`, `--openpgp`, `--force-v3-sigs`, `--no-force-v3-sigs`
  - Keyserver/network: `--keyserver`, `--keyserver-options`, `--refresh-keys`, `--recv-keys`, `--auto-key-retrieve`
  - Security/ops: `--no-random-seed-file`, `--preserve-permissions`, `--no-permission-warning`, `--lock-*`
- New/expanded status tokens and machine-readable output are a major theme (`NO_RECP`, `INV_RECP`, `USERID_HINT`, `KEY_CREATED`, stream/file statuses, encryption begin/end statuses, etc.).

### Dependencies and coupling patterns
- Strong coupling across packet parsing/building/signing: packet structure changes in `packet.h` propagate into parse/build/check/sign/export/import paths.
- Trust system changes (`trustdb.c`, `tdbio.c`, `keydb.c`, `keyring.c`) cascade into key listing, key selection, import/export, and signature verification behavior.
- Keyserver/HKP behavior depends on both internal modules (`hkp.c`, `keyserver.c`) and external process spawning/security checks (permissions, temp dirs, dropped privileges).
- Passphrase/agent behavior (`passphrase.c`) connects with secret-key verification (`seckey-cert.c`) and status output.

### Integration role in the codebase
- Acts as the historical contract for current GnuPG behavior, especially:
  - Why compatibility hacks/workarounds exist (PGP2/PGP5, MDC transitions, old packet forms)
  - Why trustdb/keydb architecture looks layered (major rewrites and migrations)
  - Why many options/status lines exist for scripts and frontends
- Useful for archaeology when behavior seems “odd”: this file often explains whether it was a bug fix, protocol compliance step, or compatibility concession.

### Risks and caveats
- Extremely dense and typo-prone historical text; easy to misread option names or intent.
- Entries span many refactors; symbol names may no longer match modern trees exactly.
- Some changes are temporary hacks/workarounds; treating them as timeless design intent can cause wrong conclusions.
- Security-relevant changes are interleaved with cosmetic/portability notes; selective reading can miss critical context.

### Study notes
- High-value timeline to review first:
  - 1998–1999: foundational packet/key/trust/signature architecture and status protocol growth.
  - 2000: MDC evolution, agent hooks, keyserver/import/export hardening.
  - 2001: keydb/keyring/trustdb revamps, preference/key-flag handling, attribute/photo-ID generalization.
- For deeper source research, trace these recurrent hotspots first: `parse-packet.c` ↔ `build-packet.c` ↔ `sign.c`, then `getkey.c` ↔ `trustdb.c` ↔ `keydb/keyring`, then `g10.c/options.h` for CLI surface changes.
