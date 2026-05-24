## File: `sources/base-system/util-linux/po-man/ar.po` (chunk `2bff4240d1d1-00009-of-00010`)

### Purpose
Arabic gettext catalog segment for util-linux manpages. This chunk localizes documentation strings (not executable logic) for multiple tools, especially `agetty`, `mesg`, `script`, `scriptlive`, `scriptreplay`, `setterm`, `wall`, `write`, `col*`, `column`, `hexdump`, `line`, `more`, `pg`, `rev`, and start of `ul`.

### Important symbols/configuration in this chunk
- Core PO structure: `msgid` (source English), `msgstr` (Arabic translation), source refs like `#: ../term-utils/agetty.8.adoc:...`.
- Formatting-sensitive markers: `#, no-wrap`, inline manpage markup (`*bold*`, `_italics_`), escapes (`\\u`, `\\n`, `\\4{eth0}`, `\\e{red}`, `\` in examples).
- Heavy option/config content documented in text:
  - `agetty` CLI flags, `/etc/login.defs`, `/etc/issue*`, `systemd` credentials.
  - `script*` logging formats (`classic` vs `advanced`), `--log-in/out/io/timing`.
  - `column` table/json/color/tree options and terminal color scheme paths.
  - `hexdump` format language, conversion specifiers, color-unit syntax.

### Dependencies and integration role
- Depends on upstream AsciiDoc manpage sources referenced in comments.
- Used by gettext/manpage localization pipeline so Arabic man output mirrors util-linux option semantics.
- Integrates across many subsystems (`term-utils`, `text-utils`) in one catalog, so consistency here affects broad CLI documentation quality.

### Risks
- **Semantic drift risk**: mistranslating security-relevant notes (`agetty --login-options`, `script --log-in` password capture, `scriptlive` arbitrary command warning).
- **Syntax corruption risk**: altering option tokens, placeholders, escape sequences, or code examples can make docs misleading or unusable.
- **Versioned behavior risk**: strings documenting behavior changes (e.g., util-linux `2.23`, `2.35`, `2.41`) must remain precise.
- **Rendering risk**: RTL Arabic around ASCII options/escapes may reduce readability if punctuation/ordering is inconsistent.

### Study notes
- Validate invariants: every option flag/value/path/placeholder in `msgid` is preserved exactly in `msgstr`.
- Prioritize QA on sections with dense mini-languages (`column --table-*`, `hexdump` format grammar, escape-code lists).
- Check untranslated technical literals intentionally kept in English (`Classic format`, stream IDs like `I/O/H/S`) for consistency across file.
- Run manpage render checks for line-wrapping and code-block integrity in RTL output.
