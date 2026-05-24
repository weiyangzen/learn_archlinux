### File: `sources/gaming/wine/po/el.po` (chunk `00002-of-00002`)

**Purpose**
- Greek (`el`) gettext catalog entries mapping English `msgid` strings to `msgstr` for Wine UI/resources.
- This chunk covers wide surface area: timezone labels (`tzres`), security/network dialogs, VBScript/runtime errors, console/CMD help text, registry tools, Task Manager, Winecfg, Winefile, Wordpad, and many system utilities.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string vs translation; many `msgstr` are empty in this chunk.
- `msgctxt` used for disambiguation and constraints (notably `maximum 31 characters`, accelerator contexts, Yes/No keys).
- `#, fuzzy` flags indicate uncertain/stale translations needing review.
- `#| msgid` shows previous source text for fuzzy-merge history.
- Source references `#:` point to originating `.rc`/`.mc` files and lines.
- Many format/escape tokens must be preserved exactly: `%s`, `%d`, `%08x`, `%1!u!`, `\n`, `\t`, quoted strings.

**Dependencies**
- Depends on Wine resource/message sources under `dlls/*/*.rc`, `dlls/*/*.mc`, `programs/*/*.rc`.
- Depends on gettext PO tooling semantics (fuzzy handling, placeholder safety, context separation).

**Integration role**
- Localization layer for both GUI and CLI outputs across core Wine components.
- Timezone and region names affect control panel/config UI presentation.
- Security and certificate prompts (`urlmon`, `wininet`) affect trust-critical user messaging.
- Command help blocks (`cmd`, `reg`, `xcopy`, etc.) affect shell usability and script debugging.

**Risks observed in this chunk**
- Large untranslated surface (`msgstr ""`) likely causes English fallback and mixed-language UX.
- Fuzzy entries include apparently incorrect carryover translations (example pattern: unrelated Greek text attached to system terms), risking semantic errors.
- Placeholder corruption risk is high due to dense `%...` formatting in CLI/help/error strings.
- Short-context strings (single-key prompts like `Y/N/A`, accelerator letters) can break interaction if mistranslated or duplicated.
- Length-constrained timezone entries (`maximum 31 characters`) risk truncation if translated verbosely.

**Study notes**
- Prioritize review order: security dialogs and destructive confirmations, then CLI error/help strings, then general menu labels.
- For each fuzzy/translated entry, validate placeholder parity and escape parity against `msgid`.
- Treat context-bound short strings (`Yes key`, accelerators, 31-char timezone names) as special QA cases.
- Use strict catalog checks (`msgfmt --check` style validation) before runtime testing in Wine UI/CLI paths.
