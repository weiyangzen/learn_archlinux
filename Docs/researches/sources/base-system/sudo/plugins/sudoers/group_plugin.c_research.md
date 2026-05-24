# Research: sources/base-system/sudo/plugins/sudoers/group_plugin.c

Source group: `group-008323-8f4e7c9fe8a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/gram.c`
- **Purpose:** Generated Bison parser implementation (`yyparse` renamed to `sudoersparse`) for `sudoers` policy syntax; builds and manages `parsed_policy` parse tree.
- **Important symbols/config:** `parse_error`, global `parsed_policy`, `parser_conf`, grammar actions (rules for aliases/defaults/userspec/cmndspec), `propagate_cmndspec()`, parser leak tracking (`parser_leak_add/remove`), parse-tree lifecycle (`init_parser`, `free_parse_tree`, `reparent_parse_tree`).
- **Dependencies:** `sudoers.h`, `toke.h` lexer globals (`sudoerschar`, `sudolineno`, token buffers), `sudo_digest.h`, alias/include helpers (`alias_add`, `push_include`, `push_includedir`), time parsers (`parse_gentime`, `parse_timeout`).
- **Integration role:** Core translation from sudoers text tokens into runtime authorization model (userspecs/defaults/aliases/command specs) used by policy evaluation.
- **Risks:** Shared-pointer propagation across command specs is memory-sensitive; wrong free order can double-free/use-after-free. Error-recovery paths are complex. Direct edits to this file are fragile since it is generated.
- **Study notes:** Treat as build artifact; authoritative source is `gram.y`. Track ownership transitions around `HLTQ_TO_TAILQ` and `parser_leak_*` when debugging parse/memory issues.

## `sources/base-system/sudo/plugins/sudoers/gram.h`
- **Purpose:** Generated parser interface header: token enum, `YYSTYPE` union, `sudoersparse()` declaration.
- **Important symbols/config:** Token IDs (`COMMAND`, `DEFAULTS_*`, `SHA*_TOK`, etc.), semantic union members (`cmndspec`, `defaults`, `member`, `options`, `tag`, etc.).
- **Dependencies:** Included by lexer/parser-adjacent code that needs token constants or parser entry point.
- **Integration role:** Contract between scanner and parser-generated code.
- **Risks:** Manual edits can desync with `gram.y`/`gram.c`; token number drift breaks parser-lexer compatibility.
- **Study notes:** Regenerate from `gram.y` when grammar/semantic types change.

## `sources/base-system/sudo/plugins/sudoers/gram.y`
- **Purpose:** Source-of-truth sudoers grammar and semantic actions.
- **Important symbols/config:** Grammar for entries (`Defaults`, aliases, includes, userspecs), command options (`CWD`, `CHROOT`, `ROLE`, `TYPE`, `PRIVS`, time bounds), tags (`NOPASSWD`, `SETENV`, logging tags), digest specs, error formatting (`sudoerserrorf`), parse tree and cleanup helpers.
- **Dependencies:** Bison, lexer token stream from `toke.[ch]`, sudoers core structs/macros (`HLTQ`, `TAILQ`, debug/localization helpers), include/alias subsystems.
- **Integration role:** Produces `gram.c`/`gram.h`; defines semantic behavior of sudoers file parsing used by policy plugin startup/reload.
- **Risks:** Semantic actions mix parsing and memory management, so grammar changes can introduce leaks or ownership bugs. `CHROOT` deprecation behavior depends on `parser_conf.strict/verbose`.
- **Study notes:** For behavior changes, edit here, regenerate parser, and validate alias/defaults edge cases plus recovery mode behavior.

## `sources/base-system/sudo/plugins/sudoers/group_plugin.c`
- **Purpose:** Dynamic loader and adapter for external group plugins (`group_plugin` symbol).
- **Important symbols/config:** `group_plugin_load()`, `group_plugin_unload()`, `group_plugin_query()`, `cb_group_plugin()` callback; fallback path logic for 64-bit lib layouts.
- **Dependencies:** `sudo_dso` loading APIs, `sudoers_context` (`plugin_dir`), platform macros (`HAVE_DLOPEN`, `__LP64__`, Solaris/Linux path rules), plugin ABI version checks.
- **Integration role:** Enables site-specific group membership checks beyond native unix groups.
- **Risks:** Plugin path parsing uses in-place tokenization; malformed plugin info and ABI mismatch fail load. Dynamic loading increases runtime/security exposure if plugin path control is weak.
- **Study notes:** Verify callback paths from Defaults (`group_plugin` setting), and test unload/reload lifecycle to avoid stale handles.

## `sources/base-system/sudo/plugins/sudoers/ins_2001.h`
- **Purpose:** HAL/2001-themed localized insult strings.
- **Important symbols/config:** `N_("...")` string entries only.
- **Dependencies:** Included by `insults.h` when `HAL_INSULTS` is enabled.
- **Integration role:** Data-only contribution to selectable insult pool.
- **Risks:** None in logic; only localization/content maintenance.
- **Study notes:** Keep trailing-comma list style compatible with array inclusion.

## `sources/base-system/sudo/plugins/sudoers/ins_classic.h`
- **Purpose:** Classic sudo insult string set.
- **Important symbols/config:** `N_("...")` entries.
- **Dependencies:** Included by `insults.h` with `CLASSIC_INSULTS`.
- **Integration role:** Optional data set for authentication failure messaging.
- **Risks:** Data-only.
- **Study notes:** Same include-fragment conventions as other `ins_*.h` files.

## `sources/base-system/sudo/plugins/sudoers/ins_csops.h`
- **Purpose:** CSOps-themed insult strings.
- **Important symbols/config:** `N_("...")` entries.
- **Dependencies:** Included by `insults.h` with `CSOPS_INSULTS`.
- **Integration role:** Optional insult source.
- **Risks:** Data-only.
- **Study notes:** Verify translatability (`N_`) preserved for all entries.

## `sources/base-system/sudo/plugins/sudoers/ins_goons.h`
- **Purpose:** Goon Show-themed insult strings.
- **Important symbols/config:** `N_("...")` entries.
- **Dependencies:** Included by `insults.h` with `GOONS_INSULTS`.
- **Integration role:** Optional insult source.
- **Risks:** Data-only.
- **Study notes:** Maintain formatting as comma-separated initializer fragment.

## `sources/base-system/sudo/plugins/sudoers/ins_python.h`
- **Purpose:** Monty Python-themed insult strings.
- **Important symbols/config:** `N_("...")` entries.
- **Dependencies:** Included by `insults.h` with `PYTHON_INSULTS`.
- **Integration role:** Optional insult source.
- **Risks:** Data-only.
- **Study notes:** Longer strings increase translation surface; no runtime logic.

## `sources/base-system/sudo/plugins/sudoers/insults.h`
- **Purpose:** Builds compile-time-selected insult array and random selection macro.
- **Important symbols/config:** Feature guards (`HAL_INSULTS`, `GOONS_INSULTS`, etc.), `insults[]`, `NOFINSULTS`, `INSULT` (`arc4random_uniform`).
- **Dependencies:** `sudo_rand.h`, included `ins_*.h` fragments.
- **Integration role:** Shared header used where sudo emits “insult” responses on auth failures.
- **Risks:** Header defines a non-`static` array; inclusion pattern must avoid multiple-definition issues (depends on intended single TU usage).
- **Study notes:** Check build usage to confirm one-definition behavior.

## `sources/base-system/sudo/plugins/sudoers/interfaces.c`
- **Purpose:** Parses and stores local interface address/netmask pairs for host/network matching.
- **Important symbols/config:** Global `interfaces` SLIST, `set_interfaces()`, `get_interfaces()`, `dump_interfaces()`.
- **Dependencies:** socket/IP libs (`inet_pton`, AF_INET/AF_INET6), `sudo_strsplit`, localization/warn helpers.
- **Integration role:** Supplies normalized local network interface data used by sudoers host/net matching logic.
- **Risks:** `set_interfaces()` appends but does not clear previous list; repeated calls can accumulate stale entries unless caller clears elsewhere. Parse failures stop with partial state already inserted.
- **Study notes:** Verify call order/lifecycle with `get_net_ifs()` and matching engine; review cleanup ownership for `interfaces`.

## `sources/base-system/sudo/plugins/sudoers/interfaces.h`
- **Purpose:** Interface data structures and APIs for network interface handling.
- **Important symbols/config:** `union sudo_in_addr_un`, `struct interface` (`family`, `addr`, `netmask`), `SLIST_HEAD(interface_list, interface)`, function prototypes.
- **Dependencies:** network structs (`in_addr`, optionally `in6_addr`), queue macros from included sudo headers.
- **Integration role:** Public contract for modules consuming parsed interface list.
- **Risks:** Header comment typo (`strucr`, `in6_add`) only cosmetic; ABI depends on `HAVE_STRUCT_IN6_ADDR`.
- **Study notes:** IPv6 fields compile-conditionally; consumers must honor `family`.

## `sources/base-system/sudo/plugins/sudoers/iolog.c`
- **Purpose:** Sudoers I/O logging plugin implementation (local file logs and optional remote log-server mode).
- **Important symbols/config:** `sudoers_io` plugin struct, `iolog_deserialize_info()`, `sudoers_io_open/close`, per-event logging (`stdin/stdout/stderr/ttyin/ttyout`), timing/winsize/suspend event logging, callbacks for Defaults (`cb_maxseq`, `cb_iolog_user/group/mode`), password prompt filtering (`passprompt_regex_handle`, `log_passwords`).
- **Dependencies:** `sudo_iolog`, `sudo_eventlog`, optionally `log_client` (`SUDOERS_LOG_CLIENT`), passwd/group lookup cache APIs, timing APIs, regex/pwfilt helpers, policy-provided `user_info`/`command_info`.
- **Integration role:** Runtime plugin called by sudo front-end to record command I/O metadata/content, either to filesystem session tree or remote logging infrastructure.
- **Risks:** Complex error-handling path with “ignore log errors” policy can mask logging failures. Mixed local/remote modes depend on event loop availability and server config. Sensitive data exposure risk when `log_passwords` enabled or prompt filters misconfigured.
- **Study notes:** Trace with `sudoers_io_setops()` first to know active backend. Validate ownership in `free_iolog_details()` and shallow vector copies. Test both strict-fail and ignore-error policy behaviors.

