# Research: sources/base-system/linux-pam/modules/pam_userdb/pam_userdb.8.xml

Source group: `group-003758-b80317bd4fd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_userdb/README.xml`
- **Purpose**: DocBook wrapper that assembles module README content by XIncluding sections from `pam_userdb.8.xml` (name, description, options, examples, author).
- **Important symbols/config**: `<xi:include ... xpointer(id(...))>` ties README structure to XML IDs in the manpage source.
- **Dependencies**: Requires XInclude-capable XML toolchain (used later by Meson `xsltproc` flow).
- **Integration role**: Single-source documentation strategy; avoids duplicating prose between README and manpage.
- **Risks**: Fragile to ID renames in `pam_userdb.8.xml`; broken IDs silently break generated docs.
- **Study notes**: Treat this as an index/composition file, not canonical content.

### `sources/base-system/linux-pam/modules/pam_userdb/create.pl`
- **Purpose**: Helper script to create/populate a Berkeley DB hash from stdin `user pass` pairs.
- **Important symbols/config**:
  - `tie %lusers, 'DB_File', $database, O_RDWR|O_CREAT, 0644, $DB_HASH`
  - Reads from `STDIN`, stores `$lusers{$user} = $pass`.
- **Dependencies**: Perl `DB_File`, Berkeley DB support at runtime.
- **Integration role**: Operational utility for generating credential DB consumed by `pam_userdb.so`.
- **Risks**:
  - Plain whitespace split; passwords with spaces are truncated.
  - No validation/error handling for malformed lines.
  - File mode `0644` may expose password material if plaintext mode is used.
- **Study notes**: Minimal bootstrap tool; production usage should enforce strict file permissions and hashed passwords.

### `sources/base-system/linux-pam/modules/pam_userdb/meson.build`
- **Purpose**: Shared per-module Meson recipe; in this directory it builds/install/docs/tests for `pam_userdb`.
- **Important symbols/config (pam_userdb-relevant)**:
  - `module = fs.name(meson.current_source_dir())` drives module-specific branches.
  - `if module == 'pam_userdb'`: gated by `enable_pam_userdb`, deps add `[libdb, libcrypt]`.
  - `shared_module(... name_prefix: '', install_dir: securedir, link_args: -Wl,--version-script=module.map)`.
  - Doc generation: `README.xml -> README.html -> pam_userdb.txt`; manpage XML validation via `xmllint`.
  - Test hook: `test('dlopen ' + module, tst_dlopen, args: [pam_module])`.
- **Dependencies**: Meson toolchain, `libdb`, `libcrypt`, DocBook tools (`xmllint`, `xsltproc`), helper vars from top-level build.
- **Integration role**: Connects source, symbol export control, docs, install paths, and smoke tests into distro/package build.
- **Risks**:
  - Build disabled silently when `enable_pam_userdb` is false (`subdir_done()`).
  - Requires DB dev libs; missing `libdb` fails module build.
  - Version script must match exported PAM entry points.
- **Study notes**: This file is mostly cross-module logic; for pam_userdb behavior, focus on the `module == 'pam_userdb'` branch plus generic `shared_module`/doc/test sections.

### `sources/base-system/linux-pam/modules/pam_userdb/module.map`
- **Purpose**: Linker version script limiting exported symbols from the shared module.
- **Important symbols/config**:
  - Global exports: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`.
  - `local: *;` hides everything else.
- **Dependencies**: Consumed by linker through Meson `-Wl,--version-script=...`.
- **Integration role**: Enforces PAM plugin ABI surface and reduces accidental symbol leakage.
- **Risks**: Missing/incorrect exports would break PAM loader expectations.
- **Study notes**: Must stay aligned with actual functions in `pam_userdb.c`.

### `sources/base-system/linux-pam/modules/pam_userdb/pam_userdb.8.xml`
- **Purpose**: Canonical DocBook manpage source for module usage and behavior.
- **Important symbols/config**:
  - Options documented: `db=`, `crypt=crypt|none`, `debug`, `dump`, `icase`, `try_first_pass`, `use_first_pass`, `unknown_ok`, `key_only`.
  - Module types: `auth` and `account`.
  - Return values list includes `PAM_AUTH_ERR`, `PAM_USER_UNKNOWN`, etc.
- **Dependencies**: DocBook/XSL toolchain; referenced by `README.xml`.
- **Integration role**: User/admin-facing contract for PAM stack configuration.
- **Risks**: Documentation drift vs implementation (notably `unknown_ok` is documented but not visibly enforced in shown C control flow).
- **Study notes**: Read alongside `_pam_parse` and `user_lookup` in C to confirm real semantics.

### `sources/base-system/linux-pam/modules/pam_userdb/pam_userdb.c`
- **Purpose**: Core PAM module implementing authentication/account checks against DBM/GDBM/Berkeley DB user-password records.
- **Important symbols/config**:
  - Entry points: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`.
  - Parser: `_pam_parse(...)` sets flag bitmask and captures `db=` / `crypt=`.
  - DB abstraction: `db_open/db_fetch/db_firstkey/db_nextkey/db_close` with compile-time backend selection (`gdbm`/`dbm`).
  - Auth token flow: `obtain_authtok()` via `pam_prompt` + `pam_set_item(PAM_AUTHTOK, ...)`.
  - Verification logic: `user_lookup(...)` supports plaintext, `crypt`, `icase`, and `key_only`.
- **Dependencies**:
  - PAM APIs (`pam_modules.h`, `pam_ext.h`), Linux-PAM helpers/macros.
  - DBM/GDBM/Berkeley DB headers/libs.
  - `crypt`/`crypt_r` for hashed password mode.
- **Integration role**: Pluggable auth/account backend in PAM stack for DB-based credentials.
- **Risks**:
  - `debug` and `dump` can log sensitive password/hash data to syslog.
  - `unknown_ok` flag is parsed but not clearly applied in return mapping; potential mismatch with docs.
  - Account check calls `user_lookup(..., pass="")`; semantics depend on mode and may be surprising.
  - DB keys/data are binary-capable but several string ops assume printable/null-terminated behavior for logging/comparison paths.
- **Study notes**:
  - Return convention inside `user_lookup`: `0` match, `1` user not found, `-1` wrong password, `-2` system error.
  - `key_only` mode changes model from value-compare to composite-key existence/scan behavior.
  - Good target for focused tests: `unknown_ok`, `key_only+icase`, `crypt` hash length edge cases.

### `sources/base-system/linux-pam/modules/pam_userdb/pam_userdb.h`
- **Purpose**: Local header defining parse-flag bitmasks and module name macro.
- **Important symbols/config**:
  - Flags: `PAM_DEBUG_ARG`, `PAM_ICASE_ARG`, `PAM_DUMP_ARG`, `PAM_UNKNOWN_OK_ARG`, `PAM_KEY_ONLY_ARG`, `PAM_USE_FPASS_ARG`, `PAM_TRY_FPASS_ARG`.
  - `MODULE_NAME` default `"pam_userdb"`.
- **Dependencies**: Includes `<security/pam_appl.h>`.
- **Integration role**: Shared constants between parser and authentication logic in `pam_userdb.c`.
- **Risks**: Header guard typo style (`_PAM_USERSDB_H`) is unusual but self-consistent; could confuse maintainers.
- **Study notes**: Flag definitions are central for tracing option behavior end-to-end.

### `sources/base-system/linux-pam/modules/pam_userdb/tst-pam_userdb`
- **Purpose**: Tiny shell smoke test wrapper to verify module can be dynamically loaded.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_userdb.so`.
- **Dependencies**: Test harness script `tst-dlopen`, built artifact path `.libs/pam_userdb.so`.
- **Integration role**: Early failure detection for link/ABI/load issues in CI/build tests.
- **Risks**: Only tests loadability; does not validate auth semantics or option behavior.
- **Study notes**: Complement with behavioral tests around DB lookup and PAM return codes.

