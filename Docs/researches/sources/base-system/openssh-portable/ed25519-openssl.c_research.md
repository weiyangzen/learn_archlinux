# Research: sources/base-system/openssh-portable/ed25519-openssl.c

Source group: `group-004258-86bece63fee6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/configure.ac`
- **Purpose:** Top-level Autoconf script for OpenSSH portable build/runtime feature detection, platform adaptation, hardening flags, crypto/backend selection, and generated `config.h`/Makefiles.
- **Important symbols/configuration:**
  - Core toggles: `--without-openssl`, `--with/without-zlib`, `--with-pam`, `--with-kerberos5`, `--with-selinux`, `--with-sandbox=...`, `--with-pie`, `--without-hardening`, `--without-stackprotect`, `--without-retpoline`.
  - Security feature macros emitted via `AC_DEFINE` (e.g. `WITH_OPENSSL`, sandbox macros, `ENABLE_PKCS11`, `ENABLE_SK`, `OPENSSL_HAS_ED25519`, `BROKEN_*` compatibility flags).
  - Per-OS case block defines large behavior matrix (Linux, BSDs, Solaris, AIX, Cygwin, etc.).
  - Generates/maintains compatibility shim headers in `openbsd-compat/include`.
- **Dependencies:** Autoconf/m4 macros (`OSSH_CHECK_*`), compiler/linker behavior, libc/headers, OpenSSL/LibreSSL/BoringSSL, zlib, PAM/KRB5/SELinux/libedit/ldns/libfido2/libwtmpdb, platform tools.
- **Integration role:** Central contract that controls which C code paths compile in files like `defines.h`, crypto/digest backends, DNS, sandbox, auth, and logging/accounting support.
- **Risks:**
  - Very high complexity and many runtime `AC_RUN_IFELSE` probes; cross-compiling may force assumptions.
  - Security posture highly sensitive to options (`--without-hardening`, fallback RNG paths, optional checks disabled).
  - Subtle platform regressions likely when changing probe logic or feature macros.
- **Study notes:** Trace from configure option → emitted macro in `config.h` → `#ifdef` use sites (especially `WITH_OPENSSL`, sandbox, `BROKEN_*`, `ENABLE_SK*`, path/login-recording macros).

## `sources/base-system/openssh-portable/crypto_api.h`
- **Purpose:** Small crypto abstraction header exposing SUPERCOP-like API pieces used by OpenSSH for hashes/signatures/KEM constants.
- **Important symbols/configuration:**
  - Type aliases `crypto_int*`/`crypto_uint*`.
  - RNG macros: `randombytes` -> `arc4random_buf`, `small_random32` -> `arc4random`.
  - `crypto_hash_sha512()` has OpenSSL and non-OpenSSL implementations (`WITH_OPENSSL` gated).
  - Ed25519 and KEM size constants and function prototypes (`sntrup761`, `mlkem768` constants present).
- **Dependencies:** `includes.h`, stdint/stdlib, OpenSSL EVP or local SHA2 API (`sha2.h`).
- **Integration role:** Shared interface layer consumed by algorithm implementations (`ed25519-*`, PQ/hybrid code paths).
- **Risks:** ABI/format assumptions (e.g., Ed25519 secret key layout) must match all implementations; mismatched compile flags (`WITH_OPENSSL`) can change behavior/perf.
- **Study notes:** Confirm which translation units provide each declared symbol under each build mode.

## `sources/base-system/openssh-portable/defines.h`
- **Purpose:** Massive portability/compatibility header normalizing missing constants, types, macros, paths, and function quirks across Unix variants.
- **Important symbols/configuration:**
  - Fallbacks for socket/file constants, integer/time/types, byte-order helpers, control-message macros, path macros.
  - Compatibility feature switches from `configure` (`BROKEN_*`, `HAVE_*`, `USE_*`, auth/logging/sandbox-related macros).
  - Enables PQ hybrids only when compiler supports required C features:
    - `USE_SNTRUP761X25519`
    - `USE_MLKEM768X25519`
- **Dependencies:** Strongly depends on generated `config.h` macros and many system headers.
- **Integration role:** Included broadly; effectively defines the compile-time portability contract for the whole codebase.
- **Risks:** Macro collisions/redefinitions and subtle behavior changes across platforms; duplicated macro blocks (e.g. repeated `timespeccmp`) increase maintenance risk.
- **Study notes:** When debugging platform issues, inspect this file first after checking `config.h` values.

## `sources/base-system/openssh-portable/dh.c`
- **Purpose:** OpenSSL-backed Diffie-Hellman group handling: moduli parsing, group selection, public key validation, and fixed RFC MODP groups.
- **Important symbols/configuration:**
  - `choose_dh(min,want,max)`: parses moduli file, chooses random best-fit prime.
  - `parse_prime()`: strict checks on moduli fields (`MODULI_TYPE_SAFE`, test flags, size, generator).
  - `dh_pub_is_valid()`: bounds + low-Hamming-weight rejection.
  - `dh_gen_key()`: sets private exponent length with minimum security heuristics.
  - Fixed group constructors: group1/14/16/18; `dh_new_group_fallback()`.
- **Dependencies:** `WITH_OPENSSL`, OpenSSL BN/DH APIs, `dh.h` constants, logging, misc helpers (`strdelim`, `strtonum`), pathnames.
- **Integration role:** Used by DH key exchange methods, especially DH-GEX and fixed-group KEX fallback.
- **Risks:** Reliance on external moduli quality/availability; fallback behavior may alter negotiated security level; parser rejects malformed but accepted-by-others files.
- **Study notes:** Read alongside `moduli(5)` format and KEX method selection logic to understand negotiated group size flow.

## `sources/base-system/openssh-portable/dh.h`
- **Purpose:** Public interface/constants for DH support (OpenSSL-only).
- **Important symbols/configuration:**
  - `struct dhgroup` and API prototypes (`choose_dh`, `dh_gen_key`, group constructors).
  - Group bounds: `DH_GRP_MIN 2048`, `DH_GRP_MAX 8192`.
  - `MODULI_TYPE_*` and `MODULI_TESTS_*` constants matching moduli file semantics.
- **Dependencies:** OpenSSL types (`DH`, `BIGNUM`) via conditional `WITH_OPENSSL`.
- **Integration role:** Contract between KEX modules and `dh.c`.
- **Risks:** Constant mismatches with moduli files or KEX policy can cause negotiation failures.
- **Study notes:** Keep synchronized mental model with `parse_prime()` expectations in `dh.c`.

## `sources/base-system/openssh-portable/digest-libc.c`
- **Purpose:** Digest backend used when OpenSSL is disabled; wraps libc/OpenBSD-style MD/SHA APIs behind uniform `ssh_digest_*` interface.
- **Important symbols/configuration:**
  - `digests[SSH_DIGEST_MAX]` table indexed by algorithm ID.
  - Context API: `ssh_digest_start/update/final/free`, plus one-shot helpers.
  - Strict no-truncation rule in `ssh_digest_final`.
- **Dependencies:** `!WITH_OPENSSL`, local/system `sha1.h`/`sha2.h`, `digest.h`, `sshbuf`, `ssherr`.
- **Integration role:** Drop-in backend matching `digest-openssl.c` API so higher layers are backend-agnostic.
- **Risks:** Build portability depends on exact SHA header/API availability; MD5 entry exists and must be policy-controlled elsewhere.
- **Study notes:** Compare behavior parity vs OpenSSL backend (errors, sizes, truncation policy).

## `sources/base-system/openssh-portable/digest-openssl.c`
- **Purpose:** OpenSSL EVP digest backend implementing same `ssh_digest_*` API.
- **Important symbols/configuration:**
  - `digests[]` table maps SSH digest IDs to EVP constructors.
  - `ssh_digest_start()` uses `EVP_DigestInit_ex`; copy via `EVP_MD_CTX_copy_ex`.
  - Guard macros for missing EVP algorithms (`HAVE_EVP_SHA256/384/512`).
- **Dependencies:** `WITH_OPENSSL`, OpenSSL EVP, `openbsd-compat/openssl-compat.h`, `sshbuf`, `ssherr`.
- **Integration role:** Primary digest path in OpenSSL builds; interchangeable with libc backend via shared header.
- **Risks:** OpenSSL API/version behavior differences; partial algorithm availability can make IDs invalid at runtime.
- **Study notes:** Track error mapping (`SSH_ERR_LIBCRYPTO_ERROR` vs invalid argument) for callers expecting deterministic failure types.

## `sources/base-system/openssh-portable/digest.h`
- **Purpose:** Backend-independent digest API definition and algorithm IDs.
- **Important symbols/configuration:**
  - Algorithm enum-by-macro (`SSH_DIGEST_MD5`..`SSH_DIGEST_SHA512`, `SSH_DIGEST_MAX`).
  - Max output `SSH_DIGEST_MAX_LENGTH`.
  - Stateful and one-shot API declarations; bounded attributes for static analysis.
- **Dependencies:** `sshbuf` forward decl; compiler attribute support (or stubs in `defines.h`).
- **Integration role:** Shared contract implemented by both digest backends and consumed by key/DNS/auth code.
- **Risks:** Numeric algorithm IDs are ABI-like within tree; changing order breaks backend table assumptions.
- **Study notes:** Keep this file and backend `digests[]` tables in lockstep.

## `sources/base-system/openssh-portable/dispatch.c`
- **Purpose:** Packet dispatch loop for SSH protocol message handling.
- **Important symbols/configuration:**
  - `ssh_dispatch_init/range/set`: install handlers in `ssh->dispatch[]`.
  - `ssh_dispatch_run()`: blocking/nonblocking read loop, handler invocation, unknown-type disconnect.
  - `dispatch_protocol_error()` sends `SSH2_MSG_UNIMPLEMENTED`.
  - `dispatch_skip_packets` decrement path for temporary ignore behavior.
- **Dependencies:** packet layer (`ssh_packet_read_*`, `sshpkt_*`), `ssh2.h`, logging, error system.
- **Integration role:** Core event-routing mechanism for transport/auth/channel phases.
- **Risks:** Incorrect handler table setup can cause protocol disconnects; nonblocking mode semantics depend on caller loop discipline.
- **Study notes:** Follow call graph from state machines that rebind handlers between protocol phases.

## `sources/base-system/openssh-portable/dispatch.h`
- **Purpose:** Public interface for dispatch subsystem.
- **Important symbols/configuration:**
  - `DISPATCH_MAX 255`, mode enum (`DISPATCH_BLOCK`, `DISPATCH_NONBLOCK`).
  - `dispatch_fn` signature: `(type, seq, ssh*) -> int`.
  - API declarations for init/set/run/fatal wrapper.
- **Dependencies:** `sig_atomic_t`, `struct ssh`.
- **Integration role:** Shared header used by transport/auth/channel code to register protocol handlers.
- **Risks:** `DISPATCH_MAX` and packet type ranges must remain aligned with protocol constants.
- **Study notes:** Check handler return conventions (`0` continue, nonzero abort up-stack).

## `sources/base-system/openssh-portable/dns.c`
- **Purpose:** SSHFP DNS integration: verify host keys from DNS records and export SSHFP records.
- **Important symbols/configuration:**
  - `verify_host_key_dns()` sets bitflags: `DNS_VERIFY_FOUND/MATCH/SECURE/FAILED`.
  - `dns_read_key()` maps SSH key types + digest type to fingerprint bytes (`SHA1`/`SHA256`).
  - `dns_read_rdata()` parses SSHFP RDATA.
  - `export_dns_rr()` emits presentation or RFC3597 generic format.
- **Dependencies:** resolver API (`getrrsetbyname`, `freerrset`), `sshkey` fingerprint API, digest IDs, logging, memory helpers.
- **Integration role:** Optional trust-on-DNS path for host key verification and admin tooling output.
- **Risks:** DNSSEC validation signal (`RRSET_VALIDATED`) is advisory to caller policy; SHA1 support retained for compatibility; numeric hostname short-circuit can skip expected lookups.
- **Study notes:** Inspect caller policy handling of returned flags, especially mismatch semantics (`FAILED` clears `MATCH`).

## `sources/base-system/openssh-portable/dns.h`
- **Purpose:** DNS/SSHFP constants and API declarations.
- **Important symbols/configuration:**
  - SSHFP key/hash enums (RSA/DSA/ECDSA/ED25519; SHA1/SHA256).
  - DNS type/class constants (`SSHFP` type 44).
  - Verification result flags.
- **Dependencies:** `struct sockaddr`, `struct sshkey`, `FILE`.
- **Integration role:** Shared interface for DNS verification/export consumers.
- **Risks:** Limited hash enum (`SHA1`,`SHA256`) may require future extension for newer SSHFP digest assignments.
- **Study notes:** Keep enum values protocol-compatible (wire format significance).

## `sources/base-system/openssh-portable/ed25519-openssl.c`
- **Purpose:** OpenSSL-based implementation of SUPERCOP-style Ed25519 sign/verify/keygen API.
- **Important symbols/configuration:**
  - Compiled only with `OPENSSL_HAS_ED25519`.
  - Implements:
    - `crypto_sign_ed25519_keypair`
    - `crypto_sign_ed25519`
    - `crypto_sign_ed25519_open`
  - Preserves SUPERCOP-compatible data format: secret key = 32-byte seed + public key; signed message = signature || message.
- **Dependencies:** OpenSSL EVP raw key and sign/verify APIs, `crypto_api.h` sizes, logging helpers.
- **Integration role:** Backend replacement for internal Ed25519 implementation when OpenSSL provides native Ed25519.
- **Risks:** Strict format/length assumptions; misuse of caller-provided `*mlen` buffer size in verify path can fail unexpectedly; backend parity with non-OpenSSL implementation is security-critical.
- **Study notes:** Verify cross-backend test vectors for key format and signature wire compatibility.

