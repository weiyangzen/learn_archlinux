# Research: sources/base-system/gawk/po/pt.gmo

Source group: `group-002158-bb03a741a60b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/po/pt.gmo`

- **Purpose**: Compiled gettext catalog (`.gmo/.mo`) for gawk’s Portuguese (`pt`) UI/runtime messages.
- **Important symbols/configuration**:
  - Catalog metadata embedded in binary: `Project-Id-Version: gawk 5.3.66`, `Language: pt`, `Plural-Forms: nplurals=2; plural=(n != 1);`, UTF-8 charset.
  - Contains translated strings for CLI help, parser/runtime diagnostics, debugger commands, extension errors, and POSIX compatibility warnings.
- **Dependencies**:
  - Built from `pt.po` via `msgfmt`.
  - Loaded by gettext/libintl at runtime based on locale (`LANG/LC_MESSAGES`).
- **Integration role**:
  - Runtime localization artifact shipped with gawk package; not source-authored directly.
  - Mirrors source references/messages from core files (`awkgram.y`, `main.c`, `debug.c`, `io.c`, `builtin.c`, extensions, etc.).
- **Risks**:
  - Binary is opaque for review; translation regressions are hard to inspect without decompiling (`msgunfmt`).
  - Drift risk if `.gmo` is stale vs `pt.po`.
  - Manual edits are unsafe; corruption risk.
- **Study notes**:
  - Treat as generated output; verify by regenerating from `pt.po` and diffing checksums/strings.
  - Use `msgunfmt` for audit when debugging locale behavior.

## FILE: `sources/base-system/gawk/po/pt.po`

- **Purpose**: Source translation catalog for Portuguese (Portugal) for gawk messages.
- **Important symbols/configuration**:
  - Header tracks translation state: `POT-Creation-Date: 2026-02-22`, `PO-Revision-Date: 2026-02-11`, translator/team, UTF-8, plural rule (`n != 1`).
  - Uses gettext structure:
    - `#: file:line` source mapping (e.g., `awkgram.y`, `debug.c`, `io.c`, `main.c`).
    - `#, c-format` entries with printf placeholders requiring strict placeholder fidelity.
    - Translator guidance comments (e.g., keep `[q]` literal).
    - Obsolete history in `#~` entries.
- **Dependencies**:
  - Upstream gawk POT/template updates; gettext toolchain (`msgmerge`, `msgfmt`, `msgfmt --check`).
  - Direct source for generating `pt.gmo`.
- **Integration role**:
  - Single authoritative Portuguese localization source for build-time compilation and runtime UX text.
- **Risks**:
  - **Formatting/placeholder correctness risk** in some entries (high impact for runtime output), e.g. malformed translation for `debug.c:1997` (`" at `%s':%d"` → `" em 2%s\":%d"`).
  - **Linguistic/typo quality issues** present (examples visible in file: `fafalhou`, `correespondência`, `awl antigo`, `flutuanterequerem`).
  - Duplicate header key (`X-Bugs`) appears twice.
  - Any placeholder mismatch in `c-format` strings can cause incorrect output or checks to fail.
- **Study notes**:
  - Run `msgfmt --check --check-format` on this file.
  - Prioritize review of `c-format` and debugger-path strings first (highest breakage risk).
  - Then run consistency pass for typos/terminology; keep terminology stable (`matriz`, `cadeia`, `túnel`, etc.).

