# Research: sources/base-system/openssh-portable/gss-serv-krb5.c

Source group: `group-004259-37862626c35e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/openssh-portable/ed25519.c`
- **Purpose:** Portable Ed25519 implementation used when `OPENSSL_HAS_ED25519` is not available. It inlines ref code from SUPERCOP/OpenBSD import and exposes keypair/sign/verify entrypoints.
- **Important symbols/configuration:** `#ifndef OPENSSL_HAS_ED25519`; exported `crypto_sign_ed25519_keypair`, `crypto_sign_ed25519`, `crypto_sign_ed25519_open`; core types `fe25519`, `sc25519`, `ge25519`; large `ge25519_base_multiples_affine` precompute table; `WINDOWSIZE` controls scalar windowing.
- **Dependencies:** `crypto_api.h` (types, `randombytes`, `crypto_hash_sha512`), libc `string.h`; relies on `includes.h` feature macros.
- **Integration role:** Crypto fallback path for SSH Ed25519 operations when OpenSSL doesn’t provide native Ed25519; keeps API-compatible behavior.
- **Risks:** Mixed constant-time and variable-time routines (`*_vartime`) require strict usage discipline; very large static table increases binary size; generated/flattened code is hard to audit manually.
- **Study notes:** Track flow: scalar/field arithmetic (`fe25519`/`sc25519`) → curve ops (`ge25519`) → keypair/sign/open wrappers. Cross-check with `ed25519.sh` for provenance and transformations.

### FILE: `sources/base-system/openssh-portable/ed25519.sh`
- **Purpose:** Code-generation script that assembles `ed25519.c` from SUPERCOP reference files.
- **Important symbols/configuration:** `AUTHOR`, `FILES`, `DATA` lists; `sed` pipeline performs inlining, symbol namespacing, static-izing, function renames, dead-code stripping.
- **Dependencies:** POSIX shell, `sed`; expects SUPERCOP source tree layout under argument path.
- **Integration role:** Build-time maintainer tool to refresh fallback Ed25519 source in a reproducible way.
- **Risks:** Heavy regex rewriting is brittle to upstream source layout/name changes; mis-rewrite can silently alter semantics.
- **Study notes:** Treat generated `ed25519.c` as derived artifact; audit both generator intent and generated diff when updating upstream snapshot.

### FILE: `sources/base-system/openssh-portable/entropy.c`
- **Purpose:** RNG seeding/reseeding helpers for OpenSSH PRNG/OpenSSL interoperability.
- **Important symbols/configuration:** `RANDOM_SEED_SIZE=48`; `seed_rng()` and `reseed_prngs()`; compile-time branches `WITH_OPENSSL`, `OPENSSL_PRNG_ONLY`.
- **Dependencies:** OpenSSL RAND APIs (`RAND_status`, `RAND_add`, `RAND_poll`, `RAND_seed`, `RAND_bytes`), OpenSSH wrappers (`ssh_libcrypto_init`, `ssh_compatible_openssl`), arc4random family.
- **Integration role:** Early process crypto initialization and post-fork reseed hygiene to avoid PRNG state reuse.
- **Risks:** Hard-fail behavior (`fatal`) on seeding/version mismatch impacts startup availability; correctness depends on platform RAND and arc4random semantics.
- **Study notes:** Verify call sites around daemon startup and fork paths; check interaction with privsep and child lifecycle.

### FILE: `sources/base-system/openssh-portable/entropy.h`
- **Purpose:** Public interface for RNG bootstrap hooks.
- **Important symbols/configuration:** `seed_rng()`, `reseed_prngs()`.
- **Dependencies:** None beyond inclusion guards.
- **Integration role:** Shared declaration for components needing initial seed or post-fork reseed.
- **Risks:** Minimal; contract clarity relies on `entropy.c` behavior.
- **Study notes:** Simple header; main value is locating consumers of RNG init/reseed.

### FILE: `sources/base-system/openssh-portable/fatal.c`
- **Purpose:** Central non-returning fatal-error path.
- **Important symbols/configuration:** `sshfatal(...)` logs with `sshlogv` then terminates via `cleanup_exit(255)`.
- **Dependencies:** `log.h`, variadic stdarg, global `cleanup_exit`.
- **Integration role:** Uniform hard-failure semantics with file/function/line context.
- **Risks:** Any call is process-terminating; misuse in recoverable paths becomes availability bug.
- **Study notes:** Pair with `fatal_f`/`fatal_fr` macro callsites to understand failure policy.

### FILE: `sources/base-system/openssh-portable/fixalgorithms`
- **Purpose:** Post-process manpage text to remove unsupported algorithms.
- **Important symbols/configuration:** Builds `sed` delete/substitute expressions from algorithm list; removes empty lines.
- **Dependencies:** POSIX shell, external `sed` binary path passed as first argument.
- **Integration role:** Packaging/build-doc cleanup for platform-specific algorithm availability.
- **Risks:** Unquoted shell/sed interpolation can mis-handle special regex chars in algorithm names.
- **Study notes:** Legacy helper script; useful to map doc-generation pipeline rather than runtime behavior.

### FILE: `sources/base-system/openssh-portable/fixpaths`
- **Purpose:** Substitute `-Dkey=value` tokens into text files using sed.
- **Important symbols/configuration:** Argument validation via `grep`; transforms `-Dk=v` to `sed -e s=k=v=g`.
- **Dependencies:** POSIX shell, `grep`, `sed`.
- **Integration role:** Build-time path/config templating utility.
- **Risks:** Uses backticks and broad regex; fragile quoting/escaping for values containing sed metacharacters.
- **Study notes:** Script is simple but brittle; if modernizing build tooling, this is a likely cleanup candidate.

### FILE: `sources/base-system/openssh-portable/groupaccess.c`
- **Purpose:** Build and query user group membership lists for authorization checks.
- **Important symbols/configuration:** Global cache `ngroups`, `groups_byname`; APIs `ga_init`, `ga_match`, `ga_match_pattern_list`, `ga_free`; uses `getgrouplist`.
- **Dependencies:** libc group APIs (`getgrouplist`, `getgrgid`), OpenSSH `match_pattern`/`match_usergroup_pattern_list`, xmalloc helpers.
- **Integration role:** Supports group-based access controls (e.g., AllowGroups/DenyGroups style matching).
- **Risks:** Global mutable state is not thread-safe/reentrant; relies on NSS/group backend consistency; potential large group-list memory expansion.
- **Study notes:** Pay attention to lifecycle discipline (`ga_init`/`ga_free`) and negative-match precedence in pattern-list checks.

### FILE: `sources/base-system/openssh-portable/groupaccess.h`
- **Purpose:** Public declarations for group access helper module.
- **Important symbols/configuration:** Declares `ga_init`, `ga_match`, `ga_match_pattern_list`, `ga_free`.
- **Dependencies:** `gid_t` type via including context.
- **Integration role:** Interface boundary for authorization components needing group checks.
- **Risks:** Minimal header-level risk.
- **Study notes:** Use to locate all group-based authorization consumers.

### FILE: `sources/base-system/openssh-portable/gss-genr.c`
- **Purpose:** Generic GSSAPI context/buffer/error utilities shared by client/server paths.
- **Important symbols/configuration:** `Gssctxt` lifecycle (`ssh_gssapi_build_ctx`, `ssh_gssapi_delete_ctx`), OID helpers, MIC/sign helpers, `ssh_gssapi_init_ctx`, mechanism-check (`ssh_gssapi_check_mechanism`), detailed error assembly.
- **Dependencies:** GSSAPI library (`gss_*`), OpenSSH buffers/logging (`sshbuf`, `debug`, `fatal_fr`), auth protocol constants.
- **Integration role:** Core glue layer between OpenSSH auth flow and mechanism-specific GSS implementations.
- **Risks:** Memory ownership is subtle (GSS buffers/OIDs/contexts); mechanism probing can have side effects; uses variable-time/display paths for diagnostics.
- **Study notes:** Track ownership transitions carefully, especially exported names, client creds, and context teardown paths.

### FILE: `sources/base-system/openssh-portable/gss-serv-krb5.c`
- **Purpose:** Kerberos-specific server-side GSSAPI integration (user authorization + delegated cred storage).
- **Important symbols/configuration:** `ssh_gssapi_krb5_userok`, `ssh_gssapi_krb5_storecreds`, `gssapi_kerberos_mech`; guarded by `GSSAPI` + `KRB5`; honors `options.gss_strict_acceptor` indirectly via generic layer and `options.use_pam` for env export.
- **Dependencies:** krb5 APIs (`krb5_*`), GSS-KRB5 (`gss_krb5_copy_ccache`), OpenSSH auth/log/session config.
- **Integration role:** Implements mech callbacks for Kerberos in `supported_mechs`.
- **Risks:** Credential cache file handling/env propagation (`KRB5CCNAME`) is security-sensitive; platform divergence (`HEIMDAL` vs MIT) adds behavioral variance.
- **Study notes:** Audit ccache creation permissions/lifetime and cleanup path coupling with `ssh_gssapi_cleanup_creds`.

### FILE: `sources/base-system/openssh-portable/gss-serv.c`
- **Purpose:** Server-side GSSAPI orchestration, mechanism selection, context acceptance, and credential handoff.
- **Important symbols/configuration:** `supported_mechs[]`, `supported_oids`, `ssh_gssapi_prepare_supported_oids`, `ssh_gssapi_server_ctx`, `ssh_gssapi_accept_ctx`, `ssh_gssapi_getclient`, `ssh_gssapi_userok`, `ssh_gssapi_storecreds`.
- **Dependencies:** GSSAPI core, OpenSSH auth/session/channel config, mechanism modules (notably Kerberos).
- **Integration role:** Main GSSAPI auth engine in sshd, bridging privileged and unprivileged stages.
- **Risks:** Global static `gssapi_client` state can be fragile across auth attempts; strict dependence on correct mechanism callbacks; sandbox-prep timing for OID discovery is important.
- **Study notes:** Distinguish privileged vs unprivileged functions as marked; follow userauth flow from token accept to final user authorization.

### FILE: `sources/base-system/openssh-portable/hmac.c`
- **Purpose:** Internal HMAC implementation layered over OpenSSH digest abstraction.
- **Important symbols/configuration:** `ssh_hmac_ctx` with inner/outer digest states; API `ssh_hmac_start/init/update/final/free`; supports key truncation via hash when key > blocksize.
- **Dependencies:** `digest.h`, `sshbuf`, secure memory wipes (`explicit_bzero`, `freezero`).
- **Integration role:** Shared MAC primitive for SSH transport and related integrity checks.
- **Risks:** Stateful API requires correct call ordering; digest algorithm validity delegated to `ssh_digest_*`; incorrect dlen handling can fail finalization.
- **Study notes:** Implementation follows standard HMAC ipad/opad construction with cached digest states for efficiency; includes RFC2104 test harness under `#ifdef TEST`.

### FILE: `sources/base-system/openssh-portable/hmac.h`
- **Purpose:** Public API for HMAC context operations.
- **Important symbols/configuration:** Declarations for byte-size query, init/update/final/free; bounded buffer attributes on pointer+len params.
- **Dependencies:** `size_t`, `u_char`, forward decls (`sshbuf`, `ssh_hmac_ctx`).
- **Integration role:** Contract for all callers performing message authentication via internal digest layer.
- **Risks:** API misuse (reusing context without init semantics understood) is caller-side.
- **Study notes:** `ssh_hmac_init(..., key=NULL, ...)` is documented as reset behavior; this is easy to miss in callsite review.

