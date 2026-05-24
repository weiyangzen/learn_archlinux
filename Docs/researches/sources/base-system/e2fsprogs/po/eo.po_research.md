# Research: sources/base-system/e2fsprogs/po/eo.po

Source group: `group-001556-e98e8b357754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/eo.po`

**Purpose**
- Esperanto (`eo`) gettext catalog for `e2fsprogs` user-facing text (mainly `e2fsck`, plus `misc/*`, `resize/*`, `lib/ext2fs` errors).
- Localizes diagnostics, prompts, usage/help, and recovery guidance for filesystem tools.

**Important Symbols / Configuration**
- PO header metadata:
  - `Project-Id-Version: e2fsprogs-1.42.12-pre2`
  - `POT-Creation-Date: 2018-08-18`
  - `PO-Revision-Date: 2014-08-31` (older than POT; indicates drift risk)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Custom expansion model documented in translator comments:
  - `@`-expansion tokens (from `e2fsck/message.c`) like `@i` (inode), `@b` (block), `@d` (directory), etc.
  - `%` runtime substitutions (`%i`, `%b`, `%D*`, `%I*`, `%m`, etc.), including two-character forms and special `%B`.
- Format-sensitive flags used throughout: `c-format`, `no-c-format`, `fuzzy`.
- Large set of `fuzzy` and empty `msgstr ""` entries remain, especially for newer strings.

**Dependencies**
- Depends on GNU gettext toolchain (`msgfmt`, runtime locale loading).
- Coupled to source msgids across many modules (`e2fsck/*.c`, `misc/*.c`, `resize/*.c`, `lib/ext2fs/ext2_err.c`, `lib/support/*.c`).
- Correctness depends on exact placeholder/token preservation in translations.

**Integration Role**
- Compiles into locale `.mo` and is loaded at runtime when locale is Esperanto.
- Directly affects operator decisions during fsck/repair flows (prompts like fix/abort/continue, corruption warnings, recovery instructions).

**Risks**
- Placeholder/token mismatches (`@`/`%`/`c-format`) can produce broken output or incorrect runtime formatting.
- Staleness: PO revision predates many POT strings; untranslated/fuzzy entries degrade UX and can fall back to English.
- High impact messaging domain (filesystem repair): ambiguous translation can cause wrong user choices.
- A few translated lines show wording/consistency issues; these should be QA-reviewed before relying on localized repair prompts.

**Study Notes**
- Prioritize audit of:
  - all `#, fuzzy` entries,
  - all empty `msgstr`,
  - all `c-format` entries for placeholder parity.
- Validate with `msgfmt --check --check-format`.
- Reconcile against current upstream POT and re-run translation QA focused on `e2fsck/problem.c` messages (most safety-critical and expansion-heavy).

