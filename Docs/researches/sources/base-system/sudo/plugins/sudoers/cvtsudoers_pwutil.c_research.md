# Research: sources/base-system/sudo/plugins/sudoers/cvtsudoers_pwutil.c

Source group: `group-008321-7dc3aff6aa5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/check.c`
- **Purpose:** Core sudoers authentication gate (`check_user`) plus lecture/exemption helpers.
- **Important symbols/config:** `get_authpw()`, `running_as_user()`, `check_user()`, `display_lecture()`, `user_is_exempt()`. Strongly driven by Defaults macros like `def_authenticate`, `def_rootpw`, `def_runaspw`, `def_targetpw`, `def_noninteractive_auth`, `def_lecture*`.
- **Dependencies:** auth/timestamp subsystems (`sudo_auth_init`, `verify_user`, `timestamp_*`), conversation API (`sudo_conv`), parse context (`sudoers_context`), passwd/group utilities.
- **Integration role:** Enforces when sudo prompts, when cached tickets are valid, and when post-auth approval can still deny.
- **Risks:** Many bypass paths (root user, run-as-self, intercepted mode, exempt group); subtle flag interactions (`MODE_NONINTERACTIVE`, `VALIDATE_SUCCESS`, `FLAG_CHECK_USER`) can change security posture.
- **Study notes:** Read this with `timestamp.*`, auth backend implementations, and Defaults definitions for full behavior.

### `sources/base-system/sudo/plugins/sudoers/check_aliases.c`
- **Purpose:** Validate sudoers aliases (undefined refs, cycles, and unused aliases).
- **Important symbols/config:** `check_aliases()`, recursive `check_alias()`, warning dedupe list (`alias_warned_list`), strict/quiet behavior.
- **Dependencies:** alias tree APIs (`alias_get/put`, `alias_find_used`, `alias_apply`, `no_aliases`), parse tree structures from `gram.h`.
- **Integration role:** Safety/quality pass used by parser tooling (and likely lint flows such as `visudo -c` style checks).
- **Risks:** Recursive alias traversal depth; reverse check is explicitly destructive and relies on correct alias tree mutation semantics.
- **Study notes:** `errno == ELOOP` is used as cycle signal from alias lookup; warning suppression avoids duplicate diagnostics.

### `sources/base-system/sudo/plugins/sudoers/check_util.c`
- **Purpose:** Validate and apply user-supplied `runchroot`/`runcwd` overrides.
- **Important symbols/config:** `check_user_runchroot()`, `check_user_runcwd()`, defaults `def_runchroot` and `def_runcwd`.
- **Dependencies:** global Defaults state, logging helpers.
- **Integration role:** Enforces policy that command-line override is only allowed when sudoers value is `"*"`.
- **Risks:** Mutates global default strings in place (free/replace), so behavior depends on lifecycle/threading assumptions.
- **Study notes:** Return contract is tri-state via `int` (`true`/`false`/`-1` on alloc failure).

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers.c`
- **Purpose:** Main `cvtsudoers` CLI: parse config/inputs, filter/prune policy, convert among sudoers/LDIF/JSON/CSV.
- **Important symbols/config:** `main()`, `cvtsudoers_config`, `filters`, option parsing (`-b/-f/-i/-m/-p/...`), `cvtsudoers_conf_read()`, `cvtsudoers_parse_filter/defaults/suppression`, `filter_userspecs()`, `filter_defaults()`, `alias_remove_unused()`, `alias_prune()`.
- **Dependencies:** parser (`sudoersparse`), formatters (`convert_sudoers_*`), merge logic (`merge_sudoers`), pwutil backends, alias APIs, JSON/LDIF/CSV modules.
- **Integration role:** Central orchestration layer for all conversion pipelines.
- **Risks:** Heavy in-place mutation of parse trees; filter parser uses `strtok_r` (modifies input); known TODOs around nested aliases and filter semantics.
- **Study notes:** Host-prefixed input syntax (`host:file`) and multi-input merge path are key for understanding cross-host conversion behavior.

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers.h`
- **Purpose:** Shared API/types for `cvtsudoers` modules.
- **Important symbols/config:** `enum sudoers_formats`, Defaults/suppress bit flags, `struct cvtsudoers_config`, `INITIAL_CONFIG`, `struct cvtsudoers_filter`, conversion function prototypes.
- **Dependencies:** parse-tree and pwutil types from broader sudoers headers.
- **Integration role:** Contract surface tying CLI, converters, merge logic, and custom pwutil backend together.
- **Risks:** Field/order coupling (especially with generated/serialized config logic) can break modules if changed inconsistently.
- **Study notes:** `INITIAL_CONFIG` only partially initializes fields; remaining zero-init semantics matter.

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers_csv.c`
- **Purpose:** Emit parsed sudoers policy in CSV form (Defaults, Aliases, Rules).
- **Important symbols/config:** `convert_sudoers_csv()`, `print_defaults_csv()`, `print_aliases_csv()`, `print_userspecs_csv()`, `print_cmndspec_csv()`, CSV escaping via `print_csv_string()`.
- **Dependencies:** parse tree traversal, alias expansion, command digest formatting, Defaults metadata.
- **Integration role:** One output backend selected by `cvtsudoers.c`.
- **Risks:** Several correctness-sensitive formatting paths; notable suspicious lines: alias heading guard checks `defaults` emptiness, `log_input/log_output` option rendering references `tag.follow`, and `apparmor_profile` output includes a trailing comma.
- **Study notes:** Adjacent command specs are merged when non-command fields match; this changes row granularity intentionally.

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers_json.c`
- **Purpose:** Structured JSON exporter for sudoers policy.
- **Important symbols/config:** `convert_sudoers_json()`, `print_member_json_int()`, `print_defaults_json()`, `print_aliases_json()`, `print_userspecs_json()`, command merging via `cmndspec_continues()`.
- **Dependencies:** `sudo_json` builder, digest/type helpers, Defaults type table (`sudo_defs_table`), alias APIs.
- **Integration role:** Rich, typed output backend with explicit object keys for users/hosts/runas/options/commands.
- **Risks:** Alias expansion recursion and unresolved-alias fallback rules can be subtle; unknown Defaults names are skipped with warnings.
- **Study notes:** Handles numeric IDs (`#uid/#gid`) as JSON ID/number-like values instead of plain strings.

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers_ldif.c`
- **Purpose:** LDIF exporter mapping sudoers policy to LDAP `sudoRole` entries.
- **Important symbols/config:** `convert_sudoers_ldif()`, `safe_string()`, `print_attribute_ldif()` (base64 when needed), `print_global_defaults_ldif()`, `print_userspec_ldif()`, `user_to_cn()`.
- **Dependencies:** LDAP helpers (`sudo_ldap`), base64, red-black tree (`seen_users`), parser data structures.
- **Integration role:** LDAP migration/output path used by `cvtsudoers`.
- **Risks:** Only global Defaults are directly translated; bound Defaults are emitted as comments (“unable to translate”). Requires `sudoers_base` or fails.
- **Study notes:** `user_to_cn()` escapes RFC2253-special chars and appends suffixes for duplicate CNs.

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers_merge.c`
- **Purpose:** Merge multiple parsed sudoers sources into one conflict-resolved policy tree.
- **Important symbols/config:** `merge_sudoers()`, `merge_aliases()`, `merge_defaults()`, `merge_userspecs()`, alias renaming (`alias_make_unique`, `alias_rename*`), override/equivalence helpers (`member_*`, `cmndspec_*`, `defaults_*`), `simplify_host_list()`.
- **Dependencies:** alias rbtrees, parse-tree linked lists, conflict logging, host binding metadata (`lhost`/`shost`).
- **Integration role:** Enables multi-file/multi-host conversion with deterministic conflict handling.
- **Risks:** Semantics are complex and order-sensitive (“last match wins”); aggressive simplification/merging may alter readability and can be hard to reason about with negation.
- **Study notes:** Host-associated sources can rewrite `ALL` to specific hosts before dedupe, then later re-collapse to `ALL` when safe.

### `sources/base-system/sudo/plugins/sudoers/cvtsudoers_pwutil.c`
- **Purpose:** Custom passwd/group cache-item constructors for `cvtsudoers` filter-based matching.
- **Important symbols/config:** `cvtsudoers_make_pwitem()`, `cvtsudoers_make_gritem()`, `cvtsudoers_make_gidlist_item()`, `cvtsudoers_make_grlist_item()`, `filters` global.
- **Dependencies:** pwutil cache ABI (`struct cache_item*` variants), filter lists from `cvtsudoers`.
- **Integration role:** Supplies synthetic identity/group data when matching against user-provided filter criteria instead of local NSS.
- **Risks:** Manual packed-memory layout is error-prone; singleton statics (`gidlist_item`, `grlist_item`) are checked but not obviously assigned in this file, which is worth verifying in full call lifecycle.
- **Study notes:** Name and ID filters support `#<id>` syntax; unknown entries return `ENOENT`.

### `sources/base-system/sudo/plugins/sudoers/def_data.c`
- **Purpose:** Generated runtime table of all sudo Defaults metadata and tuple value maps.
- **Important symbols/config:** `sudo_defs_table[]`, tuple arrays (`def_data_lecture`, `def_data_timestamp_type`, etc.).
- **Dependencies:** type flags/macros (`T_FLAG`, `T_LIST`, etc.), i18n macro `N_`.
- **Integration role:** Central schema used throughout sudoers parsing, validation, and formatting (including conversion modules).
- **Risks:** Generated file; manual edits are lost. Table order is ABI-like because index macros in `def_data.h` depend on it.
- **Study notes:** Includes newer controls like intercept/auth/logging and `runcwd`/`runchroot` fields.

### `sources/base-system/sudo/plugins/sudoers/def_data.h`
- **Purpose:** Generated index/macro accessors for `sudo_defs_table` plus tuple enum.
- **Important symbols/config:** `I_*` indices, `def_*` accessor macros, `enum def_tuple`.
- **Dependencies:** `sudo_defs_table` layout in `def_data.c`.
- **Integration role:** Fast, readable access to current Defaults values across sudoers code (`def_authenticate`, `def_lecture`, etc.).
- **Risks:** Any index drift between generated C and header causes silent misreads; must be regenerated together.
- **Study notes:** Tuple enum values (e.g., `never/once/always`) are shared across multiple tuple defaults.

### `sources/base-system/sudo/plugins/sudoers/def_data.in`
- **Purpose:** Source template describing all Defaults entries, types, help text, and tuple members for code generation.
- **Important symbols/config:** Declarative blocks (`var_name`, `TYPE`, description, optional tuple values).
- **Dependencies:** Generation pipeline (not shown here) that emits `def_data.c` and `def_data.h`.
- **Integration role:** Canonical editable definition of sudo Defaults schema.
- **Risks:** Quoting/typing mistakes propagate into generated parser/runtime tables; comments explicitly indicate tuple boolean mapping expectations.
- **Study notes:** This is the safest place to add/change Defaults; never patch generated outputs directly.

