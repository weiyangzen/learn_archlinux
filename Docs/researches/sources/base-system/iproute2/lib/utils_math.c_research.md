# Research: sources/base-system/iproute2/lib/utils_math.c

Source group: `group-003342-90fc8a52cd3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/lib/utils.c`

- **Purpose:** Core shared utility layer for iproute2 userland tools: parsing CLI values, parsing/formatting addresses and prefixes, reading kernel/proc/sysfs data, batch command handling, output formatting, and small helpers for interface/link stats and capability dropping.
- **Important symbols/configuration:**
  - Global behavior flags: `resolve_hosts`, `timestamp_short`, `pretty`, `use_iec`, `human_readable`, `_SL_`.
  - Parsing primitives: `get_long/get_integer/get_unsigned/get_u{8,16,32,64}/get_s{32,64}/get_float`, `get_time`, `get_time64`, `get_time_rtt`, `get_rate`-adjacent callers.
  - Address/prefix pipeline: `get_addr_1`, `get_prefix_1`, `get_addr_rta`, `set_address_type`, `mask2bits`, `inet_addr_match`.
  - String/enum mapping helpers: `parse_one_of*`, `parse_on_off`, `str_to_bool`, `str_map_lookup_*`, `parse_mapping*`.
  - Batch parser: `getcmdline` (continuations/comments), `makeargs`, `do_batch`.
  - Output helpers: `format_host*`, `rt_addr_n2a*`, `print_num`, `print_timestamp`, `print_name_and_link`.
  - Capability/security: `drop_cap` under `HAVE_LIBCAP`.
  - Compile-time toggles: `RESOLVE_HOSTNAMES`, `NEED_STRLCPY`, `HAVE_LIBCAP`.
- **Dependencies:**
  - libc/system: `strto*`, `inet_pton/ntop`, `gethostbyaddr`, `sysconf`, `gettimeofday`, `localtime/asctime`, stdio/stdlib/string.
  - Linux/netlink/kernel UAPI: `rtattr`, `rtnl_link_stats*`, MPLS (`mpls_pton/ntop`), SNMP MIB indices.
  - Internal iproute2 libs: `utils.h`, `rt_names.h`, `ll_map.h`, `namespace.h`, plus printing helpers (`print_*` family) and link-index name resolvers.
- **Integration role:** This file is a high-fan-in foundation used by many `ip`/`tc`/related commands; it normalizes argument handling and kernel-facing data transforms so feature modules can stay focused on command logic.
- **Risks/edge cases:**
  - `read_prop()` can `fclose(fp)` twice on parse-error paths after an earlier close.
  - Several `strto*` paths check `ERANGE` but do not consistently reset `errno` beforehand, allowing stale-`errno` false failures in edge values.
  - `getcmdline()` realloc failure path overwrites original pointer and returns early, potentially leaking memory and skipping `line1` cleanup.
  - `makeargs()` only supports simple quoted tokens (no escapes); behavior can surprise for complex shell-like input.
  - Hostname resolution cache (`RESOLVE_HOSTNAMES`) is process-global and non-thread-safe.
  - `open_fds` tracking is fixed-size (5); excess descriptors are silently rejected via `-1`.
- **Study notes:**
  - Read `lib/utils.h` for contract definitions (`inet_prefix`, flags, print APIs).
  - Trace callers of `do_batch`, `get_prefix*`, `parse_one_of*` in `ip/` and `tc/` to understand CLI grammar decisions.
  - Compare time/rate semantics with `tc_util.c` (noted by `get_time_rtt` comment) for unit consistency.

## FILE: `sources/base-system/iproute2/lib/utils_math.c`

- **Purpose:** Numeric parsers for traffic-control style units, converting human-readable rate/size strings into byte-based integers.
- **Important symbols/configuration:**
  - `suffixes[]`: accepted rate suffix table (bit/kbit/Kibit/... and Bps variants) with decimal and binary scales.
  - `get_rate()` / `get_rate64()`: parse rates, apply suffix scale, convert bits/sec to bytes/sec.
  - `get_size64()` / `get_size()`: parse storage/queue-size strings with `k/m/g`, `kbit/mbit/gbit`.
- **Dependencies:**
  - libc math/string: `strtod`, `strcasecmp`, `strlen`, `floor`.
  - type defs from `<asm/types.h>` and shared declarations from `utils.h`.
- **Integration role:** Provides reusable conversions used by higher-level command parsers (especially qdisc/class/filter options) so user-facing unit strings map to kernel integer attributes.
- **Risks/edge cases:**
  - Uses `double` for scaling, so very large inputs can lose precision before integer cast.
  - `get_rate64()` does not perform overflow/floor validation like `get_rate()`, so truncation/precision loss is less visible.
  - Unit semantics are mixed binary/decimal by suffix spelling; users can misread `kbit` vs `Kibit`.
  - Parsing is strict on suffix spelling beyond case-folding; unknown suffix fails hard.
- **Study notes:**
  - Cross-check consumers to verify expected base (bytes/sec) and whether they rely on truncation.
  - If auditing correctness, test boundary values near `UINT_MAX`, `U64` limits, and fractional inputs with each suffix family.

