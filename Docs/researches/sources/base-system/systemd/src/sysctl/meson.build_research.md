# Research: sources/base-system/systemd/src/sysctl/meson.build

Source group: `group-008838-427037cf2743`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/sysctl/meson.build`

### Purpose
Build-system registration for the `systemd-sysctl` executable.

### Important symbols/configuration
- `executables += [ ... ]`: appends one build target.
- `libexec_template + { ... }`: uses shared systemd executable template.
- Target fields:
- `'name': 'systemd-sysctl'`
- `'public': true` (installed/visible as a public tool)
- `'sources': files('sysctl.c')`

### Dependencies
- Implicitly depends on Meson variables/macros defined elsewhere (`executables`, `libexec_template`).

### Integration role
- Connects `sysctl.c` into systemd’s build graph so the runtime/service can invoke `systemd-sysctl`.

### Risks
- Minimal logic here; risk is mostly misconfiguration (wrong template/visibility/source path) causing build or install issues.

### Study notes
- Useful entry point for tracing packaging/install behavior of `systemd-sysctl` in the broader systemd build.


## FILE: `sources/base-system/systemd/src/sysctl/sysctl.c`

### Purpose
Implements `systemd-sysctl`: parse sysctl config (files, inline args, credentials), merge/override rules deterministically, and apply kernel sysctl values with configurable failure policy.

### Important symbols/configuration
- Global CLI/runtime state:
- `arg_prefixes`, `arg_cat_flags`, `arg_strict`, `arg_inline`, `arg_pager_flags`.
- Core data model:
- `SysctlOption { key, value, ignore_failure }`
- `OrderedHashmap` keyed by normalized sysctl key; value destructor via `sysctl_option_hash_ops`.
- Parsing/application flow:
- `parse_line()` handles assignments and “negative match” lines (no value, used to block glob application).
- `parse_file()` via `conf_file_read()` over `sysctl.d`.
- `apply_all()` applies explicit keys and globs (`apply_glob_option*()`), respecting overrides.
- Error policy:
- `sysctl_write_or_warn()` centralizes strict vs permissive behavior (`--strict`, per-line `-key=...`, ENOENT handling).
- CLI:
- `--prefix`, `--strict`, `--inline`, `--cat-config`, `--tldr`, `--no-pager`, help/version.

### Dependencies
- Internal systemd helpers: config-file loading, option parser, logging, globbing, path/string/strv utilities, pager/cat output, sysctl write/normalize helpers, ordered hashmap/table infra.
- Kernel interface via `/proc/sys` semantics through `sysctl_write()` and glob expansion under `/proc/sys/...`.

### Integration role
- Runtime agent for `systemd-sysctl.service` behavior (manpage link printed in `help()`).
- Merges multiple config sources:
- Explicit file args or inline lines.
- Default enumerated `sysctl.d/*.conf`.
- Credential-injected extra config (`sysctl.extra`).

### Risks
- Glob handling is subtle:
- Prefix-filtered globs may collapse to non-glob and be written directly.
- Negative-match entries rely on `value == NULL`; accidental formatting can change semantics.
- Precedence/override behavior depends on parse order and hashmap replacement.
- Non-strict mode may hide operational issues by downgrading failures to debug/warning.
- Privilege/container environments can yield partial application (intended, but easy to misinterpret).

### Study notes
- Key control points to inspect first:
- `parse_line()` for syntax/precedence semantics.
- `apply_glob_option_with_prefix()` for glob+prefix edge cases.
- `sysctl_write_or_warn()` for failure policy.
- Useful mental model:
- Parse into normalized key map -> later apply in insertion order, with explicit keys suppressing glob-derived writes.

