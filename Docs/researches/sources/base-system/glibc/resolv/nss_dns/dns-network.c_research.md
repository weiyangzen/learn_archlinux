# Research: sources/base-system/glibc/resolv/nss_dns/dns-network.c

Source group: `group-002563-d0124f95fb3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/resolv/nss_dns/dns-canon.c`

**Purpose**
- Implements `_nss_dns_getcanonname_r`, an NSS DNS helper that resolves a host’s canonical name by querying `A` then `AAAA` and walking answer RRs (including CNAME chain handling expectations).

**Important symbols / configuration**
- `MAXPACKET` / `querybuf`: response storage model; supports dynamically enlarged resolver buffers.
- `qtypes[] = { ns_t_a, ns_t_aaaa }`: lookup order (IPv4 first, then IPv6).
- `_nss_dns_getcanonname_r(...)`: exported NSS entrypoint (hidden def).

**Dependencies**
- Resolver context lifecycle: `__resolv_context_get`, `__resolv_context_put`.
- Query path: `__res_context_query`.
- DNS wire parsing helpers: `__libc_dn_skipname`, `__libc_dn_expand`, `NS_GET16`, `HEADER` fields.
- NSS/netdb status mapping: `NSS_STATUS_*`, `h_errno`, `NETDB_INTERNAL`.

**Integration role**
- Used by glibc NSS DNS backend to provide canonical hostname output for higher-level name service calls.
- Cooperates with resolver-managed response allocation (`ansp.ptr` may be replaced/heap-allocated by resolver).

**Risks / edge behavior**
- Strict parser expectations (`qdcount == 1`, class/type checks); malformed packets map mostly to `UNAVAIL`.
- CNAME-only/ordering anomalies can fail canonical extraction.
- On small caller buffer, uses ERANGE + `TRYAGAIN` protocol.
- Uses global/thread `h_errno` side effects; caller must read returned `*h_errnop`.

**Study notes**
- Good file to trace low-level DNS wire parsing invariants and NSS error semantics.
- Compare with `dns-host.c` for newer `ns_rr_cursor`-based parsing style vs manual pointer walking here.

---

### `sources/base-system/glibc/resolv/nss_dns/dns-host.c`

**Purpose**
- Core glibc NSS DNS implementation for host lookups:
  - forward lookups (`gethostbyname*`)
  - reverse lookups (`gethostbyaddr*`)
  - `getaddrinfo` tuple path (`gethostbyname4_r` via `gaih_*` helpers)
  - canonical/alias/address extraction from DNS replies.

**Important symbols / configuration**
- Public NSS entrypoints:  
  `_nss_dns_gethostbyname_r`, `_nss_dns_gethostbyname2_r`, `_nss_dns_gethostbyname3_r`, `_nss_dns_gethostbyname4_r`, `_nss_dns_gethostbyaddr_r`, `_nss_dns_gethostbyaddr2_r`.
- Parsing helpers: `getanswer_r`, `getanswer_ptr`, `gaih_getanswer_slice`, `gaih_getanswer`, `gaih_getanswer_noaaaa`.
- `rrtype_to_rdata_length`: enforces A/AAAA RDATA size.
- `check_name`: pre-validates host syntax with `__libc_res_hnok`.
- Address sorting: `addrsort` using resolver sortlist (`sortlist` semantics).
- `MAXHOSTNAMELEN 256`, `MAXPACKET`, dynamic `ptrlist` for aliases/addresses.
- `RES_NOAAAA` option path changes behavior for name4 lookups.

**Dependencies**
- Resolver context/query APIs: `__resolv_context_*`, `__res_context_search`, `__res_context_query`, `__res_context_hostalias`.
- DNS RR cursor API: `__ns_rr_cursor_init`, `__ns_rr_cursor_next`, `ns_rr_cursor_*`.
- Name encoding helpers: `__ns_name_unpack`, `__ns_name_ntop`, `__ns_samebinaryname`, `__res_binary_hnok`.
- Buffer builder: `alloc_buffer_*` (supports ERANGE retry handshake).
- NSS and netdb error/status conventions.

**Integration role**
- This is the main DNS backend module behind legacy `hostent` APIs and `getaddrinfo` DNS NSS path.
- Bridges resolver wire responses into ABI-facing structs (`hostent`, `gaih_addrtuple`) with careful in-buffer layout and alignment.
- Implements dual-query merge semantics for A+AAAA responses in `gethostbyname4_r`.

**Risks / edge behavior**
- Complex status synthesis in `gaih_getanswer` has known asymmetry and historical compromises (documented inline); easy regression surface.
- Canonical-name handling assumes CNAME-first ordering in some paths.
- If allocation fails in dyn arrays vs fixed caller buffer, failure mode differs (`ENOMEM/UNAVAIL` vs `ERANGE/TRYAGAIN`).
- Reverse lookup returns first suitable PTR; multiple PTR rotation may appear non-deterministic.
- Heavy reliance on historical behavior for compatibility can preserve surprising semantics.

**Study notes**
- Read in three passes: entrypoints -> parser helpers -> merge/status policy comments in `gaih_getanswer`.
- Key migration insight: this file mixes modern safer parser cursor APIs with legacy ABI/error contracts; changes must preserve both.
- Good target for tests around CNAME chains, buffer exhaustion, A/AAAA partial failure, and reverse PTR validation.

---

### `sources/base-system/glibc/resolv/nss_dns/dns-network.c`

**Purpose**
- NSS DNS backend for network database (`netent`) lookups:
  - `_nss_dns_getnetbyname_r`
  - `_nss_dns_getnetbyaddr_r`
- Parses PTR-based responses for network names/aliases and derives `n_net`.

**Important symbols / configuration**
- `lookup_method { BYADDR, BYNAME }`: parsing/post-processing mode switch.
- `MAX_NR_ALIASES 48`: hard alias cap.
- `querybuf`/`MAXPACKET`: DNS response buffer model.
- Core parser: `getanswer_r(...)` (manual DNS message traversal).
- Reverse query name construction for IPv4 classes (`in-addr.arpa` forms).

**Dependencies**
- Resolver context/query functions: `__resolv_context_get/put`, `__res_context_search`, `__res_context_query`.
- DNS parsing utilities: `__libc_dn_skipname`, `__ns_name_unpack`, `__ns_name_ntop`, `GETSHORT`.
- Name validators: `__libc_res_dnok`, `__libc_res_hnok`.
- NSS/netdb/h_errno mappings.

**Integration role**
- Supplies DNS-backed `netent` results for glibc NSS `networks` database lookups.
- Complements host lookup backend but uses older, specialized parsing and network-number decoding logic.

**Risks / edge behavior**
- IPv6 network address lookup is explicitly unsupported (`AF_INET` only).
- Parsing is legacy/manual pointer arithmetic; malformed packet handling returns `UNAVAIL`/`TRYAGAIN` conservatively.
- Alias cap (`48`) can truncate data silently beyond limit.
- BYNAME path includes permissive numeric parsing (octal/hex/decimal parts) from aliases; unusual forms may affect derived `n_net`.
- Uses `sprintf` for query formatting (bounded by known fixed forms, but still legacy style).

**Study notes**
- Semantics are strongly historical/BIND-derived; modernizing requires compatibility caution.
- Compare with `dns-host.c` cursor-based parser to identify potential hardening opportunities.
- Test focus: malformed RDATA lengths, alias overflow behavior, and BYNAME numeric alias parsing correctness.

