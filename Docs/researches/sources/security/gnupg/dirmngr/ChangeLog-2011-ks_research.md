# Research: sources/security/gnupg/dirmngr/ChangeLog-2011-ks

Source group: `group-026437-f0347d2fd1cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnupg/dirmngr/ChangeLog-2011`
- **Purpose:** Historical maintenance log for dirmngr source up to 2011-12-01; captures architectural evolution (CRL/OCSP, LDAP wrappers, Assuan API updates, Windows portability, keyserver integration).
- **Important symbols/configuration surfaced:** frequent references to command handlers (`cmd_lookup`, `cmd_checkocsp`, `cmd_keyserver`), cache and validation paths (`certcache`, `crlcache`, `validate_cert_chain`), build knobs (`USE_LDAPWRAPPER`, `HAVE_W32_SYSTEM`, `MAINTAINER_MODE`), and new modules (`ks-engine-*`, `ldap-wrapper.*`).
- **Dependencies implied:** `libassuan`, `libgcrypt`, `libksba`, LDAP libs, estream/common GnuPG shared code.
- **Integration role:** Acts as migration/context map for why modules exist and how key interfaces changed (especially dirmngr becoming integrated with broader GnuPG infrastructure).
- **Risks:** Not authoritative after 2011-12-01 (explicitly replaced by Git commit logs); behavior conclusions must be validated against current code.
- **Study notes:** Useful for tracing origin of specific subsystems (keyserver engines, LDAP wrapper split, Windows adaptations) and bug-fix rationale (e.g., null handling, timeout semantics, cache correctness).

### FILE: `sources/security/gnupg/dirmngr/ChangeLog-2011-ks`
- **Purpose:** Preserved history for former `keyserver/` helper programs (`gpgkeys_*`) retained for feature lineage.
- **Important symbols/configuration surfaced:** `gpgkeys_hkp.c`, `gpgkeys_ldap.c`, `gpgkeys_curl.c`, `curl-shim.*`, `ksutil.*`; options like TLS/SSL, proxy, SRV, search modes, protocol/version reporting.
- **Dependencies implied:** optional `libcurl` vs fake curl shim, LDAP stack, platform portability layers.
- **Integration role:** Explains historical behaviors that influenced modern dirmngr keyserver engines (HKP/HKPS semantics, query formatting, option parsing conventions).
- **Risks:** Legacy helper-focused; some details are obsolete for current in-process keyserver engines.
- **Study notes:** Good reference when matching old GnuPG keyserver protocol quirks or interpreting inherited option names/search behavior.

### FILE: `sources/security/gnupg/dirmngr/Makefile.am`
- **Purpose:** Automake build definition for dirmngr binaries, optional components, and tests.
- **Important symbols/configuration:** `USE_LDAP`, `USE_LIBDNS`, `HAVE_W32_SYSTEM`, `MAINTAINER_MODE`, `DISABLE_TESTS`; targets `dirmngr`, `dirmngr-client`, optional `dirmngr_ldap`; source aggregation for key modules (`ks-engine-*`, `http-*`, `ldap-*`, cache/validate code).
- **Dependencies:** compile/link flags and libs for `libgcrypt`, `libassuan`, `ksba`, `npth`, `ntbtls`, `gnutls`, LDAP (`LDAPLIBS`, `LBER_LIBS`), DNS libs, Windows net/security libs.
- **Integration role:** Central switchboard that decides which transport/certificate/keyserver capabilities are compiled and which tests are run.
- **Risks:** Feature skew from conditional builds (e.g., LDAP/DNS disabled paths), platform-specific link fragility, maintainer-only tests hiding regressions in normal CI.
- **Study notes:** Start here to understand module boundaries and what code is compiled under each feature flag.

### FILE: `sources/security/gnupg/dirmngr/OAUTHORS`
- **Purpose:** Archived authorship/provenance metadata from standalone dirmngr era.
- **Important symbols/configuration:** identifies maintainers, bug-report channels, and license distinctions (GPL code vs tinycdb public-domain portions).
- **Dependencies/integration role:** provenance anchor for reused components (`src/cdb.h`/`src/cdblib.c` from tinycdb).
- **Risks:** Historical contact/license notes may be stale relative to current project governance.
- **Study notes:** Useful for attribution and license-audit context around embedded tinycdb code.

### FILE: `sources/security/gnupg/dirmngr/ONEWS`
- **Purpose:** Archived release notes for old standalone dirmngr versions.
- **Important symbols/configuration surfaced:** functional milestones (`--url`, `--local`, `--cache-only`, `--daemon`, OCSP signer/time controls, proxy/disable-* switches, Windows port status).
- **Dependencies implied:** key shifts to newer `libassuan`/`libgcrypt`, external wrappers, HTTP/LDAP paths.
- **Integration role:** High-level changelog summarizing user-visible behavior shifts that correspond to deeper code paths.
- **Risks:** Includes unreleased entries and legacy version framing; not a substitute for current release notes.
- **Study notes:** Best quick map from feature names/options to approximate introduction timeframe.

### FILE: `sources/security/gnupg/dirmngr/cdb.h`
- **Purpose:** Public interface for embedded tinycdb constant-database reader/writer.
- **Important symbols/configuration:** `struct cdb`, `struct cdb_find`, `struct cdb_make`; APIs `cdb_init/free/read/find/findinit/findnext`, `cdb_make_*`; put modes `CDB_PUT_ADD/REPLACE/INSERT/WARN`; Windows mapping field `cdb_mapping`.
- **Dependencies:** low-level file descriptor and mmap/Win32 mapping model; 32-bit `cdbi_t` assumptions.
- **Integration role:** Provides persistent key/value storage primitive used by dirmngr cache-related code paths.
- **Risks:** legacy API style, manual memory/file lifecycle, 32-bit size constraints, portability edge cases.
- **Study notes:** Understand `find` vs `findnext` semantics and ownership expectations before touching callers.

### FILE: `sources/security/gnupg/dirmngr/cdblib.c`
- **Purpose:** Full tinycdb implementation merged into one source for dirmngr.
- **Important symbols/configuration:** core hash/packing (`cdb_hash`, `cdb_pack`, `cdb_unpack`), lookup (`cdb_find`, `cdb_findnext`), builder (`cdb_make_add/put/finish`), internal helpers (`make_find`, `make_write`, `ewrite`), Win32 mapping path.
- **Dependencies:** POSIX/Win32 syscalls (`mmap`/`MapViewOfFile`, `read/write/lseek`), `dirmngr-err.h` for errno mapping.
- **Integration role:** Implements on-disk constant DB format used by dirmngr cache/index persistence workflows.
- **Risks:** Older C style and manual bounds/error handling; correctness depends on careful file-size checks and integer-overflow guards; potential maintenance burden on platform-specific code.
- **Study notes:** The file’s top comment documents CDB format and lookup algorithm clearly; use it as the canonical mental model when debugging corruption/read failures.

### FILE: `sources/security/gnupg/dirmngr/certcache.c`
- **Purpose:** Runtime and permanent X.509 certificate cache management for dirmngr.
- **Important symbols/configuration:**  
  `MAX_NONPERM_CACHED_CERTS`, `enum pattern_class`, `struct cert_item_s`, global cache buckets `cert_cache[256]`, lock `npth_rwlock_t cert_cache_lock`; APIs `cert_cache_init/deinit`, `cache_cert`, `get_cert_*`, `find_cert_*`, `is_trusted_cert`, `read_certlist_from_stream`.
- **Dependencies:** `ksba` certificate parsing, `libgcrypt` SHA-1 digesting, `npth` locks, filesystem/estream I/O, HTTP CA registration (`http_register_cfg_ca`), fetch pipeline (`ca_cert_fetch`, `fetch_next_ksba_cert`), Windows cert store APIs.
- **Integration role:** Core trust and retrieval hub between local stores, system stores, caller-provided certs, and external fetch backends (LDAP/HTTP via crlfetch paths).
- **Risks:** SHA-1 fingerprint keying (legacy but pervasive), O(n) scans for DN/SN queries, cache eviction heuristic is coarse, mixed trust-class semantics require careful caller usage, complex multi-source fetch fallback logic.
- **Study notes:**  
  Pattern handling is intentionally limited for X.509 (`get_certs_bypattern` rejects many OpenPGP-like forms).  
  `find_issuing_cert` prioritizes AKI/SKI-based resolution before simple subject fallback.  
  Locking is explicit and mandatory around global cache access.

### FILE: `sources/security/gnupg/dirmngr/certcache.h`
- **Purpose:** Public interface for certificate cache and lookup services used across dirmngr modules.
- **Important symbols/configuration:** trust class flags (`CERTTRUST_CLASS_SYSTEM`, `CONFIG`, `HKP`, `HKPSPOOL`), cache lifecycle APIs, lookup APIs, issuer-finding API, `certlist_t` structure and PEM list reader/releaser.
- **Dependencies:** shared dirmngr types (`ctrl_t`, `strlist_t`, `ksba_cert_t`, `gpg_error_t`, `estream_t`).
- **Integration role:** Contract boundary between validation/CRL/OCSP/server logic and cache subsystem implementation.
- **Risks:** Header comments/reference style are partly legacy; incorrect trustclass mask usage can cause subtle trust decisions.
- **Study notes:** Use this header to map external call graph into `certcache.c`; trust-class bitmask semantics are central for policy-sensitive paths.

