## `sources/gaming/wine/po/wine.pot` (chunk 1/2, bytes 0–262144)

### Purpose
- GNU gettext POT template for Wine UI/resource strings.
- Serves as the master catalog (`msgid` source text, empty `msgstr`) used to generate/update per-language `.po` files.
- Aggregates translatable text from many Wine modules (`dlls/*`, `programs/*`, `include/*`).

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: Wine`
  - `Report-Msgid-Bugs-To: https://bugs.winehq.org`
  - `Content-Type: text/plain; charset=UTF-8`
- Core PO constructs:
  - `#: ...` source references (file + line origin).
  - `msgid` original text, `msgstr ""` untranslated slot.
  - `msgctxt` disambiguation keys (e.g., hotkey/object state/unit contexts).
- Format-sensitive tokens:
  - Positional/runtime placeholders: `%s`, `%d`, `%1!d!`, `%1!s!`, `%1`.
  - Escaped newlines and control text (`\n`, `\t`).
  - UI accelerators via `&` (mnemonics), e.g., `&Open`, `E&xit`.
- Content classes visible in this chunk:
  - Generic shell/dialog UI (Open/Save/Print, File menus, Properties).
  - Installer/config flows (MSI, Gecko/Mono installers, control panel applets).
  - Security/certificate/crypto dialogs (`crypt32`, `cryptui`, `urlmon`, `wininet`).
  - Error catalogs (`kernelbase/winerror.mc`, `mferror.mc`, scripting engine errors).
  - Regional/timezone display names (`tzres.rc`).

### Dependencies
- Upstream resource/message sources:
  - `.rc` (Win32 resources), `.mc` (message compiler files), and version metadata.
- Toolchain dependency on gettext-compatible extraction/merge workflows (`xgettext`-style semantics, PO editors, `msgmerge`-style updates).
- Runtime dependency on Wine localization loading that maps module/resource IDs to translated strings.

### Integration role
- Central localization contract across Wine subsystems.
- Decouples translatable text from code/resources while preserving origin traceability via `#:`.
- Enables consistent translation updates when resource files change across many components.

### Risks and pitfalls
- Placeholder corruption risk: translators must preserve `%...` patterns exactly.
- Mnemonic collisions or broken shortcuts if `&` is misplaced/duplicated.
- Context ambiguity for repeated short strings (`Open`, `Close`, `Yes/No`) when `msgctxt` is absent or ignored.
- Structural breakage risk if escaping/line breaks are altered incorrectly.
- Security-sensitive wording (certificate/install warnings) can mislead users if mistranslated.
- This chunk is partial (ends mid-entry), so completeness and cross-entry consistency checks require chunk 2.

### Study notes
- Prioritize review by subsystem using `#:` prefixes (`crypt*`, `shell32`, `msi`, `tzres`, `kernelbase`).
- Treat entries from `.mc` as canonical system error text; verify punctuation/newline retention.
- For timezone and standards lists, consistency matters more than stylistic variation.
- In follow-up chunk, verify continuation integrity (no split/duplicate entries at boundary).
