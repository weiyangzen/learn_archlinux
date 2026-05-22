# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-7f28c3b373f7-00001-of-00002`
- Source: `sources/base-system/e2fsprogs/po/cs.po`
- Byte range: `0-262144`

## Scope And Boundary Notes

- This chunk is the first half of a GNU gettext `.po` file containing Czech localizations for e2fsprogs user-facing text.
- The chunk starts at byte `0`, so file header metadata and translator guidance comments are fully visible.
- The chunk ends mid-entry and does not end with a newline; the final visible fragment is:
  - `#: lib/ext2fs/ext2_err.c:77`
  - `msgid "The inode is from a bad block in the inode ta`
- Therefore this chunk is structurally incomplete at the tail and must be paired with `chunk-...-00002-of-00002` for full per-file interpretation.

## Visible Config And Data Structures

## PO header metadata (visible)

- `Project-Id-Version: e2fsprogs 1.47.3-rc1`
- `POT-Creation-Date: 2025-05-28 08:29-0400`
- `PO-Revision-Date: 2025-06-03 21:14+02:00`
- `Last-Translator: Petr Pisar <petr.pisar@atlas.cz>`
- `Language: cs`
- `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`

## Embedded translator contract comments

The opening comments define critical runtime formatting rules for `e2fsck/problem.c` messages:

- `@`-expansion semantics used by `e2fsck/message.c` (tokens like `@i`, `@b`, etc.).
- `%`-style dynamic expansion table specific to e2fsck (`%i`, `%b`, `%Iu`, `%Dn`, `%P`, `%Q`, etc.).
- Explicit warning that positional format ordering like `%2$i` is not supported for `%i`, `%b`, `%N` in this domain.

This is a non-code but high-impact configuration contract between translations and message rendering logic.

## PO schema elements observed in this chunk

- Source references via `#:` comments (file:line anchors).
- Format flags via `#, c-format` and `#, no-c-format`.
- `msgid`/`msgstr` entries.
- Plural entries via `msgid_plural` and `msgstr[0..2]`.

## Quantitative snapshot (chunk-local)

- Chunk bytes: `262144`
- Chunk lines: `8337`
- `msgid` lines: `1517`
- `msgstr` lines: `1497`
- `msgid_plural` lines: `19`
- `msgstr[n]` plural lines: `57`
- `#, c-format` flags: `556`
- `#, no-c-format` flags: `108`
- `msgstr ""` lines: `170` (includes header start and multi-line string starts; not necessarily untranslated defects)
- Unique referenced source files (`#:` normalized by path): `47`

Top referenced source files (by `#:` occurrence in this chunk):

- `e2fsck/problem.c` (441)
- `misc/mke2fs.c` (211)
- `misc/tune2fs.c` (181)
- `e2fsck/unix.c` (121)
- `misc/e2image.c` (69)
- `lib/ext2fs/ext2_err.c` (67; ends mid-entry in this chunk)

Top directory distribution from references:

- `e2fsck`: 745
- `misc`: 792
- `resize`: 71
- `lib`: 69

## Visible APIs / CLI / Behavioral Surface

This file does not define executable APIs directly; it defines localized text contracts consumed by e2fsprogs binaries and libraries.

Visible message domains include:

- `e2fsck` pass flow and repair actions (`Pass 1..5`, prompts like `Fix`, `Clear`, `Abort`, status tokens like `FIXED`, `CLEARED`, `ABORTED`).
- Filesystem operations and diagnostics (`while trying to open %s`, journal recovery text, bitmap/table errors, inode/block map handling).
- `resize2fs` and online resize behavior (support checks, size validation, 32/64-bit feature conversion constraints, mounted-filesystem limitations).
- Utility messages in `misc/*` (`uuidd`, `uuidgen`, `mke2fs`, `tune2fs`, etc.).
- Library error catalog entries from `lib/ext2fs/ext2_err.c` (magic number checks, bitmap/table corruption, illegal inode/block numbers).

## Control Flow Semantics Captured (Data-Driven)

Although this is localization data, it encodes observable control-flow states exposed to users/operators:

- Multi-pass `e2fsck` processing (`Pass 1` to `Pass 5`) and phase-specific operations (inode scanning, block relocation, bitmap checks).
- Decision prompts and action outcomes in repair loop (`Fix`, `Clear`, `Relocate`, `Clone multiply-claimed blocks`, etc.).
- Resize decision branches:
  - precondition failures (must run `e2fsck -f` first),
  - unsupported online shrink,
  - kernel capability checks,
  - feature-flag prerequisites (`extents` before `64bit`),
  - mounted-state restrictions.
- Error/reporting branches in `ext2fs` library error text (invalid magic, read/write short I/O, corrupt metadata).

## Dependencies And Integration Points

## Runtime/tooling dependencies implied by this chunk

- GNU gettext `.po` parser/runtime for localization loading.
- e2fsprogs internal message renderers, especially:
  - `e2fsck/message.c` token expansion,
  - `e2fsck/problem.c` prompt/status machinery,
  - C `printf`-style interpolation for `c-format` entries.

## Coupling to code files (from `#:`)

The chunk is tightly coupled to user-facing strings in:

- `e2fsck/*` (repair/check engine UI)
- `misc/*` (tooling commands and diagnostics)
- `resize/*` (resize workflow and errors)
- `lib/ext2fs/ext2_err.c` (library error text constants)

Changes in placeholder structure or expansion grammar in these sources can invalidate translations.

## Risks And Quality Concerns (Chunk-Local)

1. Boundary truncation risk.
- The chunk ends in the middle of a `msgid` at `lib/ext2fs/ext2_err.c:77`; any parser or reviewer using only this chunk can misread final-entry completeness.

2. High interpolation sensitivity.
- `556` `c-format` entries create strong placeholder compatibility requirements; mistranslations can cause runtime format mismatch issues.

3. Mixed formatting model complexity.
- e2fsck uses both custom `@`/`%` expansions and standard gettext text. Translator comments explicitly warn about unsupported positional specifiers in this context.

4. Potential semantic drift in specialized terms.
- Domain terms (inode, superblock, extent, feature flags, quota types) appear extensively; inconsistent translation choices could reduce operator clarity during repairs.

5. `no-c-format` entries require careful handling.
- `108` messages are explicitly marked non-`c-format`; accidental formatter treatment could produce false validation errors.

## Unresolved Cross-Chunk References

- The entry starting at `#: lib/ext2fs/ext2_err.c:77` is incomplete in this chunk and must be resolved in `chunk-7f28c3b373f7-00002-of-00002`.
- Any complete counts of translation completeness, final tail integrity, or trailing sections (including remaining `ext2_err.c` catalog entries) require the second chunk.

## Out-Of-Scope / Not Performed

- No web/network access used.
- No analysis outside byte range `0-262144`.
- No per-file merged report created.
- Only this chunk output file under `Docs/researches/chunks/...` was added.
