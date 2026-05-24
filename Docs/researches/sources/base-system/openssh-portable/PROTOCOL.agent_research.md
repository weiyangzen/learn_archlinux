# Research: sources/base-system/openssh-portable/PROTOCOL.agent

Source group: `group-004253-33c6fc942ec5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/.depend`
- **Purpose:** Auto-generated C dependency index (`makedepend`) mapping each `*.o` target to headers; used to detect stale dependency graphs.
- **Important symbols/config:** `# DO NOT DELETE`, `make depend`, massive per-object include chains (notably `includes.h`, `config.h`, `defines.h`, `platform.h`, `openbsd-compat/*`, `entropy.h`).
- **Dependencies:** Reflects compile-time coupling across auth, kex, cipher, sshbuf, server/client, sandbox, sftp, and compat layers.
- **Integration role:** Build correctness guard; `Makefile.in` has `depend-rebuild`/`depend-check` targets that regenerate and compare this file.
- **Risks:** Easy to become stale after header/source changes; stale `.depend` can cause incomplete rebuilds and subtle CI/packaging drift.
- **Study notes:** Treat as derived artifact, not source of truth for architecture; use it to quickly identify include fan-in/fan-out hotspots (e.g., `monitor.o`, `sshd-*.o`, `kex.o`).

### `sources/base-system/openssh-portable/.git`
- **Purpose:** Declares this directory as a Git submodule worktree pointer.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/base-system/openssh-portable`.
- **Dependencies:** Depends on parent repo’s `.git/modules/...` structure.
- **Integration role:** Ensures submodule metadata and history are stored in superproject gitdir, not locally.
- **Risks:** Moving/copying this folder without matching superproject metadata breaks Git operations.
- **Study notes:** Confirms OpenSSH portable source is managed as a nested module in this repo.

### `sources/base-system/openssh-portable/.git_allowed_signers`
- **Purpose:** SSH allowed signers list for commit/tag signature verification.
- **Important symbols/config:** Principal entries (`dtucker@...`, `djm@...`, `tim@...`), key types (`ssh-ed25519`, `sk-ecdsa-*`, `sk-ssh-ed25519*`), one `valid-before="20241206"`.
- **Dependencies:** Used by Git SSH signature verification workflows (`gpg.format=ssh`, `gpg.ssh.allowedSignersFile`).
- **Integration role:** Trust policy for maintainer signature checks in this source tree.
- **Risks:** Expired `valid-before` entries can fail verification; stale keys can block or weaken trust decisions.
- **Study notes:** Map principals to current maintainers and check rotation cadence.

### `sources/base-system/openssh-portable/.git_allowed_signers.asc`
- **Purpose:** Detached PGP signature over the allowed-signers data (integrity/authenticity layer).
- **Important symbols/config:** Standard armored `BEGIN/END PGP SIGNATURE`.
- **Dependencies:** Requires corresponding signer public key in local keyring for verification.
- **Integration role:** Lets consumers verify the trust policy file itself, not only commits.
- **Risks:** If verification is skipped, signer-list tampering becomes possible.
- **Study notes:** Pair verification of `.git_allowed_signers` with this `.asc` in supply-chain checks.

### `sources/base-system/openssh-portable/.gitignore`
- **Purpose:** Ignore build outputs, generated autotools files, binaries, and temporary artifacts.
- **Important symbols/config:** Ignores `config.h`, `configure`, `*.o`, `*.a`, tool binaries (`ssh`, `sshd`, etc.); exceptions for regress Makefiles.
- **Dependencies:** Matches artifacts produced by `Makefile.in`/autoconf workflow.
- **Integration role:** Keeps VCS clean during local builds/tests and distribution prep.
- **Risks:** Over-broad ignores can hide accidental source files; under-broad ignores pollute diffs.
- **Study notes:** “Ignored on main branch” block indicates branch policy split between generated files and source branch hygiene.

### `sources/base-system/openssh-portable/.skipped-commit-ids`
- **Purpose:** Ledger of upstream commits intentionally skipped in this import/sync history.
- **Important symbols/config:** Commit SHA + short reason; many entries around `Makefile` tweaks, `moduli` updates, relinking kits, old upstream tree notes.
- **Dependencies:** Depends on upstream OpenSSH history and local porting policy.
- **Integration role:** Provenance/audit trail for divergence management during mirroring or rebasing.
- **Risks:** Manual list can drift or miss rationale; skipped security-relevant commits would be high-impact if misclassified.
- **Study notes:** Categorize skipped commits (build-system noise vs functional/security) to validate no critical omissions.

### `sources/base-system/openssh-portable/CREDITS`
- **Purpose:** Human contributor acknowledgements across core OpenSSH and portability work.
- **Important symbols/config:** Names + contribution areas (PAM, AIX, SCO, Solaris, packaging, bugfixes, etc.).
- **Dependencies:** Historical/social metadata only.
- **Integration role:** Attribution and project history context.
- **Risks:** Primarily maintenance/accuracy risk (stale or incomplete acknowledgements), not runtime.
- **Study notes:** Useful for understanding why many platform-specific compatibility layers exist.

### `sources/base-system/openssh-portable/INSTALL`
- **Purpose:** Build/install/configure operator guide for portable OpenSSH.
- **Important symbols/config:** Prereqs (C89+ variadic macros), required privsep setup, optional deps (`zlib`, `libcrypto`, `PAM`, `libedit`, `libfido2`, `ldns`), key configure flags (`--with-pam`, `--without-openssl`, `--with-audit`, etc.).
- **Dependencies:** External libs/toolchain (`autoconf`, `automake`, `makedepend`, PRNG daemons, PAM stack).
- **Integration role:** Canonical workflow from `./configure && make && make install` to host key generation and PAM wiring.
- **Risks:** Misconfiguration can reduce crypto/auth capabilities (e.g., `--without-openssl`) or break auth (`UsePAM` + missing PAM config).
- **Study notes:** Cross-check with packaging defaults; privilege separation requirement is operationally critical.

### `sources/base-system/openssh-portable/LICENCE`
- **Purpose:** Consolidated licensing terms for all OpenSSH components.
- **Important symbols/config:** Explicit “no GPL code”; mix of BSD-2/3, ISC, MIT-style, public domain (Rijndael), plus compatibility subtree license breakdown.
- **Dependencies:** Applies to files/components by origin; ties into `openbsd-compat` and bundled crypto/utility code.
- **Integration role:** Legal compliance baseline for redistribution and downstream packaging.
- **Risks:** Misattributing subcomponent license obligations can create compliance exposure.
- **Study notes:** For redistribution audits, map each compiled object/subdir to the license families listed here.

### `sources/base-system/openssh-portable/Makefile.in`
- **Purpose:** Autoconf template for the full portable build, link, install, test, clean, and dependency workflows.
- **Important symbols/config:**  
  - Paths/macros: `PATHS`, `PRIVSEP_PATH`, `SSH_*` install locations.  
  - Core object sets: `LIBSSH_OBJS`, `SSHD_*_OBJS`, `SFTP_*`, `SK/P11` objects.  
  - Targets: `ssh`, `sshd`, split daemons (`sshd-session`, `sshd-auth`), helpers (`ssh-sk-helper`, `ssh-pkcs11-helper`), tests/regress.  
  - Maintenance targets: `depend-check`, `distprep`, `host-key`, `install-*`.
- **Dependencies:** `openbsd-compat/libopenbsd-compat.a`, external libs (`LIBS`, `GSSLIBS`, `K5LIBS`, `LIBFIDO2`, `LIBEDIT`, `LIBWTMPDB`), generated `config.h`.
- **Integration role:** Central build graph and packaging/install behavior, including man/config path rewriting and regression harness wiring.
- **Risks:** Complex link lines and feature-conditional object sets can cause platform-specific breakage; duplicate `-lssh/-lopenbsd-compat` patterns merit scrutiny; install permissions (e.g., `ssh-keysign` mode `4711`) are security-sensitive.
- **Study notes:** Start architecture tracing from object lists; compare with `.depend` to see actual header coupling behind declared link units.

### `sources/base-system/openssh-portable/OVERVIEW`
- **Purpose:** Legacy high-level architecture walkthrough for early OpenSSH.
- **Important symbols/config:** Explicit obsolete notice (not updated after OpenSSH-1.2); still names enduring subsystems (`sshbuf*`, `packet.c`, `channels.c`, auth modules).
- **Dependencies:** Historical doc; references older file names/concepts.
- **Integration role:** Orientation aid only, not authoritative current design.
- **Risks:** Following it literally can mislead on modern code paths and binaries.
- **Study notes:** Use for conceptual vocabulary, then validate against current `Makefile.in` object graph and current protocol docs.

### `sources/base-system/openssh-portable/PROTOCOL`
- **Purpose:** Canonical record of OpenSSH protocol deviations/extensions over RFC baseline.
- **Important symbols/config:**  
  - Transport: delayed zlib, cert key algs, EtM MACs, AES-GCM behavior notes, `chacha20-poly1305@openssh.com`, ping (`SSH2_MSG_PING/PONG`), strict KEX, ext-info-in-auth.  
  - Connection: `eow@openssh.com`, `no-more-sessions@openssh.com`, tunnel channels, streamlocal forwarding, hostkey rotation, `INFO@openssh.com`.  
  - Auth: host-bound publickey method.  
  - SFTP extensions: `posix-rename@openssh.com`, `statvfs`, `hardlink`, `fsync`, `limits`, `expand-path`, `copy-data`, `home-directory`, `users-groups-by-id@openssh.com`.
- **Dependencies:** RFC4253/4254/5656/8308 + multiple I-Ds; implemented across packet/channel/auth/sftp modules.
- **Integration role:** Interop contract for clients/servers and feature negotiation behavior.
- **Risks:** Peer compatibility issues with non-OpenSSH implementations; some extensions intentionally gated by peer banner due to known broken stacks.
- **Study notes:** Prioritize sections 1.9 (strict KEX) and 3.1 (host-bound auth) for modern security behavior analysis.

### `sources/base-system/openssh-portable/PROTOCOL.agent`
- **Purpose:** OpenSSH-specific extensions to SSH agent protocol.
- **Important symbols/config:**  
  - `session-bind@openssh.com` binding to session ID + hostkey signature.  
  - `restrict-destination-v00@openssh.com` destination/path constraints with hostkey lists.  
  - `associated-certs-v00@openssh.com` for PKCS#11 certificate association.
- **Dependencies:** Base SSH agent draft plus OpenSSH agent/client implementations.
- **Integration role:** Hardens forwarded-agent usage and enables constrained key behavior and token cert grafting.
- **Risks:** Constraint enforcement correctness is security-critical; malformed/partial bindings could weaken trust path controls.
- **Study notes:** Trace these extensions in `ssh-agent`, `sshconnect2`, and auth flows to understand enforcement points.

### `sources/base-system/openssh-portable/PROTOCOL.key`
- **Purpose:** Defines OpenSSH private key file format (`openssh-key-v1`).
- **Important symbols/config:** `AUTH_MAGIC`, `ciphername`, `kdfname`, `kdfoptions`, public key list + encrypted private key list, bcrypt KDF options (`salt`, `rounds`), duplicated `checkint`.
- **Dependencies:** Cipher/KDF support in key parsing and agent/keygen code.
- **Integration role:** Serialization contract for `ssh-keygen`, key loading, agent operations.
- **Risks:** Weak passphrases/low bcrypt rounds reduce protection; parser bugs are high-impact due to sensitive material handling.
- **Study notes:** Compare with `PROTOCOL.agent` key encoding references and `sshkey` implementation behavior.

### `sources/base-system/openssh-portable/PROTOCOL.krl`
- **Purpose:** Binary format specification for OpenSSH Key Revocation Lists.
- **Important symbols/config:** `KRL_MAGIC`, version fields, section types (`CERTIFICATES`, `EXPLICIT_KEY`, `FINGERPRINT_SHA1/SHA256`, `EXTENSION`, `SIGNATURE`), cert serial list/range/bitmap, key ID revocation, extension criticality.
- **Dependencies:** `ssh-keygen` KRL tooling and `krl.c` parsing logic.
- **Integration role:** Compact revocation distribution for keys/certs in SSH trust ecosystems.
- **Risks:** Signature sections are explicitly unsupported in modern OpenSSH (>=9.4 rejects signed KRL sections); consumers must align with SSHSIG recommendation to avoid load failures.
- **Study notes:** Focus on section ordering/critical-extension semantics and operational migration from legacy KRL signatures to SSHSIG-based signing.

