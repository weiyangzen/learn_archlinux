# Research: sources/base-system/linux-pam/modules/pam_env/tst-pam_env-retval.c

Source group: `group-003722-86ee8f997cb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_env/README.xml`
- **Purpose:** DocBook wrapper used to generate module README text/html by reusing manpage fragments.
- **Important symbols/config:** `xi:include` pulls `pam_env-name`, `pam_env-description`, `pam_env-options` from `pam_env.8.xml`, plus examples from `pam_env.conf.5.xml`.
- **Dependencies:** DocBook/XInclude tooling (`xmllint`, `xsltproc`) via build system.
- **Integration role:** Keeps README aligned with canonical manpage sections instead of duplicating prose.
- **Risks:** Broken IDs in referenced XML fragments will fail doc generation.
- **Study notes:** Real behavior docs live in `pam_env.8.xml` and `pam_env.conf.5.xml`; this file is composition glue.

### `sources/base-system/linux-pam/modules/pam_env/environment`
- **Purpose:** Vendor/default template for `/etc/environment`-style key/value pairs.
- **Important symbols/config:** Only comments; expected syntax is one `KEY=VAL` per line.
- **Dependencies:** Parsed by `pam_env` `envfile` parser.
- **Integration role:** Installed by Meson as default environment config payload.
- **Risks:** Empty by default, so no variables are added unless admin edits it.
- **Study notes:** Parsing rules (comments, `export`, quoting behavior) are implemented in `pam_env.c`, not here.

### `sources/base-system/linux-pam/modules/pam_env/meson.build`
- **Purpose:** Shared per-module build script; when directory name is `pam_env`, it builds the PAM module, docs, tests, and installs config files.
- **Important symbols/config:**
  - `module = fs.name(...)` drives module-specific branches.
  - For `pam_env`: adds `libeconf` dep; installs `pam_env.conf` and `environment`.
  - Builds `shared_module(...)` with `module.map` version script.
  - Generates manpages/README from XML via `xsltproc`.
  - Registers tests: `dlopen` and optional `tst-<module>-retval`.
- **Dependencies:** `libpam_internal_dep`, `libpam_dep`, `libeconf` (for `pam_env`), DocBook tools, Meson test harness.
- **Integration role:** Central build/install contract for module binary + documentation + shipped defaults.
- **Risks:** Conditional logic is broad and cross-module; edits can regress unrelated modules. `libeconf` gating changes runtime config-merge behavior.
- **Study notes:** For `pam_env` behavior differences, compare `USE_ECONF` vs non-`USE_ECONF` code paths in `pam_env.c`.

### `sources/base-system/linux-pam/modules/pam_env/module.map`
- **Purpose:** Linker version script controlling exported symbols.
- **Important symbols/config:** Exports PAM entry points (`pam_sm_*`), hides everything else with `local: *;`.
- **Dependencies:** Passed via `-Wl,--version-script` in Meson.
- **Integration role:** Ensures only PAM ABI hooks are visible from `pam_env.so`.
- **Risks:** Missing/incorrect exported hook names can break module loading or type dispatch.
- **Study notes:** Exports include hooks that intentionally return errors/ignore for unsupported stack types.

### `sources/base-system/linux-pam/modules/pam_env/pam_env.8.xml`
- **Purpose:** Primary administrator manpage for `pam_env.so`.
- **Important symbols/config:**
  - Options: `debug`, `conffile=`, `envfile=`, `readenv=`, `user_envfile=`, `user_readenv=`.
  - Documents file precedence with conditional variants (`with_vendordir`, `with_econf`).
  - Notes `user_readenv` is deprecated since 1.5.0.
  - States `pam_authenticate` path returns `PAM_IGNORE`; effective work occurs on `setcred`/`open_session`.
- **Dependencies:** DocBook profiling conditions + install-time vendor directory substitutions.
- **Integration role:** Defines expected module semantics and security caveats for stack ordering (“last on stack” guidance).
- **Risks:** Complex conditional prose can drift from actual compiled feature set (`USE_ECONF`, vendordir).
- **Study notes:** Use this with code to verify return-code expectations and file lookup precedence.

### `sources/base-system/linux-pam/modules/pam_env/pam_env.c`
- **Purpose:** Core module implementation: parse config/env files, expand variables, and mutate PAM environment.
- **Important symbols/config:**
  - `VAR` struct: `name`, `value`, `defval`, `override`.
  - Defaults: `DEFAULT_CONF_FILE`, `DEFAULT_ETC_ENVFILE`, `DEFAULT_USER_ENVFILE`, read toggles.
  - `_pam_parse`: module arg parsing.
  - `_parse_line` + `_check_var`: parse `pam_env.conf` grammar and choose define/undefine action.
  - `_expand_arg`: supports `${ENV}` and `@{PAM_ITEM}`/`@{HOME}`/`@{SHELL}` expansion with escaping.
  - `USE_ECONF` path: `econf_read_file` supports merged vendor/sysconf dirs and directory input.
  - Non-econf path: line-by-line parser via `pam_line`.
  - `handle_env`: main flow for `pam_sm_setcred` and `pam_sm_open_session`; optional user file read with dropped privileges.
- **Dependencies:** PAM APIs (`pam_putenv`, `pam_getenv`, `pam_get_item`), `pam_modutil` privilege helpers, optional `libeconf`, libc/syslog.
- **Integration role:** Runtime engine behind documented behavior; invoked via exported PAM hooks.
- **Risks:**
  - Environment mutation affects downstream modules; ordering is security-sensitive.
  - `user_readenv` is deprecated and potentially unsafe by design.
  - Parser is permissive in places (logs and skips bad lines), so misconfig can fail partially.
  - Multiple conditional paths (`USE_ECONF`, vendordir) complicate reproducibility across builds.
- **Study notes:** Return normalization is important: some missing-file cases become `PAM_SUCCESS` in env parsing, while config parsing may bubble non-success.

### `sources/base-system/linux-pam/modules/pam_env/pam_env.conf`
- **Purpose:** Example/default `pam_env.conf` with extensive inline rationale and commented sample rules.
- **Important symbols/config:** Grammar reminder: `VARIABLE [DEFAULT=...] [OVERRIDE=...]`; demonstrates `${...}`, `@{...}`, escaping (`\$`, `\@`), multiline `PATH`.
- **Dependencies:** Consumed by `_parse_line`/`_expand_arg` in `pam_env.c`.
- **Integration role:** Administrator starting point; shipped into vendor security config location.
- **Risks:** Most lines are commented; admins may assume defaults are active when they are not.
- **Study notes:** Historical comments explain why module returns `PAM_IGNORE` for auth but sets env during credential/session stages.

### `sources/base-system/linux-pam/modules/pam_env/pam_env.conf.5.xml`
- **Purpose:** Manpage for config formats: `pam_env.conf` and `environment`.
- **Important symbols/config:**
  - Formalizes DEFAULT/OVERRIDE semantics.
  - Documents `${...}` env and `@{...}` PAM item expansion, including special `@{HOME}`/`@{SHELL}` behavior.
  - Includes practical examples matching shipped sample config.
- **Dependencies:** DocBook build chain; profile conditions for vendordir variants.
- **Integration role:** Canonical operator reference for syntax that `pam_env.c` parses.
- **Risks:** If parser behavior changes (especially escaping/quoting), docs may lag.
- **Study notes:** Good quick reference when debugging config line behavior without reading C.

### `sources/base-system/linux-pam/modules/pam_env/tst-pam_env`
- **Purpose:** Minimal smoke test script.
- **Important symbols/config:** Executes `../../tests/tst-dlopen .libs/pam_env.so`.
- **Dependencies:** Built shared object location and common `tst-dlopen` harness.
- **Integration role:** Verifies module can be dynamically loaded.
- **Risks:** Only checks loadability, not functional semantics.
- **Study notes:** Complemented by richer retval test in C.

### `sources/base-system/linux-pam/modules/pam_env/tst-pam_env-retval.c`
- **Purpose:** Behavioral/return-code test coverage for `pam_env`.
- **Important symbols/config:**
  - Creates temporary PAM service files and config/env fixtures.
  - Validates outcomes for missing `conffile`, with and without `pam_permit`.
  - Checks actual exported environment values after `pam_open_session`.
  - Under `USE_ECONF && VENDORDIR`, tests directory-based merge lookup for both env and conf.
- **Dependencies:** PAM test APIs (`pam_start_confdir`, `pam_open_session`, `pam_getenvlist`), test assertion framework, compile-time macros (`VENDORDIR`, `USE_ECONF`, `LTDIR`).
- **Integration role:** Encodes expected semantics for stack return mapping and config precedence.
- **Risks:** Coverage is scenario-based; does not exhaust malformed syntax or all escape/quote edge cases.
- **Study notes:** Best executable spec for nuanced behavior differences between missing files, empty files, and directory-based econf mode.

