### `sources/security/gnupg/dirmngr/dns.c` (chunk `262144-277651`)

**Purpose**
- This chunk is the CLI/utility tail of `dns.c` (under `#if DNS_MAIN`): command implementations, command registry, usage/version output, option parsing, and `main()` dispatch.
- It acts as a diagnostic/test driver around the internal `dns_*` resolver library.

**Important symbols / configuration**
- Command handlers in this chunk:
  - Resolution: `resolve_query`, `resolve_addrinfo`
  - Introspection/tools: `show_hints`, `dump_trace`, `sizes`, `isection`, `iclass`, `itype`, `iopcode`, `ircode`, `print_arpa`
  - Network test mode: `echo_port`
- Global state usage via `MAIN`:
  - Query controls: `MAIN.qname`, `MAIN.qtype`, `MAIN.sort`, `MAIN.verbose`
  - File paths: resolv/nss/hosts/cache
  - SOCKS config: `MAIN.socks_host`, `MAIN.socks_user`, `MAIN.socks_password`
  - Trace path: `MAIN.trace`
- Option flags in `main()`:
  - `-q/-t` query name/type, `-s` RR sort mode (`packet|shuffle|order`)
  - `-c/-n/-l/-z` config/data path overrides
  - `-S/-P/-A` SOCKS host/port/auth
  - `-f` trace file, `-v` verbosity, `-V` version, `-h` help
- Command dispatch table: `cmds[]` maps command strings to handlers and help text.

**Dependencies**
- Heavy dependency on `dns_*` APIs (`dns_res_*`, `dns_ai_*`, `dns_hints_*`, packet builders/parsers, trace, version APIs).
- Standard C/POSIX: `getopt`, sockets (`socket/bind/recvfrom/sendto`), `inet_addr`, `htons`, `atoi`, `atexit`, `errno`.
- Compile-time macros/types: `DNS_NOTUSED`, `DNS_D_MAXNAME`, `dns_p_calcsize`, `PRIuZ`, etc.

**Integration role**
- Bridges external CLI usage to resolver internals:
  - Builds resolver objects with config + hints + cache.
  - Executes iterative polling loops (`DNS_EAGAIN`) for async resolver/addrinfo APIs.
  - Enables packet/debug trace capture and offline dumping.
  - Provides misc parser/size helpers useful for library validation and troubleshooting.

**Risks / gotchas**
- Error handling is `panic(...)`-centric; failures abort immediately (good for tooling, not for library embedding).
- `echo_port()` runs forever and echoes raw DNS UDP payloads; useful for fuzzing but unsafe for production exposure.
- Minor mismatch: binds UDP port `5354`, but bind error text says `127.0.0.1:5353`.
- `-A USER:PASSWORD` mutates `optarg` in place (`*password = 0`), which can surprise callers if argv reuse is expected.
- Numeric `-t` parsing accepts digit prefix; no explicit rejection of trailing junk after digits.

**Study notes**
- Behavior toggles via command name aliases:
  - `resolve-stub` vs `resolve-recurse` and `addrinfo-stub` vs `addrinfo-recurse` infer recursion mode from `argv[0]` containing `"recurse"`.
- Resolver loops share a common pattern: `submit/open` -> `check/nextent` -> `poll` until done or timeout (`>30s`).
- `main_exit()` centralizes cleanup of memoized trace/hosts/resconf state via `atexit()`.
