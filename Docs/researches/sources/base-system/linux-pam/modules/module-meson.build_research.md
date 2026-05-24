# Research: sources/base-system/linux-pam/modules/module-meson.build

Source group: `group-003715-348c96c0da35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/modules/meson.build`

### Purpose
Build graph entrypoint for PAM modules: it enumerates module subdirectories and delegates actual per-module build/install logic to each subdir.

### Important Symbols / Configuration
- Repeated `subdir('pam_*')` calls define the authoritative module inclusion list.
- Order is explicit and stable in this file; any add/remove of a module happens here.

### Dependencies
- No direct library/tool dependencies declared in this file.
- Depends structurally on each listed subdirectory existing and containing a Meson definition (typically the shared `module-meson.build` pattern in each module dir).

### Integration Role
- Acts as the module registry for the `linux-pam` Meson build.
- Connects top-level build orchestration to every module-specific unit (`pam_unix`, `pam_env`, `pam_selinux`, etc.).

### Risks
- Missing/renamed module directory will break configure/build at `subdir(...)` resolution time.
- Module enablement is not controlled here; all listed subdirs are entered, so gating must be correct in lower-level Meson files.
- List maintenance risk: forgetting to add a new module here silently omits it from the build.

### Study Notes
- Treat this as the “index” file; when auditing module coverage, diff this list first.
- Cross-check with packaging expectations to ensure all intended modules are registered.

---

## `sources/base-system/linux-pam/modules/module-meson.build`

### Purpose
Shared per-module Meson recipe that:
1. Builds each `pam_<name>.so` plugin (with module-specific source/deps/gates),
2. Generates/installs man pages and README-derived docs,
3. Installs module-specific config files/helpers,
4. Defines module-focused tests.

### Important Symbols / Configuration
- Module identity:
  - `module = fs.name(meson.current_source_dir())`
- Core build defaults:
  - `pam_module_src = [module + '.c']`
  - `pam_module_deps = [libpam_internal_dep, libpam_dep]`
  - `pam_module_c_args = []`
- Feature/system gates via `subdir_done()`:
  - `enable_pam_keyinit`, `enable_pam_lastlog`, `enable_pam_unix`, `enable_pam_userdb`
  - capability checks in `cdata` (`HAVE_UNSHARE`, `HAVE_RUSEROK`, `HAVE_QUOTACTL`, etc.)
  - dependency presence checks (`libselinux.found()`)
- Link/export control:
  - `module.map` + `-Wl,--version-script=...`
- Install path/config macros:
  - compile-time defines like `LIMITS_FILE_DIR`, `MKHOMEDIR_HELPER`, `PWHISTORY_HELPER`, `CHKPWD_HELPER`, `UPDATE_HELPER`, `SEPERMIT_LOCKDIR`
- Documentation pipeline:
  - XML validation (`xmllint` + RelaxNG)
  - XSLT conversion (`xsltproc`) to manpages and README HTML/text
- Tests:
  - generic `dlopen` test per module
  - optional `tst-<module>-retval` if source exists
  - extra `hmacfile` test for non-OpenSSL `pam_timestamp`
  - nested test subdir for `pam_filter/upperLOWER`

### Dependencies
- Core: `libpam_internal_dep`, `libpam_dep`.
- Conditional libs/tools by module: `libaudit`, `libeconf`, `logind_dep`, `libutil`, `libselinux`, `libcrypt`, `libtirpc`, `libnsl`, `libdb`, `libcrypto`, `libpwaccess`.
- Doc toolchain: `prog_xmllint`, `prog_xsltproc`, `docbook_rng`, stylesheets/params (`custom_man_xsl`, `txt_stylesheet`, `stringparam_*`), plus `browser` via `redir_exe` for text doc conversion.

### Integration Role
- This is the central policy layer for module variability: one file encodes most module-specific compile/link/install/test behavior.
- It ties module source layout to distro/runtime artifacts:
  - shared PAM plugins in `securedir`,
  - helper binaries in `sbindir`,
  - config in vendor/system config dirs,
  - docs/manpages in standard doc/man install trees.

### Risks
- High coupling: many module conditionals in one file increase regression risk when changing shared variables or install paths.
- Silent omission risk: `subdir_done()` can skip modules based on environment/features; downstream users may miss expected modules without obvious warning.
- Dependency matrix fragility: module behavior varies with `libselinux`, OpenSSL mode, audit/logind availability; CI needs broad feature coverage.
- Doc build strictness (`xmllint check: true`) can fail builds due to doc issues, not code issues.
- Helper path macros must stay aligned with actual installed helper binaries to avoid runtime failures.

### Study Notes
- For any module issue, trace in this order:
  1. Gate conditions (`enable_*`, `cdata`, `.found()`),
  2. `pam_module_src` mutation,
  3. dependency additions,
  4. helper/config installation blocks,
  5. module-specific tests.
- `module.map` version-script is critical for exported symbol discipline; inspect alongside ABI-related changes.
- `pam_unix`, `pam_timestamp`, `pam_namespace`, `pam_pwhistory` are complexity hotspots due to extra sources/helpers/conditional behavior.

