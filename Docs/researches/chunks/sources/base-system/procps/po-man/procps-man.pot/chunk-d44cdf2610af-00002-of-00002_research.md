## CHUNK: `sources/base-system/procps/po-man/procps-man.pot` (bytes `262144-390081`)

### Purpose
This chunk is a GNU gettext POT template segment for procps manpages, mainly:
- `top(1)` field definitions and interactive command documentation (fields, filters, windows, scrolling/searching, config files, env vars, “stupid tricks”).
- `procps(3)`, `procps_misc(3)`, and `procps_pids(3)` API documentation strings for `libproc2`.

It is source text for localization, not executable logic.

### Important Symbols / Configuration
- Gettext units: `msgid` (source English), empty `msgstr` placeholders.
- Source mapping comments: `#: ../man/top.1:...`, etc., tying strings back to manpage line locations.
- Troff/man escapes and macros embedded in strings (`B<...>`, `I<...>`, `\\*(...`, `\\[oq]...\\[cq]`, `E<lt>...E<gt>`), which must be preserved semantically in translations.
- Documented user/system config artifacts in text:
  - Personal rcfile paths under `$XDG_CONFIG_HOME` or `$HOME/.config/procps/...`
  - System defaults/restrictions in `/etc/topdefaultrc` and `/etc/toprc`
  - Env var `LIBPROC_HIDE_KERNEL`

### Dependencies
- Upstream manpage sources (`../man/top.1`, `../man/procps*.3`) feed this POT.
- Build/localization toolchain expects gettext-compatible formatting and stable msgids.
- Runtime behavior described depends on Linux `/proc`, `libproc2`, terminal capabilities, and optional systemd/utmp data paths (as documented in `procps_misc.3` strings).

### Integration Role
- Central localization interface for procps documentation.
- Bridges manpage authoring and translated man output; translators work here (or via generated PO files), then localized manpages are built from these entries.
- Captures CLI/API contract text that users/developers rely on for `top` and `libproc2` usage.

### Risks
- Breaking troff/gettext escapes during translation can corrupt rendered manpages.
- Terminology drift across related entries (`top` UI commands, API semantics) can create inconsistent docs.
- Relational/filter examples in docs are subtle; mistranslation can invert meaning (especially operators, case sensitivity, scaling caveats).
- This chunk is partial; context for some strings may live outside the byte range.

### Study Notes
- Treat this as documentation data with strict formatting constraints.
- High-value review targets:
  - `top` filtering/search/sort sections (operator semantics and caveats)
  - `libproc2` lifecycle call sequences (`new/ref/unref`, `get/select/reap/sort/reset`)
  - Environment/config file behaviors (`LIBPROC_HIDE_KERNEL`, rcfile locations, secure mode)
- For future analysis, compare with corresponding `../man/*.1`/`*.3` sources to verify macro and punctuation fidelity.
