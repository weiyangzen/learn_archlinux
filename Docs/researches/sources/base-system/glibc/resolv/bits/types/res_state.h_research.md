# Research: sources/base-system/glibc/resolv/bits/types/res_state.h

Source group: `group-002562-27d239eab074`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/resolv/bits/types/res_state.h`

### Purpose
Defines `struct __res_state`, the resolver stub’s per-context/global state container used by glibc DNS resolution code. It captures retry behavior, nameserver configuration, search domains, sorting hints, runtime flags, and extension storage.

### Important Symbols / Configuration
- `MAXNS` (`3`): maximum tracked nameservers.
- `MAXDFLSRCH` (`3`): default domain levels to try.
- `MAXDNSRCH` (`6`): maximum search path domains.
- `MAXRESOLVSORT` (`10`): max sort list entries.
- `struct __res_state` key fields:
- `retrans`, `retry`: timeout/retry policy.
- `options`, `pfcode`, `_flags`: resolver behavior/debug/private flags.
- `nscount`, `nsaddr_list[MAXNS]`: active IPv4 nameserver set.
- `dnsrch[MAXDNSRCH+1]`, `defdname[256]`: search-domain handling (`defdname` marked deprecated).
- bitfields: `ndots`, `nsort`, `ipv6_unavail`.
- `sort_list[MAXRESOLVSORT]`: address sorting policy (`addr` + `mask`).
- `res_h_errno`: per-context resolver error.
- private transport/socket internals: `_vcsock`, `_u._ext.nssocks`, maps/init flags, and optional IPv6 server pointers (`nsaddrs`).
- `typedef struct __res_state *res_state`: public pointer alias.

### Dependencies
- `<sys/types.h>`
- `<netinet/in.h>`
- Uses `struct sockaddr_in`, `struct sockaddr_in6`, `struct in_addr`, `uint16_t`, `uint32_t`, and glibc-internal `_LIBC` conditional layout.

### Integration Role
This is a low-level ABI-relevant type for resolver internals and historical interfaces (`res_*` APIs). Other resolver modules read/write this state to drive DNS query routing, retries, and protocol-path decisions (IPv4/IPv6, VC sockets, search expansion).

### Risks / Constraints
- ABI/layout sensitivity: comments note holes/padding and fixed-size expectations (e.g., i386 512-byte total via `pad[52]`).
- Hard limits (`MAXNS`, `MAXDNSRCH`) can constrain complex resolver configs.
- Mixed public/private fields increase misuse risk outside intended resolver code.
- Deprecated `defdname` suggests legacy compatibility burden.
- Bitfields and conditional `_LIBC` members can be portability-sensitive across compilers/architectures.

### Study Notes
- Treat this header as a struct contract, not business logic.
- For behavior, pair with resolver option-flag definitions and `res_init`/`res_send` implementation files.
- Pay attention to compatibility comments; they explain why seemingly unused/padded/private members remain.

