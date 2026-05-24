## File: `sources/base-system/procps/po-man/pt_BR.po` (chunk 1/2)

- **Purpose**
  - Brazilian Portuguese (`pt_BR`) localization catalog for `procps-ng` man pages.
  - Maps English man-page strings (`msgid`) to translated output (`msgstr`) for commands like `free`, `kill`, `pgrep/pkill/pwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, `ps`, and start of `top`.

- **Important symbols/configuration**
  - PO header metadata:
    - `Project-Id-Version: procps-ng-man 3.3.17rc1`
    - `Language: pt_BR`
    - `Plural-Forms: nplurals=2; plural=(n > 1)`
    - `X-Generator: Gtranslator 3.38.0`
  - Uses gettext PO structure plus formatting-critical markers:
    - `#, no-wrap`, `#, fuzzy`
    - man macro syntax embedded in strings (`B<>`, `I<>`, `E<>`, escape sequences).
  - Source references (`#: ../*.1`, `../*.8`, `../*.5`) tie each translation to upstream man files.

- **Dependencies**
  - GNU gettext-compatible tooling for compile/check.
  - procps-ng manpage generation pipeline (translation consumed during manpage/doc build).
  - Correct troff/man macro rendering depends on preserving markup tokens verbatim.

- **Integration role**
  - Documentation i18n layer for base-system procps utilities; affects localized manual/help content, not binary command behavior.

- **Risks observed in this chunk**
  - Partial/incomplete translation appears in later `ps.1` section (`msgstr ""` on many entries).
  - `#, fuzzy` entries indicate uncertain/outdated mappings.
  - High formatting fragility: malformed macros/escapes can break rendered manpages.
  - Some semantic quality issues are visible (e.g., awkward or inconsistent phrasing; at least one likely unit typo in `--peta` translation text).

- **Study notes (next pass)**
  - Validate with strict checks (`msgfmt --check`, placeholder/macro integrity).
  - Review fuzzy/empty entries in `ps/top` regions for completion.
  - Confirm terminology consistency for technical terms (signals, memory units, process states).
