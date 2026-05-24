# Research: sources/base-system/iproute2/bash-completion/devlink

Source group: `group-003310-3e9b04296e7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/bash-completion/devlink`

**Purpose**
- Provides context-aware Bash completion for `devlink(8)` across many object trees (`dev`, `port`, `sb`, `resource`, `region`, `health`, `trap`, `lc`, etc.).
- Mixes static keyword completions with runtime discovery from live `devlink` output (often JSON).

**Important symbols / configuration**
- Entry point: `_devlink`, registered via `complete -F _devlink devlink`.
- Dynamic command discovery: `_devlink_get_optional_commands` parses `devlink <object> help`.
- Runtime value resolution: `_devlink_direct_complete` dispatches to many modes (`dev`, `port`, `param_name`, `trap_group`, `snapshot`, etc.).
- Subcommand-specific handlers: `_devlink_dev_*`, `_devlink_port_*`, `_devlink_sb`, `_devlink_region`, `_devlink_health`, `_devlink_trap_*`.
- Uses Bash completion globals/functions: `_init_completion`, `_get_comp_words_by_ref`, `_filedir`, `__ltrim_colon_completions`, `COMPREPLY`, `words`, `cword`, `prev`.

**Dependencies**
- External commands: `devlink`, `jq`, `ip`, `sed`, `cut`.
- Bash features: associative arrays (`local -A`) and array slicing; requires modern Bash.
- `bash-completion` framework helpers.

**Integration role**
- Shell UX layer for iproute2’s `devlink`, mapping CLI grammar to guided completion and reducing invalid argument entry.
- Follows iproute2 pattern: parse native `help` + query live system state.

**Risks**
- Heavy reliance on positional indexes (`words[n]`, `cword`) is fragile if CLI syntax evolves.
- Runtime completions can be slow on large systems due to frequent subprocess calls.
- Silent failure (`2>/dev/null`) can hide missing deps (notably `jq`) and degrade completion quality without clear signal.
- De-dup logic uses regex-style substring matching (`[[ $filter_options =~ $opt ]]`), which can mis-handle partial token overlaps.

**Study notes**
- Best read flow: `_devlink` dispatcher -> `_devlink_direct_complete` -> object-specific handlers.
- Inspect “seen settings” patterns (`eswitch set`, `trap group set`, `trap policer set`) for reusable idempotent option-completion style.
- `resource path` builder is the most complex parser; useful example of deriving hierarchical completion from textual tree output.

---

### `sources/base-system/iproute2/bash-completion/dpll`

**Purpose**
- Implements Bash completion for `dpll(8)` objects: `device`, `pin`, `monitor`.
- Supports filter-like key/value argument completion and nested keyword context for `pin set`.

**Important symbols / configuration**
- Entry point: `_dpll`, with `complete -F _dpll dpll`.
- Dynamic command discovery: `_dpll_get_optional_commands` from `dpll <object> help`.
- Dynamic value retrieval: `_dpll_direct_complete` (`device_id`, `pin_id`, `module_name`) via `dpll -j ... | jq`.
- Object handlers: `_dpll_device`, `_dpll_pin`, `_dpll_monitor`.
- Nested-context logic in `_dpll_pin set` determines whether to suggest top-level keys vs nested keys (`direction/prio/state` after `parent-device`, etc.).

**Dependencies**
- External: `dpll`, `jq`, `sort`, `sed/cut` indirectly in helper.
- Bash-completion APIs and completion globals (`_init_completion`, `_get_comp_words_by_ref`, `COMPREPLY`, `words`, `cword`, `prev`).

**Integration role**
- Companion completion script aligned with newer iproute2 tooling for DPLL management.
- Bridges JSON status data to interactive shell suggestions for IDs and module names.

**Risks**
- Correctness depends on JSON schema keys (e.g., `.device[]."module-name"`); upstream schema drift will break completions.
- `pin set` case has dense branching; easy to regress nested-context behavior when new keywords are added.
- As with other scripts, failures are mostly suppressed, so missing `jq`/command issues appear as empty completion.

**Study notes**
- Good compact example of object-command dispatcher design.
- Nested-context scan loop in `_dpll_pin set` is the key logic to understand for extending advanced argument grammars.
- Compare against `devlink` script for shared conventions and divergence in complexity.

---

### `sources/base-system/iproute2/bash-completion/tc`

**Purpose**
- Large, grammar-aware completion for `tc(8)` covering global options, major commands (`qdisc`, `class`, `filter`, `action`, `monitor`, `exec`), and many qdisc/filter/action sub-grammars.
- Encodes domain-specific option sets that are not trivially discoverable from runtime help output.

**Important symbols / configuration**
- Top-level kind sets: `QDISC_KIND`, `FILTER_KIND`, `ACTION_KIND`.
- Core helper primitives:
  - `_tc_once_attr`, `_tc_once_attr_from`: suggest token once.
  - `_tc_one_of_list`, `_tc_one_of_list_from`: mutually-exclusive group suggestions.
  - `_tc_expand_units`: appends unit suffixes to numeric prefix.
  - `_tc_direct_complete`: generic direct value completion for common keys (`dev`, `protocol`, `rate`, etc.).
- Feature-specific engines:
  - `_tc_qdisc_options`, `_tc_filter_options`, `_tc_action_options`, `_tc_bpf_options`, `_tc_exec_options`.
  - `_tc_filter_action_options` handles recursive multi-`action` chains.
- Entry point: `_tc`, registered by `complete -F _tc tc`.

**Dependencies**
- External: `tc`, `ip`, `objdump`, `sed`, `cut`.
- Bash-completion helpers: `_init_completion`, `_filedir`, `_available_interfaces`.
- Relies on Bash extended pattern matching/globbing forms in conditions.

**Integration role**
- Primary interactive guide for the most complex iproute2 CLI, reducing syntax burden for qdisc/class/filter/action composition.
- Encodes tc semantic rules directly in completion logic (units, exclusivity, nesting, BPF file/section handling).

**Risks**
- High maintenance surface: static option tables can lag kernel/iproute2 feature growth.
- Recursive and index-based parsing is intricate; small edits can cause subtle completion regressions.
- Performance can degrade with repeated subprocess calls (`tc show`, `objdump`) in large environments.
- Some completion accuracy depends on command-line ordering assumptions.

**Study notes**
- Read `_tc` main flow first (documented 1–5 logic), then dive into helper families.
- `_tc_filter_action_options` recursion is the most important advanced pattern.
- Unit expansion and once-only token helpers are reusable building blocks for other complex completion scripts.

