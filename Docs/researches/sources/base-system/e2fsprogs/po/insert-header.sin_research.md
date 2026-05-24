# Research: sources/base-system/e2fsprogs/po/insert-header.sin

Source group: `group-001562-b12ed3d3ed8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/po/id.po`

- **Purpose**
  - Indonesian (`Language: id`) gettext catalog for `e2fsprogs`, mainly `e2fsck`/`mke2fs`/`tune2fs`/`resize2fs`/related tools.
  - Provides operator-facing diagnostics, prompts, and status text.

- **Important symbols / configuration**
  - PO metadata: `Project-Id-Version: e2fsprogs 1.41.12`, `POT-Creation-Date: 2018-08-18`, `PO-Revision-Date: 2010-05-24`, charset `ISO-8859-1`.
  - Heavy use of e2fsck token expansion system:
    - `@` macros (`@i`, `@b`, `@S`, etc.) expanded via `e2fsck/message.c`.
    - `%` runtime substitutions (`%i`, `%b`, `%Iu`, `%Dn`, etc.) expanded dynamically from fs context.
  - Contains many `#, fuzzy` entries and many empty `msgstr ""` (not fully translated).
  - Includes plural entries (`msgid_plural`) with empty translations in several places.

- **Dependencies**
  - Gettext PO toolchain (`msgfmt`, merge/update workflow).
  - String keys tied directly to source locations across `e2fsck/*`, `misc/*`, `resize/*`, `lib/ext2fs/*`, `lib/support/*`.
  - Correctness depends on exact placeholder/token preservation in translated strings.

- **Integration role**
  - Runtime localization layer for command-line UX and error reporting in Indonesian.
  - Acts as a safety-critical text interface for filesystem repair actions (`Fix`, `Abort`, `Clear journal`, etc.), so translation clarity affects operator decisions.

- **Risks**
  - **Staleness risk**: PO revision is much older than POT date and newer message set; likely incomplete coverage.
  - **Format-token risk**: mistranslated/mismatched specifiers (`%llu` vs `%u`, token casing mistakes like `@G %G`) can break output or mislead users.
  - **Fuzzy/untranslated entries** reduce reliability and consistency in critical recovery paths.
  - Mixed terminology/grammar quality may reduce usability during incident response.

- **Study notes**
  - Prioritize auditing entries marked `fuzzy`, empty `msgstr`, and plural blocks first.
  - Validate all `%` and `@` tokens are preserved exactly and semantically placed correctly.
  - Run `msgfmt -c` (format checks) and compare against current POT to quantify drift.

---

## `sources/base-system/e2fsprogs/po/insert-header.sin`

- **Purpose**
  - `sed` script to insert contents of file `HEADER` immediately before the first PO `msgid` entry.

- **Important symbols / configuration**
  - Trigger block: `/^msgid /{ ... }`.
  - Uses hold-space state as a “first occurrence” flag:
    - `x` swaps pattern/hold.
    - `s/m/m/` + `ta` acts as non-empty test.
    - If first hit (empty hold), executes `r HEADER`.
  - Control flow labels: `:a`, `:b`, branches `bb`.
  - `g; N` sequence preserves current `msgid` line while forcing output after `r HEADER`.

- **Dependencies**
  - POSIX/compatible `sed` behavior with hold space, branching, and `r` command.
  - External file named exactly `HEADER` must exist in execution context.

- **Integration role**
  - Build/maintenance helper in PO pipeline, likely used to inject standardized translator guidance/header block into generated PO/POT files once per file.

- **Risks**
  - If no line matches `^msgid `, header is never inserted.
  - Behavior is sensitive to sed dialect quirks; portability should be verified on target sed implementations.
  - Assumes default sed output mode; altered invocation flags could change results.

- **Study notes**
  - This is a compact state-machine pattern in sed; good candidate for a small regression test with:
    - single `msgid`,
    - multiple `msgid`,
    - no `msgid`,
    - pre-existing header text.

