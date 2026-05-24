## Chunk Notes: `sources/base-system/util-linux/po-man/cs.po` (262144–524288)

### Purpose
This chunk is part of the Czech gettext catalog for util-linux man pages. It maps English man-page source strings (`msgid`) to Czech translations (`msgstr`) for many tools (`libuuid`, `login-utils`, `lsfd`, `blkid`, `cal`, etc.).

### Important symbols / configuration surfaced in this chunk
- PO mechanics: `msgid`, `msgstr`, `#, fuzzy`, source refs like `#: ../login-utils/login.1.adoc:...`.
- `libuuid` docs: `uuid_parse_range(3)`, `uuid_time(3)`, `uuid_unparse(3)` behavior/limits.
- Login/account tooling options and config keys:
  - `chfn`: `CHFN_RESTRICT`.
  - `login`: `MOTD_FILE`, `MOTD_FIRSTONLY`, `LOGIN_ENV_SAFELIST`, `LOGIN_TIMEOUT`, `LOGIN_RETRIES`, `HUSHLOGIN_FILE`, `ENV_PATH`, `ENV_ROOTPATH`, `ENV_SUPATH`, `LOGIN_SHELL_FALLBACK`, etc.
  - `su` / `runuser`: PAM files, `ALWAYS_SET_PATH`, `FAIL_DELAY`, `--pty` security notes.
- `lsfd` docs: extensive option set (`--filter`, `--summary`, `--counter`, `--json`) and a large typed column schema (`PID`, `FD`, `SOCK.*`, `UNIX.*`, `BPF-*`, `XMODE`, etc.).
- Storage/filesystem docs: `blkid`, `findfs`, `findmnt`, including probing modes, cache/env overrides, and output formats.
- Utility docs: `cal`, `copyfilerange`, `enosys`, `exch`, `fadvise`, `fincore`, `getino`, `getopt`.

### Dependencies
- Build/documentation pipeline depends on gettext PO processing and asciidoc man sources referenced in `#:` paths.
- Content describes runtime dependencies for tools (PAM, `/etc/login.defs`, `/proc`, kernel syscalls, libsmartcols, libblkid), but this file itself is documentation-localization data only.

### Integration role
- Acts as localization input for generated Czech man pages in util-linux packaging.
- Connects many subsystem manuals into one translation catalog, so edits here affect user-facing CLI help/man semantics across authentication, logging, filesystem, and kernel-introspection tools.

### Risks
- High drift risk: many `msgstr` are empty in this chunk; untranslated strings likely fall back to English.
- `#, fuzzy` markers indicate potentially outdated translations after upstream string changes.
- Security-sensitive wording (e.g., `su/runuser` TIOCSTI notes, `sulogin --force`, `login` env handling) can become misleading if stale.
- Large evolving interfaces (`lsfd` column/type docs, `findmnt` options) are prone to partial translation mismatch.

### Study notes
- Prioritize review of fuzzy/empty entries around:
  1. Authentication/session tools (`login`, `su`, `runuser`, `sulogin`).
  2. `lsfd` schema/filters (complex and version-sensitive).
  3. `blkid/findmnt` behavior notes (script-impacting output semantics).
- Cross-check referenced upstream adoc lines when updating translation to avoid semantic regressions in option descriptions and exit-status meanings.
