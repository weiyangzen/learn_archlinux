# Research: `sources/base-system/bash/po/uk.gmo`

## Purpose
`sources/base-system/bash/po/uk.gmo` is a compiled GNU gettext message catalog (`.gmo`/`.mo`) for Bash Ukrainian (`uk`) localization. It provides runtime translations for Bash diagnostics, help text, builtins usage strings, and shell runtime messages.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/uk.gmo`
- Type: GNU message catalog (little endian), revision `0.0`
- Size: `246,838` bytes
- Mode: `-rw-r--r--`
- SHA-256: `748c7f95114a384907c1824e953a4c6957e8fd12ea865e518334238a6a9f1d0e`
- Catalog cardinality: `613` messages (`file` tool)
- Binary magic (first bytes via `xxd`): `de 12 04 95` (GNU MO signature)

## Extracted Catalog Header / Config Symbols
The catalog was inspected with `msgunfmt`; key header fields:
- `Project-Id-Version: bash 5.3-rc2`
- `PO-Revision-Date: 2025-06-03 13:19+0300`
- `Last-Translator: Yuri Chornoivan <yurchor@ukr.net>`
- `Language-Team: Ukrainian <trans-uk@lists.fedoraproject.org>`
- `Language: uk`
- `Content-Type: text/plain; charset=UTF-8`
- `Plural-Forms: nplurals=3; plural=n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2;`
- `X-Generator: Lokalize 23.04.3`

## Important Runtime Content (Representative)
Representative translated message domains found in the catalog:
- Invocation/option help (`-o`, `-c`, `shopt` option guidance).
- Memory/process/runtime fault reporting (e.g., allocation failures, core dump markers).
- Job control/process lifecycle messages (`wait`, `job specification`, invalid PID/job references).
- Shell parsing/expansion errors (`bad substitution`, unbound variable, invalid option, syntax token errors).
- Builtin/help text blocks and control-structure templates (`while ... do ... done`, `{ COMMANDS ; }`).

## Dependencies
- Build-time toolchain: gettext utilities generate this binary from `uk.po` (typically `msgfmt`).
- Runtime dependency: Bash linked with NLS/gettext support loads this catalog based on locale (`uk_*`) and domain settings.
- Upstream sibling source: `sources/base-system/bash/po/uk.po` (human-editable translation source).

## Integration Role in Repository
Within `sources/base-system/bash/po/`, this file is one locale artifact among many (`*.gmo` + `*.po`) and is part of the Bash internationalization payload for packaged/source distribution. It is a deployable binary asset, not primary editable source.

## Risks / Maintenance Notes
- Drift risk: `uk.gmo` can become stale if `uk.po` changes without recompilation.
- Binary reviewability: direct diffs are low-signal; prefer regenerating from `.po` and reviewing `.po` text changes.
- Locale correctness risk: plural form expression must remain aligned with Ukrainian grammar or runtime plural output degrades.
- Tool warning note: `msgunfmt` emitted warnings about embedded `\a` / `\r` escapes in messages; these likely mirror upstream source strings but should be tracked if localization QA enforces stricter style.

## Study Notes
- This file is binary but decodable with gettext tooling; practical analysis path is `file` + `msgunfmt` + checksum.
- The catalog reflects Bash `5.3-rc2` era strings and extensive diagnostics coverage, indicating high user-facing impact for localized shell UX.
- For future audits, pair this file with `uk.po` and `bash.pot` to assess translation completeness and message key churn.
