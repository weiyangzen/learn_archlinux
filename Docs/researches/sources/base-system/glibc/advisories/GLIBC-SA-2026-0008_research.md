# Research: sources/base-system/glibc/advisories/GLIBC-SA-2026-0008

Source group: `group-002206-1a93d086d0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2023-0001`
- **Purpose:** Records CVE-2023-25139 in `printf` thousands-grouping + width handling causing larger-than-expected output.
- **Important symbols/config:** `printf` family; format flags `<apostrophe>` (grouping) + minimum field width.
- **Dependencies:** Locale/grouping behavior and caller buffer-sizing assumptions.
- **Integration role:** Baseline memory-safety advisory for formatted output paths used broadly across libc consumers.
- **Risks:** Potential buffer overflow when callers compute tight bounds; high blast radius due to ubiquitous `printf`.
- **Study notes:** Track vulnerable introduction (`2.37`) and dual fix streams (`2.38` mainline + `2.37` backport).

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2023-0002`
- **Purpose:** CVE-2023-4527: `getaddrinfo` stack read overflow in `no-aaaa` mode.
- **Important symbols/config:** `/etc/resolv.conf` no-aaaa, `AF_UNSPEC`, TCP DNS response size `>2048`.
- **Dependencies:** NSS/DNS resolver path; resolver config and transport (TCP).
- **Integration role:** Documents resolver confidentiality/integrity issue in specific config path.
- **Risks:** Stack data disclosure to caller-facing address data or crash.
- **Study notes:** Fixes landed in `2.39` and multiple maintenance branches (`2.36`–`2.38`).

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2023-0003`
- **Purpose:** CVE-2023-4806: potential `getaddrinfo` use-after-free with partial NSS plugin callback implementations.
- **Important symbols/config:** `_gethostbyname2_r`, `_getcanonname_r` callback combination.
- **Dependencies:** NSS plugin API behavior, internal buffer resize logic.
- **Integration role:** Highlights compatibility risk at libc/NSS plugin contract boundary.
- **Risks:** Crash or arbitrary read/write due to stale pointer use.
- **Study notes:** No vulnerable commit listed; only fix commits across `2.34`–`2.39`.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2023-0004`
- **Purpose:** CVE-2023-4911 (“Looney Tunables” class): local priv-esc via tunables parsing overflow.
- **Important symbols/config:** Environment tunable pattern `NAME=NAME=VAL`; setuid context; `GLIBC_TUNABLES` machinery.
- **Dependencies:** Dynamic loader startup environment sanitization for privileged binaries.
- **Integration role:** Critical loader hardening advisory affecting privilege boundaries.
- **Risks:** Local privilege escalation from malformed env input in setuid programs.
- **Study notes:** Introduced in `2.34`; fixed in `2.39` and all maintained release branches.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2023-0005`
- **Purpose:** CVE-2023-5156: `getaddrinfo` DoS via memory leak introduced by prior CVE fix.
- **Important symbols/config:** `AF_INET6` + `AI_CANONNAME | AI_ALL | AI_V4MAPPED`.
- **Dependencies:** Resolver canonical-name handling and v4-mapped/v6 synthesis path.
- **Integration role:** Regression advisory linking fix-chain quality to operational stability.
- **Risks:** Repeated calls can leak memory and exhaust process resources.
- **Study notes:** Vulnerable commits are explicit backports from CVE-2023-4806 fixes; patched quickly across branches.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0001`
- **Purpose:** CVE-2023-6246: heap overflow in `__vsyslog_internal` with long `SYSLOG_HEADER` program names.
- **Important symbols/config:** `__vsyslog_internal`, dynamic sizing when initial formatting fails.
- **Dependencies:** `syslog` path formatting and allocator behavior.
- **Integration role:** Core logging-path memory safety advisory.
- **Risks:** Heap overflow in privileged/service code that logs attacker-influenced program names.
- **Study notes:** Vulnerable from `2.37` and earlier backported path (`2.36-16`); fixed through `2.39` and maintenance branches.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0002`
- **Purpose:** CVE-2023-6779: heap overflow due to negative `snprintf`/`vsnprintf` return handling in `__vsyslog_internal`.
- **Important symbols/config:** size calculations based on format return values; error case `-1`.
- **Dependencies:** libc stdio formatting semantics and error propagation.
- **Integration role:** Companion fix to syslog sizing robustness.
- **Risks:** Too-small allocation then overflow on subsequent write.
- **Study notes:** Same vulnerable introduction lineage as SA-2024-0001.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0003`
- **Purpose:** CVE-2023-6780: integer overflow in syslog internal size addition.
- **Important symbols/config:** unchecked integer addition in buffer-length computation.
- **Dependencies:** allocator size arithmetic and logging data lengths.
- **Integration role:** Third advisory in clustered syslog hardening set.
- **Risks:** Overflowed size yields under-allocation and potential memory corruption.
- **Study notes:** Fixed across `2.36`/`2.37`/`2.38`/`2.39`; same vulnerable baseline as other syslog advisories.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0004`
- **Purpose:** CVE-2024-2961: `iconv` ISO-2022-CN-EXT escape-sequence OOB write.
- **Important symbols/config:** SS2/SS3 designation paths; missing bounds checks; fixed escape bytes (`$+I`...`$*H`).
- **Dependencies:** `iconv` conversion to `ISO-2022-CN-EXT`, RFC 1922 state transitions.
- **Integration role:** Charset-conversion hardening for applications processing untrusted text.
- **Risks:** Up to 4-byte overflow in caller output buffer; crash or neighboring variable overwrite.
- **Study notes:** Very old vulnerable lineage (`2.1.93` era) with broad backport coverage to long-lived branches.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0005`
- **Purpose:** CVE-2024-33599: stack overflow in `nscd` netgroup fixed-size cache exhaustion path.
- **Important symbols/config:** `nscd` netgroup cache; fixed-size cache behavior.
- **Dependencies:** `nscd` daemon only (not general libc calls unless daemon enabled).
- **Integration role:** Service-level reliability/security advisory for name-service caching.
- **Risks:** Client requests can trigger stack-based overflow after cache pressure.
- **Study notes:** Introduced with cache addition in `2.15`; fixed across all maintained branches up to `2.40`.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0006`
- **Purpose:** CVE-2024-33600: `nscd` null deref after failing to cache not-found netgroup response.
- **Important symbols/config:** netgroup notfound insertion failure path.
- **Dependencies:** `nscd` cache mutation and error handling.
- **Integration role:** Follow-up daemon-hardening advisory in same subsystem cluster.
- **Risks:** Client-triggerable daemon/application crash (DoS).
- **Study notes:** Two fix commits per branch indicate multi-part backport sequence.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0007`
- **Purpose:** CVE-2024-33601: `nscd` netgroup cache can terminate daemon on OOM due to `xmalloc`/`xrealloc`.
- **Important symbols/config:** fatal alloc helpers in request-time paths.
- **Dependencies:** daemon memory pressure and client request patterns.
- **Integration role:** Availability-focused hardening for cache operations.
- **Risks:** DoS via memory exhaustion causing daemon exit.
- **Study notes:** Distinguishes startup-only `xmalloc` uses (non-issue) vs runtime client-triggered uses (issue).

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2024-0008`
- **Purpose:** CVE-2024-33602: `nscd` netgroup cache wrongly assumes NSS callback strings are in-buffer.
- **Important symbols/config:** NSS callback ownership/placement contract; resize logic assumptions.
- **Dependencies:** Third-party NSS module behavior and netgroup cache internals.
- **Integration role:** API-contract correctness advisory at NSS boundary.
- **Risks:** Memory corruption when callback returns external pointers.
- **Study notes:** Shares exact fix lineage with SA-2024-0007, suggesting bundled remediation.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2025-0001`
- **Purpose:** CVE-2025-0395: `assert()` failure-message allocation underestimation can overflow.
- **Important symbols/config:** assertion message includes program name/function/assert string; page-size alignment edge case.
- **Dependencies:** crash-path diagnostics and setuid/local execution context.
- **Integration role:** Hardens failure-reporting path, relevant for core-dump/debug flows.
- **Risks:** Local exploitation possible if attacker controls program name and can trigger assert in privileged binary.
- **Study notes:** Very long affected span (`2.13` onward); large matrix of paired backports.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2025-0002`
- **Purpose:** CVE-2025-4802: static setuid `dlopen` may incorrectly consult `LD_LIBRARY_PATH`.
- **Important symbols/config:** static linking + setuid + `dlopen` (explicit or indirect via locale/NSS).
- **Dependencies:** dynamic loader policy for privileged execution.
- **Integration role:** Privilege-boundary integrity advisory for unusual but high-impact deployment pattern.
- **Risks:** Local arbitrary library code execution if vulnerable static setuid binaries exist.
- **Study notes:** Introduced in `2.27`; fixed in `2.39` and backported to `2.34`+ branches.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2025-0003`
- **Purpose:** CVE-2025-5702: Power10 `strcmp` ABI violation (nonvolatile vector regs not preserved).
- **Important symbols/config:** `sysdeps/powerpc/powerpc64/le/power10/strcmp.S`; registers `v20`-`v31`; tunable workaround `glibc.cpu.hwcaps=-arch_3_1`.
- **Dependencies:** Power10 hardware, OpenPower psABI, optimized string routines.
- **Integration role:** Architecture-specific correctness/security note.
- **Risks:** Data leakage across contexts and logic corruption from register clobber.
- **Study notes:** Public date (2025-06-04) is after assistant’s current date context in prompt history, but file content is treated as source-of-truth artifact here.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2025-0004`
- **Purpose:** CVE-2025-5745: same class as prior advisory but in Power10 `strncmp`.
- **Important symbols/config:** `sysdeps/.../power10/strncmp.S`; nonvolatile vector preservation in aligned loop.
- **Dependencies:** Same as SA-2025-0003.
- **Integration role:** Completes fix coverage for related optimized comparator path.
- **Risks:** Same leakage/logic-risk profile, architecture-limited.
- **Study notes:** Vulnerability starts at `2.40` (later than `strcmp` issue), suggesting independent code path introduction.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2025-0005`
- **Purpose:** CVE-2025-8058: `regcomp` double-free after allocation failure.
- **Important symbols/config:** regex compiler error unwinding; malloc failure handling.
- **Dependencies:** allocator behavior, fault-injection/interposed malloc setups.
- **Integration role:** Core POSIX regex safety under low-memory/failure paths.
- **Risks:** Double-free may permit heap metadata corruption or controlled manipulation.
- **Study notes:** Broad impact (`2.4` to `2.41`), single listed upstream fix commit (`2.42`).

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0001`
- **Purpose:** CVE-2026-0861: integer overflow in `memalign` family with huge alignment values.
- **Important symbols/config:** `memalign`, `posix_memalign`, `aligned_alloc`; extreme alignment ranges near `1<<63`.
- **Dependencies:** caller-controlled size/alignment validation before allocator entry.
- **Integration role:** Allocator arithmetic hardening against pathological inputs.
- **Risks:** Heap corruption if both arguments are attacker-controlled and near overflow boundaries.
- **Study notes:** Exploitability constrained by unusual input ranges; extensive backports through `2.42`.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0002`
- **Purpose:** CVE-2026-0915: `getnetbyaddr(_r)` may leak stack bytes in DNS query for `net==0`.
- **Important symbols/config:** `_nss_dns_getnetbyaddr_r`, `nsswitch.conf` DNS backend for networks.
- **Dependencies:** NSS DNS backend and network visibility to observe leaked query bytes.
- **Integration role:** Confidentiality issue in legacy network-database lookup APIs.
- **Risks:** Limited stack data disclosure to DNS resolver path; potential ASLR info aid.
- **Study notes:** Long-lived bug (`1.92` lineage); fixed across many maintenance branches.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0003`
- **Purpose:** CVE-2025-15281: `wordexp` with `WRDE_REUSE|WRDE_APPEND` can expose uninitialized pointers.
- **Important symbols/config:** `we_wordc`, `we_wordv`, `wordfree`, flags `WRDE_REUSE` and `WRDE_APPEND`.
- **Dependencies:** caller flag combinations and memory reallocation behavior.
- **Integration role:** API correctness and robustness for shell-like expansion interface.
- **Risks:** Invalid pointer dereference or abort during `wordfree`; process crash.
- **Study notes:** Advisory states feature combination “never worked correctly,” implying low real-world usage but broad version span.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0004`
- **Purpose:** CVE-2026-3904: `nscd` client crash on x86_64 under high load due to concurrent-modification `memcmp`.
- **Important symbols/config:** nscd client cache comparison path; optimized x86_64 `memcmp` intro in `2.36` and backport to `2.35`.
- **Dependencies:** undefined behavior from concurrent mutation + architecture-specific optimization behavior.
- **Integration role:** Cross-component advisory linking client cache logic and low-level optimized routine semantics.
- **Risks:** Application crash via nscd client path under contention.
- **Study notes:** Includes distro guidance about cherry-picked SSE2/memcmp optimizations.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0005`
- **Purpose:** CVE-2026-4437: `gethostbyaddr(_r)` can mis-handle DNS sections and treat non-answer data as answer.
- **Important symbols/config:** `getanswer_ptr`; skipped-record handling and section transitions.
- **Dependencies:** NSS DNS backend, crafted/malicious DNS responses.
- **Integration role:** Resolver semantic-correctness advisory affecting reverse-DNS trust flows.
- **Risks:** Wrong hostname returned; potential analyst/IDS confusion and obfuscation.
- **Study notes:** Affects `2.34`–`2.43`; fix commits listed for `2.43-16` and `2.44`.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0006`
- **Purpose:** CVE-2026-4438: `gethostbyaddr(_r)` may accept invalid hostnames (including shell metacharacters).
- **Important symbols/config:** same `getanswer_ptr` parser path; DNS hostname validation.
- **Dependencies:** downstream application safety when embedding returned hostnames in shell commands.
- **Integration role:** Input-validation advisory with potential command-injection implications in unsafe consumers.
- **Risks:** Shell injection in applications that pass hostname to shell unescaped; requires malicious DNS path.
- **Study notes:** Same vulnerable commit set as SA-2026-0005; likely coordinated parser hardening.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0007`
- **Purpose:** CVE-2026-4046: `iconv` assertion crash with IBM1390/IBM1399 input.
- **Important symbols/config:** source charsets `IBM1390`/`IBM1399`; assertion-triggering conversion path.
- **Dependencies:** charset availability and untrusted input reaching conversion.
- **Integration role:** Availability/security note for rarely used legacy encoding support.
- **Risks:** Remote or local crash if attacker controls conversion input.
- **Study notes:** Mitigation explicitly given: remove unused charsets; fix listed only in `2.44`.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0008`
- **Purpose:** Rejection notice for CVE-2026-5358 (`nis_local_principal` overflow claim).
- **Important symbols/config:** NIS+ API/status; `NIS_COLD_START` trust constraint.
- **Dependencies:** historical/provisional NIS+ implementation availability.
- **Integration role:** Documents why a reported issue is not treated as a security boundary crossing.
- **Risks:** Security impact deemed none under stated trust model; still a normal bug candidate.
- **Study notes:** `Rejected-Date: 2026-04-33` appears invalid calendar date and should be treated as data-quality anomaly to verify.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0009`
- **Purpose:** CVE-2026-5450: `%mc` scanf width-growth off-by-one heap overflow.
- **Important symbols/config:** `scanf` family, `__vfscanf_internal`, explicit width `>1024` with `%[width]mc`.
- **Dependencies:** user-controlled format/use pattern and allocator chunk rounding details.
- **Integration role:** Heap-safety advisory in less-common but standards-supported input path.
- **Risks:** Controlled single-byte overwrite past heap buffer.
- **Study notes:** Vulnerable commit provided (`2.7`); no fix commit listed in this snapshot (likely pending or absent in captured state).

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0010`
- **Purpose:** CVE-2026-5928: `ungetwc` may under-read buffer due to wrong pointer usage in wide-stream pushback.
- **Important symbols/config:** `_IO_wdefault_pbackfail`, `fp->_IO_read_ptr` vs `fp->_wide_data->_IO_read_ptr`.
- **Dependencies:** specific stateful stream setup and overlapping single-byte/multibyte encodings.
- **Integration role:** libio correctness/security issue in wide-char I/O path.
- **Risks:** Crash (NULL/uninit pointer) or disclosure from heap neighbor under-read.
- **Study notes:** Not possible with standard Unicode charsets per advisory; no fix commit listed here.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0011`
- **Purpose:** CVE-2026-5435: deprecated DNS debug printers can overflow caller buffer in TSIG path.
- **Important symbols/config:** `ns_printrrf`, `ns_printrr`, `fp_nquery`, internal `ns_sprintrrf` and unchecked `sprintf`.
- **Dependencies:** Application use of deprecated debugging APIs, caller-provided buffer sizing.
- **Integration role:** Niche but important legacy API hazard documentation.
- **Risks:** Up to 6-byte OOB write; possible assertion abort afterward.
- **Study notes:** Advisory stresses these are not resolver execution-path APIs and are deprecated since `2.34`.

### FILE: `sources/base-system/glibc/advisories/GLIBC-SA-2026-0012`
- **Purpose:** CVE-2026-6238: deprecated DNS debug printers may overread with malformed RDATA.
- **Important symbols/config:** same functions as SA-2026-0011; record types LOC/CERT/TKEY/TSIG.
- **Dependencies:** Crafted/corrupted DNS response data presented to debug-print APIs.
- **Integration role:** Complements prior advisory with input-validation failure class.
- **Risks:** Crash or uninitialized memory read.
- **Study notes:** Again limited to deprecated debug interfaces, not normal resolver path.

### FILE: `sources/base-system/glibc/advisories/README`
- **Purpose:** Defines advisory file format, required tags, lifecycle for add/update/reject, and NEWS extraction flow.
- **Important symbols/config:** tags `CVE-Id`, `Public-Date`, `Rejected-Date`, `Vulnerable-Commit`, `Fix-Commit`, `Reported-By`; script `scripts/process-advisories.sh`.
- **Dependencies:** glibc git history, branch backport process, release-version derivation from `git describe`.
- **Integration role:** Source-of-truth schema for machine-parsable security metadata in this directory.
- **Risks:** Process typo risk (`msater` typo in text), possible metadata drift if step-2 backport commit updates are missed.
- **Study notes:** Clarifies that `advisories/` exists on master only, so text and code fixes should be separate commits to simplify backports.

