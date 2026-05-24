# Research: sources/base-system/sudo/lib/util/regress/corpus/seed/sudo_conf/sudo.conf.2

Source group: `group-008280-a20520008d59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/lib/util/regress/corpus/seed/sudo_conf/sudo.conf.1`
- **Purpose**: Baseline “default template” seed where every directive is commented out; useful for testing parser behavior with comments-only config and implicit defaults.
- **Important symbols/config**: `Plugin`, `Path`, `Set`, `Debug` syntax is documented but inactive; explicitly documents fallback rule “sudoers plugin used if no `Plugin` lines”.
- **Dependencies**: References runtime components only in comments (`sudoers.so`, `ssh-askpass`, `sudo_noexec.so`, plugin dir, debug log paths), so no active runtime dependency from this seed content.
- **Integration role**: Acts as a control sample in `regress/corpus/seed/sudo_conf` to verify tokenization/comment handling and default-resolution paths in sudo.conf parsing logic.
- **Risks**: If tests accidentally treat commented examples as active directives, results become false positives; also useful to catch comment-stripping/parser edge cases.
- **Study notes**: Use as “null config” comparator against `.2`/`.3` to isolate effects of enabling directives.

### FILE: `sources/base-system/sudo/lib/util/regress/corpus/seed/sudo_conf/sudo.conf.2`
- **Purpose**: Fully activated variant of the template, likely exercising normal directive parsing and value loading across major sudo.conf knobs.
- **Important symbols/config**:
  - Active plugin lines: `sudoers_policy`, `sudoers_io`, `sudoers_audit` from `sudoers.so`.
  - Active paths: two `Path askpass` entries, `devsearch`, `noexec`, `plugin_dir`.
  - Active settings: `disable_coredump false`, `group_source static`, `probe_interfaces false`.
  - Active debug outputs for `sudo` and `sudoers.so` with `all@debug`.
- **Dependencies**: Requires plugin shared object resolution, askpass binaries, device tree paths, preload library (`sudo_noexec.so`), writable log targets.
- **Integration role**: Provides a broad “everything-on” parse case for regression/fuzz corpus, including repeated key usage (`Path askpass` twice) and boolean/string option parsing.
- **Risks**: Duplicate `Path askpass` can expose precedence/override ambiguity; enabling full debug can generate noisy logs in real runs; `disable_coredump false` weakens hardening.
- **Study notes**: Good file for testing directive multiplicity semantics and last-one-wins vs multi-value behavior.

### FILE: `sources/base-system/sudo/lib/util/regress/corpus/seed/sudo_conf/sudo.conf.3`
- **Purpose**: Expanded activated variant with additional directives (`Path sesh`, `Set max_groups`) and different security/perf choices from `.2`.
- **Important symbols/config**:
  - Same core plugin/path/debug directives as `.2`.
  - Adds `Path sesh /usr/local/libexec/sudo/sesh` (SELinux support hook).
  - Changes settings: `disable_coredump true`, `group_source dynamic`, `max_groups 8`, `probe_interfaces true`.
- **Dependencies**: Same as `.2` plus `sesh` binary availability; behavior depends on group database lookups and network interface probing.
- **Integration role**: Variation seed for parser/regression coverage of extra keys and non-default value combinations, including numeric parsing (`max_groups`).
- **Risks**: `group_source dynamic` + low `max_groups` may stress group resolution paths; `probe_interfaces true` can add latency on hosts with many virtual NICs; strict path assumptions may fail on nonstandard layouts.
- **Study notes**: Compare directly with `.2` to study config-surface deltas affecting hardening (`disable_coredump`), identity resolution (`group_source`/`max_groups`), and runtime probing cost.

