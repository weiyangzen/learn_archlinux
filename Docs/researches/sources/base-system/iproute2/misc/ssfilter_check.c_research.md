# Research: sources/base-system/iproute2/misc/ssfilter_check.c

Source group: `group-003350-66ad79b73f5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/misc/.gitignore`
- **Purpose:** Ignore locally built binaries and generated parser output in `misc/`.
- **Important entries:** `ss`, `nstat`, `ifstat`, `rtacct`, `lnstat`, optional `arpd`, and `ssfilter.tab.c`.
- **Integration role:** Keeps source tree clean when building this subdirectory directly.
- **Risk:** `ssfilter.tab.c` is ignored, so parser regeneration changes can be missed in reviews unless explicitly staged.
- **Study notes:** Align with `Makefile` targets and generated files to detect stale/renamed artifacts.

## `sources/base-system/iproute2/misc/Makefile`
- **Purpose:** Build/install rules for misc iproute2 tools.
- **Important symbols/config:** `TARGETS`, `SSOBJ`, `LNSTATOBJ`, conditional `HAVE_BERKELEY_DB` for `arpd`, yacc rule for `ssfilter.y`.
- **Dependencies:** `../config.mk`; links math (`-lm`) for `nstat/ifstat/rtacct`; Berkeley DB (`-ldb`) for `arpd`.
- **Integration role:** Produces command-line utilities and installs aliases `rtstat`/`ctstat` -> `lnstat`.
- **Risk:** `clean` removes `ssfilter.c` while generation rule outputs `ssfilter.tab.c`; possible cleanup mismatch.
- **Study notes:** Verify generated parser/object naming consistency across build systems.

## `sources/base-system/iproute2/misc/arpd.c`
- **Purpose:** ARP helper daemon that caches positive/negative ARP knowledge and assists kernel neighbor resolution.
- **Important symbols/config:** `dbase` (Berkeley DB), negative-entry macros (`IS_NEG`, `NEG_VALID`), rate limiter (`broadcast_rate`, `broadcast_burst`), probing/sysctl knobs (`active_probing`, `no_kernel_broadcasts`).
- **Dependencies:** Berkeley DB 1.85 API (`db_185.h`), rtnetlink (`libnetlink`), raw packet sockets, `/proc/sys/net/ipv4/neigh/*`.
- **Integration role:** Bridges kernel neighbor events and ARP packet observations; can pre-answer kernel `RTM_GETNEIGH` and suppress noisy retries.
- **Risks:** direct sysctl writes and daemon behavior require privilege; signal+jump flow is delicate; DB format is implicit and fragile; probing suppression heuristics can hide transient reachability.
- **Study notes:** Follow lifecycle: initial neigh dump -> daemonize -> poll raw ARP + rtnetlink -> DB sync/stats/signal handling.

## `sources/base-system/iproute2/misc/ifstat.c`
- **Purpose:** Interface statistics viewer with optional history/rate smoothing and daemonized sampler mode.
- **Important symbols/config:** `struct ifstat_ent`, `scan_interval`, `time_constant`, EWMA factor `W`, extended stats selector (`-x`, `filter_type`, `sub_type`), pattern matching.
- **Dependencies:** rtnetlink link/stats dumps (`RTM_NEWLINK`/`RTM_NEWSTATS`), Unix domain socket sampler IPC, history file locking (`flock`), JSON printer.
- **Integration role:** Supports one-shot snapshots, deltas from persisted history, or querying a background sampler for smoother rates.
- **Risks:** many abort-on-parse paths for history format; linked-list ownership is manual and easy to leak/corrupt; stale history/source mismatch logic can surprise users.
- **Study notes:** Compare `load_info` (kernel) vs `load_raw_table` (history/sampler) and understand `update_db` rollover handling.

## `sources/base-system/iproute2/misc/lnstat.c`
- **Purpose:** Frontend for unified `/proc/net/stat/*` counters with table or JSON output.
- **Important symbols/config:** `field_params`, header shaping (`build_hdr_string`), modes (`dump/json/normal`), interval/count/header policy.
- **Dependencies:** `lnstat.h`/`lnstat_util.c`, JSON printer, getopt.
- **Integration role:** User-facing CLI; maps selected keys to discovered fields and prints periodic deltas.
- **Risks:** tokenization for `-k` stores pointers into `strdup` buffer without freeing; `--oneline` exists in long opts but not handled in switch; returns `1` on normal success.
- **Study notes:** Default behavior auto-selects all fields across scanned files unless `-k` provided.

## `sources/base-system/iproute2/misc/lnstat.h`
- **Purpose:** Shared data model and API for lnstat scanning/updating.
- **Important symbols/config:** limits (`LNSTAT_MAX_FILES`, `LNSTAT_MAX_FIELDS_PER_LINE`), `struct lnstat_file`, `struct lnstat_field`, API prototypes.
- **Dependencies:** stdio/time/select/limits.
- **Integration role:** Contract between CLI (`lnstat.c`) and parser/updater (`lnstat_util.c`).
- **Risks:** fixed-size arrays can truncate unusually wide stats sets.
- **Study notes:** `values[2]` per field underpins interval-delta computation.

## `sources/base-system/iproute2/misc/lnstat_util.c`
- **Purpose:** Discovers proc stat files/fields and computes per-interval rates.
- **Important symbols/config:** `scan_lines`, `lnstat_update`, compat fallback for old kernels (`rt_cache_stat`), field discovery via first header line.
- **Dependencies:** `/proc/net/stat` filesystem layout, `dirent`, `timeval`, `lnstat.h`.
- **Integration role:** Backend engine used by `lnstat` for both discovery and sampling math.
- **Risks:** broad `strncpy`/`strtok` parsing assumptions; partial cleanup on error paths; compatibility mode is limited.
- **Study notes:** Delta logic stores “absolute count” for field 0 and per-second deltas for others.

## `sources/base-system/iproute2/misc/nstat.c`
- **Purpose:** Network MIB counter tool for `/proc/net/netstat`, `snmp`, `snmp6`, and `sctp/snmp`.
- **Important symbols/config:** dual parsers (`load_good_table` and `load_ugly_table`), history/signature tracking, EWMA rate (`W`), pattern filters.
- **Dependencies:** proc files, Unix socket daemon mode, JSON printer, history lock/security checks.
- **Integration role:** Similar architecture to `ifstat`: foreground reader with optional background sampler process.
- **Risks:** complex legacy parser (`load_ugly_table`) is brittle; many hard exits on malformed input; potential counter wrap handling only partial (overflow markers in incremental view).
- **Study notes:** “useless numbers” list intentionally suppresses static/non-actionable SNMP fields.

## `sources/base-system/iproute2/misc/rtacct.c`
- **Purpose:** Displays route realm accounting from `/proc/net/rt_acct` (or undocumented `/dev/mem` offset mode).
- **Important symbols/config:** `struct rtacct_data`, realm bitmap `rmap`, history mmap file, EWMA update path, optional `-M` magic memory address.
- **Dependencies:** `rt_names` realm mappings, proc file or `/dev/mem`, Unix socket daemon mode, mmap/flock.
- **Integration role:** Realm-oriented accounting utility with persistent baseline and daemon-assisted sampling.
- **Risks:** `/dev/mem` mode is dangerous and non-portable; history file mmap assumptions are strict; overflow handling in incremental display may mask wraps by reverting to absolute.
- **Study notes:** Output includes bytes/packets in both directions plus smoothed rates.

## `sources/base-system/iproute2/misc/ss.c`
- **Purpose:** Main `ss` socket inspection tool with broad protocol/family support, filtering, and optional socket destruction.
- **Important symbols/config:** `struct filter` + defaults (`default_dbs/default_afs`), parser-driven filter AST (`ssfilter`), column renderer with chunked token buffer, protocol-specific show paths (inet/unix/packet/netlink/vsock/tipc/xdp/mptcp).
- **Dependencies:** heavy on netlink sock_diag APIs, `/proc` fallbacks, name/cgroup/SELinux helpers, optional RPC and libbpf/BTF.
- **Integration role:** Central diagnostics frontend replacing/augmenting `netstat`-style views; chooses netlink preferred path then proc parsing fallback.
- **Risks:** very large monolith with many feature flags and manual memory management; mixed output buffering/render logic is subtle; kill mode (`SOCK_DESTROY`) is high-impact; behavior varies with kernel feature availability.
- **Study notes:** Key architecture is “collect socket records -> pass through filter -> print via generic column buffer”; netlink handlers and proc parsers should be studied separately.

## `sources/base-system/iproute2/misc/ss_util.h`
- **Purpose:** Common helper macro for constructing sock_diag netlink requests.
- **Important symbols/config:** `MAGIC_SEQ`, `DIAG_REQUEST` macro pre-filling `SOCK_DIAG_BY_FAMILY` request envelope.
- **Dependencies:** `linux/sock_diag.h`, `linux/inet_diag.h`.
- **Integration role:** Reduces boilerplate in `ss.c` and `ssfilter_check.c`.
- **Risks:** macro-heavy style can obscure types at call sites.
- **Study notes:** `nlmsg_len` is initialized to full struct size, then callers append RTAs as needed.

## `sources/base-system/iproute2/misc/ssfilter.h`
- **Purpose:** Public interface for `ss` expression filter AST and parser hooks.
- **Important symbols/config:** filter op enum (`SSF_*`), `struct ssfilter`, parse/constructor helper prototypes.
- **Dependencies:** stdbool, parser implementation in `ssfilter.y`, runtime checks in `ssfilter_check.c`.
- **Integration role:** Connects CLI filter grammar to runtime evaluator and optional kernel bytecode compiler.
- **Risks:** no ownership API for freeing AST/predicate allocations is visible here.
- **Study notes:** `SSF__MAX` bounds feature-check table indexing.

## `sources/base-system/iproute2/misc/ssfilter.y`
- **Purpose:** Bison grammar + lexer for `ss` filter expressions (dst/src/ports/dev/fwmark/cgroup, boolean ops).
- **Important symbols/config:** grammar builds `struct ssfilter` nodes via `alloc_node`; tokenization supports aliases (`and/or/not`, `ge/le/ne`, etc.); can read args and filter files.
- **Dependencies:** parser-time callbacks `parse_hostcond`, `parse_devcond`, `parse_markmask`, `parse_cgroupcond`.
- **Integration role:** Translates user filter language into AST consumed by runtime matcher and bytecode compiler.
- **Risks:** lexer mutates input buffers in place; parser exits on many errors; file-line parsing has strict length limits.
- **Study notes:** `tok_type` context controls semantic parsing of subsequent tokens (e.g., host vs port vs device).

## `sources/base-system/iproute2/misc/ssfilter_check.c`
- **Purpose:** Kernel capability probe for selected filter ops (currently cgroup condition bytecode).
- **Important symbols/config:** `cgroup_filter_check()` sends diagnostic request with `INET_DIAG_BC_CGROUP_COND`; `filter_checks[]` lookup by `SSF_*`.
- **Dependencies:** rtnetlink sock_diag channel, `DIAG_REQUEST` helper, errno-based EINVAL detection.
- **Integration role:** Prevents building unsupported filter AST nodes on old kernels.
- **Risks:** `ssfilter_is_supported()` copies `filter_checks[type]` into a local variable and updates only the copy, so “checked/supported” state is not cached back.
- **Study notes:** This is a lightweight feature-gating layer; correctness matters because parser hard-fails when unsupported.

