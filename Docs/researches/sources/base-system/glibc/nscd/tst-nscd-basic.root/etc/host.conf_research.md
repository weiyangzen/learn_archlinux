# Research: sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/host.conf

Source group: `group-002486-bcf022651dd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/group`
- **Purpose:** Static group database fixture for `nscd` basic tests using `files`-style NSS data.
- **Important symbols/config:**
  - `root:x:0:`
  - `wheel:x:10:user1,user2`
  - `mock:x:135:user1`
  - `user1:x:1000:`
  - Comment indicates `setup_files` appends extra entries at runtime.
- **Dependencies:** Consumed by libc NSS `group` lookups (`getgr*`, `initgroups`) and potentially cached by `nscd`.
- **Integration role:** Works with `passwd` fixture to validate group membership and supplementary-group resolution (`user1` in multiple groups).
- **Risks/edge cases:** `user2` is referenced but not present in shown `passwd` snippet; behavior may depend on appended test data. Hardcoded numeric GIDs assume isolated test root.
- **Study notes:** Check tests that assert `wheel` membership and whether they rely on post-append content order.

### `sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/host.conf`
- **Purpose:** Resolver behavior knob for host lookups in the test root.
- **Important symbols/config:** `multi on` (allow returning multiple addresses for a host).
- **Dependencies:** Resolver/NSS host lookup path (`gethostbyname*`-style behavior), interacting with `/etc/hosts` and `nscd` host cache.
- **Integration role:** Ensures deterministic resolver behavior when multiple host records are present.
- **Risks/edge cases:** `host.conf` options are legacy-sensitive; effect may differ by API (`getaddrinfo` vs older interfaces).
- **Study notes:** Correlate with tests expecting multi-address host results.

### `sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/hosts`
- **Purpose:** Local hostname-to-address fixture to avoid external DNS dependencies.
- **Important symbols/config:**
  - Loopback IPv4/IPv6 localhost entries.
  - `192.0.2.1   www.example.com www` (`192.0.2.0/24` is TEST-NET-1 documentation space).
- **Dependencies:** NSS `hosts` database via `files`, and `nscd` host caching.
- **Integration role:** Provides deterministic canonical/alias host lookup targets (`www.example.com` + alias `www`).
- **Risks/edge cases:** Only one non-loopback address shown; no AAAA for `www.example.com`, so IPv6-path assertions must avoid that hostname.
- **Study notes:** Verify tests for alias resolution and canonical name selection against this exact line order.

### `sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/netgroup`
- **Purpose:** Netgroup fixture for parsing and lookup tests.
- **Important symbols/config:**
  - `hero` netgroup with multiple triples:
    - `(,batman,)`
    - `(private,clark,earth)`
    - `(public,superman,)`
    - `(,kalel,krypton)`
  - Demonstrates empty host/user/domain fields.
- **Dependencies:** NSS `netgroup` support (`innetgr`, `setnetgrent/getnetgrent`) and `nscd` netgroup caching behavior.
- **Integration role:** Exercises tuple parsing, wildcard-like empty-field handling, and iteration semantics.
- **Risks/edge cases:** Netgroup syntax is strict; commas/parentheses/spacing matter. Empty fields can be misinterpreted if parser assumptions differ.
- **Study notes:** Map each tuple to expected `innetgr` match cases in associated tests.

### `sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/passwd`
- **Purpose:** Static passwd fixture for identity lookups.
- **Important symbols/config:**
  - System-like entries: `root`, `bin`, `adm`.
  - Regular account: `user1:x:1000:1000:...:/bin/bash`.
  - Comment indicates runtime append by `setup_files`.
- **Dependencies:** NSS `passwd` database (`getpw*`) and `nscd` passwd cache; cross-linked with `/etc/group`.
- **Integration role:** Baseline identities for UID/name lookup and group linkage (`user1` primary GID `1000`).
- **Risks/edge cases:** Tests referencing users beyond this snippet depend on appended data. Shell/home fields may matter if tests inspect full structs.
- **Study notes:** Compare appended entries and lookup order expectations (name vs UID cache behavior).

### `sources/base-system/glibc/nscd/tst-nscd-basic.root/etc/services`
- **Purpose:** Services database fixture for protocol/port/name resolution tests.
- **Important symbols/config:**
  - `exec 512/tcp`
  - `biff 512/udp comsat` (alias `comsat`)
  - Same port number across different protocols.
- **Dependencies:** NSS `services` lookups (`getservbyname`, `getservbyport`) and possible `nscd` services caching.
- **Integration role:** Validates protocol-specific disambiguation and alias handling.
- **Risks/edge cases:** Port collision across TCP/UDP can expose bugs if protocol argument handling is lax.
- **Study notes:** Confirm tests cover both protocol-qualified and unqualified service queries.

