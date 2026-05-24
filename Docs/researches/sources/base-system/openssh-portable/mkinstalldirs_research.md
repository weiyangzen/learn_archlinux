# Research: sources/base-system/openssh-portable/mkinstalldirs

Source group: `group-004261-bd6d3b046d48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/loginrec.c`

- **Purpose:** Cross-platform login accounting backend for OpenSSH (`utmp/utmpx/wtmp/wtmpx/lastlog`, optional `wtmpdb`, failed-login `btmp`).
- **Important symbols/config:**
  - Public flow: `login_login()` / `login_logout()` -> `login_write()`.
  - Lastlog flow: `login_get_lastlog[_time]()` -> `getlast_entry()`.
  - Heavy compile-time switches: `USE_LOGIN`, `USE_UTMP`, `USE_WTMP`, `USE_UTMPX`, `USE_WTMPX`, `USE_LASTLOG`, `USE_WTMPDB`, `USE_BTMP`, `DISABLE_*`, structure-field feature macros.
  - `struct logininfo` shaping and line helpers: `line_fullname/stripname/abbrevname`.
- **Dependencies:** libc account DB (`getpw*`), system login DB APIs (`pututline`, `pututxline`, `logout`, `logwtmp`, etc.), OpenSSH helpers (`atomicio`, logging, audit hooks, optional custom auth hook).
- **Integration role:** Central portability layer used by higher-level auth/session code (`login.c`) to keep platform-specific record updates out of core session logic.
- **Risks/quirks:**
  - Behavior is macro-fragmented; correctness depends strongly on configure results.
  - Some direct-write paths are marked as needing testing (`utmp_write_direct`, `utmpx_write_direct` not implemented).
  - `login_write()` returns `0` even when sub-writers fail (mostly fire-and-log), so caller success semantics are weak.
  - Root-check exception for Cygwin and many platform-specific assumptions in file formats.
- **Study notes:** Trace one target platform’s configure defines first; then follow only enabled code paths. Focus on `construct_utmp*` field mapping and reverse-scan logic in `wtmp*_get_entry()`.

---

## FILE: `sources/base-system/openssh-portable/loginrec.h`

- **Purpose:** API/ABI contract for portable login recording and lastlog retrieval.
- **Important symbols/config:**
  - `struct logininfo` (PID/UID/line/user/host/time/network addr; optional `wtmpdb_id`).
  - Type constants: `LTYPE_FAILED`, `LTYPE_LOGIN`, `LTYPE_LOGOUT`.
  - Long fixed field sizes (`LINFO_NAMESIZE=512`, etc.).
  - Public APIs: alloc/init/write/get-lastlog/address setters and line-format helpers.
- **Dependencies:** System socket types + OpenSSH build macros (`USE_WTMPDB`, `LOGIN_NEEDS_UTMPX`).
- **Integration role:** Shared interface between auth/session code and `loginrec.c`.
- **Risks:** Large fixed buffers reduce overflow risk but can mask truncation issues; consumers must honor helper APIs to keep platform expectations consistent.
- **Study notes:** Pair with `loginrec.c` to understand which fields are meaningful for each backend.

---

## FILE: `sources/base-system/openssh-portable/logintest.c`

- **Purpose:** Manual test driver for loginrec APIs and compile-time backend selection.
- **Important symbols/config:**
  - `testAPI()` does login/logout, checks `lastlog`, prints `who/last` output.
  - `showOptions()` reveals enabled `USE_*` paths.
  - Flags: `-i` (options only), `-v` (verbose struct/linename output).
- **Dependencies:** Must run as root for real record writes; shells out via `system()` to `who/last`.
- **Integration role:** Developer diagnostic tool (not default build target).
- **Risks:** Uses real system accounting files; can perturb host login records if run carelessly.
- **Study notes:** Useful first step when porting: confirms active macros and basic backend behavior.

---

## FILE: `sources/base-system/openssh-portable/mac.c`

- **Purpose:** SSH packet MAC algorithm registry/initialization/compute/verify/cleanup.
- **Important symbols/config:**
  - `macs[]` registry includes HMAC-SHA1/SHA2/MD5, UMAC-64/128, and `*-etm@openssh.com`.
  - Core APIs: `mac_alg_list`, `mac_setup`, `mac_init`, `mac_compute`, `mac_check`, `mac_clear`, `mac_valid`.
  - Internal type tags: `SSH_DIGEST`, `SSH_UMAC`, `SSH_UMAC128`; `etm` flag controls encrypt-then-MAC semantics.
- **Dependencies:** OpenSSH digest/hmac/umac wrappers, constant-time compare (`timingsafe_bcmp`), misc encoding helpers (`put_u32`, `put_u64`).
- **Integration role:** Transport-layer integrity primitive selection and per-packet MAC processing.
- **Risks:**
  - Legacy algorithms (MD5/SHA1) remain for compatibility; policy must filter them elsewhere.
  - Static scratch union in `mac_compute` is not thread-safe if shared context is misused.
- **Study notes:** Follow negotiation path where chosen algorithm name reaches `mac_setup()` and key assignment.

---

## FILE: `sources/base-system/openssh-portable/mac.h`

- **Purpose:** Public MAC state struct and function declarations.
- **Important symbols/config:** `struct sshmac` fields (`name`, `enabled`, `mac_len`, `key`, `type`, `etm`, context pointers).
- **Dependencies:** Forward dependencies on HMAC/UMAC context types.
- **Integration role:** Shared contract between KEX/packet code and `mac.c`.
- **Risks:** Caller lifecycle discipline is required (`mac_setup` -> set key -> `mac_init` -> compute/check -> `mac_clear`).
- **Study notes:** Keep this side-by-side with packet code to see ownership of `key` and context reset behavior.

---

## FILE: `sources/base-system/openssh-portable/match.c`

- **Purpose:** Pattern and list matching primitives used across config/auth/algorithm selection.
- **Important symbols/config:**
  - Wildcards: `match_pattern`, `match_pattern_list` with negation `!`.
  - Host/user helpers: `match_hostname`, `match_host_and_ip`, `match_user`.
  - Proposal negotiation/filtering: `match_list`, `match_filter_denylist`, `match_filter_allowlist`.
- **Dependencies:** `addr_match_list` (addrmatch.c), misc helpers (`lowercase`), allocation wrappers.
- **Integration role:** Core matching engine for directives like user/host patterns and comma-separated algorithm lists.
- **Risks:** Recursive wildcard matching can be expensive on adversarial patterns/strings; fixed subpattern buffer (`sub[1024]`) truncation becomes hard fail.
- **Study notes:** Distinguish return conventions (`-1/0/1`) carefully; they are not uniform across all match helpers.

---

## FILE: `sources/base-system/openssh-portable/match.h`

- **Purpose:** Declarations for pattern matching APIs plus address-match hooks.
- **Important symbols/config:** Exposes all high-level match and filter functions.
- **Dependencies:** Relies on addrmatch implementations elsewhere.
- **Integration role:** Header boundary used by config parsing, auth checks, and algorithm proposal logic.
- **Risks:** Caller must honor each function’s distinct return semantics.
- **Study notes:** Good map of matching surface area; then inspect call sites for interpretation.

---

## FILE: `sources/base-system/openssh-portable/mdoc2man.awk`

- **Purpose:** AWK converter from `mdoc` macros to `man` output for build/docs portability.
- **Important symbols/config:**
  - Stateful parser flags (`literal`, `synopsis`, `reference`, `optlist`, `nospace`, `ext`...).
  - Handles many common macros (`Sh`, `Nm`, `Fl`, `Ar`, `Bl/It/El`, references `Rs/Re`, etc.).
- **Dependencies:** POSIX awk/sed-like macro handling assumptions; no OpenSSH runtime deps.
- **Integration role:** Documentation toolchain compatibility layer.
- **Risks:** Macro coverage is partial and heuristic; unusual/complex mdoc constructs may render incorrectly.
- **Study notes:** Treat as pragmatic translator, not full mdoc parser.

---

## FILE: `sources/base-system/openssh-portable/misc-agent.c`

- **Purpose:** Shared agent-listener utilities (`ssh-agent` and sshd forwarding): socket creation, naming, stale cleanup.
- **Important symbols/config:**
  - Host-bound naming: `agent_hostname_hash()`/`hostname_hash()` using SHA-512 -> presentation charset.
  - Listener creation: `agent_listener()` with randomized `...XXXXXXXXXX` template and strict umask.
  - Cleanup: `agent_cleanup_stale()` scans socket dir, age-gates (>1h), optional host-hash filter, probes liveness via nonblocking connect.
- **Dependencies:** `misc.c` (`set_nonblock`), digest API, path constants (`_PATH_SSH_*`), Unix socket/syscalls.
- **Integration role:** Provides safe per-user socket directory behavior and cleanup logic for agent endpoints.
- **Risks:** Staleness detection relies on connect failure semantics; race conditions are possible during concurrent startup/cleanup.
- **Study notes:** Important for understanding agent socket path format and garbage collection in long-lived user homes.

---

## FILE: `sources/base-system/openssh-portable/misc.c`

- **Purpose:** Large utility module for string parsing, sockets, timing, argument/env handling, subprocess launching, path safety, and misc helpers.
- **Important symbols/config (major clusters):**
  - String/token helpers: `chop`, `rtrim`, `strdelim*`, `argv_split/assemble`.
  - Network/socket: `set_nonblock`, `set_nodelay`, `timeout_connect`, `unix_listener`, TOS/rdomain helpers.
  - Parsing: host/user/path parsers, URI parser, duration/time parsing (`convtime_double`, `parse_absolute_time`).
  - Expansion: `%` and `${ENV}` expansion machinery.
  - Security/process: `safe_path[_fd]`, `subprocess`, stdfd sanitizers.
  - Timing framework: monotime + poll timeout helpers (`ptimeout_*`), bandwidth limiter.
  - Binary helpers: endian get/put, `tohex`.
- **Dependencies:** Broad libc/syscall surface + OpenSSH core (`sshbuf`, logging, xmalloc, platform hooks).
- **Integration role:** Foundational shared library used by many client/server components.
- **Risks:**
  - Very high fan-in: regressions here are cross-cutting.
  - `subprocess()` has many security-sensitive branches (env scrubbing, privilege drop, path safety).
  - Parsing helpers have nuanced return codes and permissive edge cases (compatibility vs strictness tradeoffs).
- **Study notes:** Read by feature area, not top-to-bottom; map callers for `subprocess`, parsing, and timeout functions first.

---

## FILE: `sources/base-system/openssh-portable/misc.h`

- **Purpose:** Declarations, constants, and small structs for `misc.c` + agent helpers.
- **Important symbols/config:**
  - Forwarding structs/constants (`Forward`, `ForwardOptions`, `FWD_PERMIT_ANY_*`).
  - Subprocess flags (`SSH_SUBPROCESS_*`), tun constants, timeout APIs.
  - Utility API surface for parsing/expansion/safety/signal helpers.
- **Dependencies:** System types and many OpenSSH-wide consumers.
- **Integration role:** Central utility header included across client/server code.
- **Risks:** API breadth encourages tight coupling; includes duplicate `convtime_double` declaration (harmless but noisy).
- **Study notes:** Use as index for misc functionality; then jump to implementation areas in `misc.c`.

---

## FILE: `sources/base-system/openssh-portable/mkinstalldirs`

- **Purpose:** Portable shell helper to create directory hierarchies during install.
- **Important symbols/config:** Iterates each path component, `mkdir` if missing, tracks `errstatus`.
- **Dependencies:** POSIX shell + `sed` + `mkdir`.
- **Integration role:** Build/install compatibility script (legacy autotools-style environments).
- **Risks:** Prints commands and uses simple path splitting; not robust for exotic path edge cases.
- **Study notes:** Historical utility; modern builds may rely less on it.

---

## FILE: `sources/base-system/openssh-portable/mlkem768.sh`

- **Purpose:** Regenerate OpenSSH-local `libcrux_mlkem768_sha3.h` from pinned `libcrux` sources and verify via compile/run smoke test.
- **Important symbols/config:**
  - Pins upstream revision (`WANT_LIBCRUX_REVISION="core-models-v0.0.4"`).
  - Extracts/rewrites selected generated headers, injects local compatibility macros/helpers.
  - Builds/runs `libcrux_mlkem768_sha3_check` then appends PRNG-length defines discovered via grep/sed.
- **Dependencies:** `git`, `cc`, shell tools (`sed`, `perl`, `grep`), network access for clone/fetch.
- **Integration role:** Supply-chain/update script for post-quantum ML-KEM C header integration.
- **Risks:**
  - Performs `git reset --hard` inside `libcrux` clone.
  - Fragile text rewrites/regex extraction may break on upstream layout changes.
- **Study notes:** Treat generated header as derived artifact; this script is the authoritative regeneration path.

---

## FILE: `sources/base-system/openssh-portable/moduli.5`

- **Purpose:** Manpage documenting `/etc/moduli` format and DH group-exchange modulus lifecycle.
- **Important symbols/config:**
  - 7 fields: timestamp, type, tests bitmask, trials, size, generator, modulus.
  - Workflow: `ssh-keygen -M generate` then `ssh-keygen -M screen`.
  - Types and test flags semantics (safe prime vs Sophie Germain, sieve vs Miller-Rabin).
- **Dependencies:** References `sshd(8)`, `ssh-keygen(1)`, RFC 4419 context.
- **Integration role:** Operator-facing spec for moduli file consumed by server DH-GEX.
- **Risks:** Operational misuse (unscreened moduli) weakens cryptographic assurance.
- **Study notes:** Use alongside `moduli.c` to map internal constants to documented fields.

---

## FILE: `sources/base-system/openssh-portable/moduli.c`

- **Purpose:** Implements two-stage DH moduli pipeline (candidate generation + primality screening) when built with OpenSSL.
- **Important symbols/config:**
  - Compiled under `#ifdef WITH_OPENSSL`.
  - Candidate generation: sieve machinery (`TinySieve/SmallSieve/LargeSieve`, bit macros, `gen_candidates()`).
  - Screening: `prime_test()` using `BN_is_prime_ex`, generator inference, checkpointing/progress reporting.
  - Output formatter: `qfileout()` writes moduli records.
- **Dependencies:** OpenSSL BIGNUM/DH, OpenSSH logging/misc helpers, file IO.
- **Integration role:** Backend for `ssh-keygen -M generate/-M screen` style modulus production.
- **Risks:**
  - Performance/memory intensive and math-heavy; subtle correctness bugs would be high impact.
  - Parser for input lines is intentionally “fragile” and expects strict format.
  - Uses deprecated OpenSSL primality API naming (`BN_is_prime_ex`) but still functional in compatibility builds.
- **Study notes:** Separate mental model into sieve stage vs primality stage; verify constants/bit indexing carefully before modifying.

