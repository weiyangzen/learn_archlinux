# Research: sources/base-system/sudo/plugins/sudoers/fmtsudoers_cvt.c

Source group: `group-008322-db8485e79c55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/defaults.c`
- **Purpose:** Core parser/store/apply engine for `Defaults` entries; initializes compiled-in defaults, validates/sets runtime overrides, and runs option callbacks.
- **Important symbols/config:** `sudo_defs_table` (from `def_data.c`), `early_defaults[]`, `init_defaults()`, `update_defaults()`, `set_default()`, `parse_default_entry()`, typed stores (`store_int/str/list/timespec/rlimit/...`), `valid_path()`, `cb_passprompt_regex()`.
- **Dependencies:** parse tree/defaults AST (`gram.h`), sudoers context/matchers, eventlog/iolog init, regex compiler, locale/env table initialization.
- **Integration role:** Central bridge between parsed sudoers `Defaults` syntax and global runtime config (`def_*` values used throughout plugin).
- **Risks/study notes:** ordering-sensitive “early defaults” callbacks; mixed bool/value semantics per type; list mutation semantics (`+=`, `-=`) can surprise; many compile-time macro gates alter startup behavior.

### `sources/base-system/sudo/plugins/sudoers/defaults.h`
- **Purpose:** Type system and API for defaults handling.
- **Important symbols/config:** `struct sudo_defs_types`, `union sudo_defs_val`, type flags (`T_*`, `T_BOOL`, `T_PATH`, `T_CHPATH`, `T_SPACE`), `SETDEF_*` selector bits.
- **Dependencies:** `def_data.h` enum/index definitions, queue macros.
- **Integration role:** Contract shared by parser/apply/display code for defaults storage and callbacks.
- **Risks/study notes:** typo-like prototype mismatch (`dump_default` vs implementation `dump_defaults`) worth verifying in wider tree; bitmask typing is powerful but easy to misuse.

### `sources/base-system/sudo/plugins/sudoers/digestname.c`
- **Purpose:** Maps digest enum to display string.
- **Important symbols/config:** `digest_type_to_name()`, supports SHA224/256/384/512.
- **Dependencies:** `sudo_digest.h`.
- **Integration role:** Used by sudoers formatting/display for command digests.
- **Risks/study notes:** unknown enums degrade to `"unknown digest"`; check callers for validation before display.

### `sources/base-system/sudo/plugins/sudoers/display.c`
- **Purpose:** Implements `sudo -l` / `sudo -ll` style privilege/defaults display and command-match display.
- **Important symbols/config:** `display_privs()`, `display_cmnd()`, `display_cmnd_check()`, short vs long formatters, default display helpers.
- **Dependencies:** parse tree matchers (`userlist/hostlist/runaslist/cmnd_matches`), `sudo_lbuf`, formatting helpers from `fmtsudoers*`.
- **Integration role:** User-facing reporting layer over evaluated policy/NSS sources.
- **Risks/study notes:** ordering semantics rely on reverse iteration for effective rule match; output assembly is stateful and easy to regress when adding tags/fields.

### `sources/base-system/sudo/plugins/sudoers/editor.c`
- **Purpose:** Resolves safe editor command/argv for sudoedit-like flows.
- **Important symbols/config:** `find_editor()`, `resolve_editor()`, `wordsplit()`, `copy_arg()`, `allowlist` enforcement, `--` separator injection.
- **Dependencies:** `find_path()`, env vars `SUDO_EDITOR/VISUAL/EDITOR`, defaults `def_editor`.
- **Integration role:** Converts configured/editor env strings into executable path + argv while constraining to allowed binaries.
- **Risks/study notes:** parser intentionally only recognizes quotes at word start; rejects editor args containing literal `--`; correctness depends on `allowlist`/`find_path` fidelity.

### `sources/base-system/sudo/plugins/sudoers/env.c`
- **Purpose:** Full environment policy engine: init/copy/set/unset/get, filtering, rebuild, merge, env file loading.
- **Important symbols/config:** `env` private store; default tables `initial_badenv_table`, `initial_checkenv_table`, `initial_keepenv_table`; `rebuild_env()`, `validate_env_vars()`, `read_env_file()`, `init_envtables()`.
- **Dependencies:** defaults lists (`def_env_*`, `def_secure_path`, `def_set_logname`, etc.), pattern matcher, context modes, PAM/login-cap hooks.
- **Integration role:** Critical security boundary before command execution; enforces sudoers env policy and injects `SUDO_*` metadata.
- **Risks/study notes:** very policy-dense with mode-dependent branches (`-i`, `-s`, env_reset); partial-failure comments note limited rollback; block/keep precedence and bash-function filtering are key audit points.

### `sources/base-system/sudo/plugins/sudoers/env_pattern.c`
- **Purpose:** Wildcard matcher for env variable patterns used by keep/check/delete lists.
- **Important symbols/config:** `matches_env_pattern(pattern, var, full_match)`.
- **Dependencies:** called by env policy logic.
- **Integration role:** Primitive matcher underpinning env filtering semantics.
- **Risks/study notes:** matching rules are custom (not full glob); `full_match` affects bash-function handling in callers.

### `sources/base-system/sudo/plugins/sudoers/exptilde.c`
- **Purpose:** Expands leading `~`/`~user` in dynamically allocated paths.
- **Important symbols/config:** `expand_tilde(char **path, const char *user)`.
- **Dependencies:** passwd lookup via `sudo_getpwnam()`/`sudo_pw_delref()`.
- **Integration role:** Utility used where sudoers accepts tilde-based paths.
- **Risks/study notes:** temporarily mutates string around slash split; returns false for non-absolute/non-tilde inputs by design.

### `sources/base-system/sudo/plugins/sudoers/file.c`
- **Purpose:** `sudo_nss` backend for local sudoers file source.
- **Important symbols/config:** `sudo_nss_file` vtable, `sudo_file_open/parse/query/getdefs/close`.
- **Dependencies:** parser init/open (`init_parser`, `open_sudoers`, `sudoersparse`), parse-tree lifecycle helpers.
- **Integration role:** One policy source in NSS chain; parses file into parse tree consumed by matching/display/defaults update.
- **Risks/study notes:** depends on defaults initialized early (`def_ignore_local_sudoers`); parser/global state (`sudoersin`) means reentrancy/thread-safety constraints.

### `sources/base-system/sudo/plugins/sudoers/filedigest.c`
- **Purpose:** Computes file digest from fd for configured hash algorithm.
- **Important symbols/config:** `sudo_filedigest(fd,file,digest_type,&len)`.
- **Dependencies:** `sudo_digest_*` API, stdio stream on dup’d fd.
- **Integration role:** Supports command digest verification logic in policy matching.
- **Risks/study notes:** uses `fdopen("r")` and `fread`; behavior assumes byte-safe stream use for binaries on target platforms.

### `sources/base-system/sudo/plugins/sudoers/find_path.c`
- **Purpose:** Resolves executable path from command + `PATH`, with optional allowlist and dot-handling.
- **Important symbols/config:** `find_path()`, internal `cmnd_allowed()`, returns `FOUND/NOT_FOUND/NOT_FOUND_DOT/NOT_FOUND_ERROR`.
- **Dependencies:** `sudo_goodpath()`, `rationalize_path()`, `sudo_basename()`, `sudo_strsplit()`.
- **Integration role:** Shared resolver for command/editor path safety checks.
- **Risks/study notes:** known comment about sneaky dot variants (`./`, `.//`); allowlist compares inode/dev after basename prefilter.

### `sources/base-system/sudo/plugins/sudoers/fmtsudoers.c`
- **Purpose:** String formatting of members/cmndspec/defaults and defaults->tag conversion.
- **Important symbols/config:** `sudoers_format_member*`, `sudoers_format_cmndspec()`, `sudoers_format_default()`, `sudoers_defaults_to_tags()`.
- **Dependencies:** parse-tree alias lookup, digest name conversion, `sudo_lbuf`.
- **Integration role:** Common formatter used by display/export paths.
- **Risks/study notes:** quoting/regex exceptions are subtle (no extra escaping inside regex forms); tag merge/change logic impacts output diff behavior.

### `sources/base-system/sudo/plugins/sudoers/fmtsudoers_cvt.c`
- **Purpose:** Higher-level sudoers serialization: userspecs/privileges/default lines.
- **Important symbols/config:** `sudoers_format_privilege()`, `sudoers_format_userspec(s)()`, `sudoers_format_default_line()`.
- **Dependencies:** lower-level formatters from `fmtsudoers.c`, parse tree structures.
- **Integration role:** Produces canonical-ish sudoers text output from AST.
- **Risks/study notes:** merges consecutive defaults with same binding; preserving structural order is important for readability/round-tripping.

### `sources/base-system/sudo/plugins/sudoers/gc.c`
- **Purpose:** Optional leak-tracking GC list (`NO_LEAKS` builds).
- **Important symbols/config:** `sudoers_gc_add/remove/run`, `enum sudoers_gc_types` (`GC_PTR`, `GC_VECTOR`).
- **Dependencies:** widely called by env/editor/etc for owned allocations.
- **Integration role:** Test/debug memory hygiene scaffold, mostly no-op outside `NO_LEAKS`.
- **Risks/study notes:** `sudoers_gc_remove` failure indicates logic bug; may `abort()` in fuzzing mode.

### `sources/base-system/sudo/plugins/sudoers/gentime.c`
- **Purpose:** Parses RFC4517-like Generalized Time strings into `time_t`.
- **Important symbols/config:** `parse_gentime()`, optional `timegm` fallback.
- **Dependencies:** libc time parsing/conversion helpers.
- **Integration role:** likely used for timestamped policy fields (`NOTBEFORE`/`NOTAFTER`) parsing paths.
- **Risks/study notes:** strict format checks; fractional handling only first digit; timezone parsing supports `Z`, `±hh`, `±hhmm`.

### `sources/base-system/sudo/plugins/sudoers/getdate.c`
- **Purpose:** Generated Bison parser implementation for natural-language date parsing.
- **Important symbols/config:** `get_date()`, parser/lexer state globals, conversion helpers (`Convert`, `RelativeDate`, `RelativeMonth`), token tables.
- **Dependencies:** generated from `getdate.y`; libc time.
- **Integration role:** runtime parser used where human-readable date expressions are accepted.
- **Risks/study notes:** generated file should not be hand-edited; contains legacy grammar with documented shift/reduce conflicts and broad timezone table assumptions.

### `sources/base-system/sudo/plugins/sudoers/getdate.y`
- **Purpose:** Source grammar/lexer/actions for natural-language date parsing.
- **Important symbols/config:** grammar for `time/zone/date/day/rel`, token lookup tables, `get_date()` behavior.
- **Dependencies:** Bison/Yacc toolchain to regenerate `getdate.c`.
- **Integration role:** authoritative editable source for date parser behavior.
- **Risks/study notes:** duplicate logic with generated C requires regen discipline; grammar ambiguity accepted (10 conflicts), so behavior should be regression-tested rather than reasoned from grammar alone.

### `sources/base-system/sudo/plugins/sudoers/getspwuid.c`
- **Purpose:** Retrieves encrypted password string, preferring shadow/secure DB backends.
- **Important symbols/config:** `sudo_getepw()`, `sudo_setspent()`, `sudo_endspent()`, platform-specific `crypt_type`.
- **Dependencies:** OS-specific shadow APIs (`getspnam`, `getprpwnam`, `getpwnam_shadow`, etc.).
- **Integration role:** auth support layer used by password verification modules.
- **Risks/study notes:** heavy platform ifdef matrix; always returns duplicated string, caller ownership required.

### `sources/base-system/sudo/plugins/sudoers/goodpath.c`
- **Purpose:** Validates that a path is a regular executable file (optionally under runchroot prefix).
- **Important symbols/config:** `sudo_goodpath(path, runchroot, sbp)`.
- **Dependencies:** `stat`, mode checks, `PATH_MAX`.
- **Integration role:** foundational safety check used by command/editor path resolution.
- **Risks/study notes:** comment notes incomplete chroot-path hardening around symlinks/`..`; validates executability bits but not ownership/trust policy by itself.

