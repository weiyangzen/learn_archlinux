# Research: `sources/base-system/bash/po/nl.po`

## Purpose
Dutch (`nl`) gettext catalog for GNU Bash user-facing strings (errors, warnings, builtin help text, usage text, diagnostics). This file localizes shell runtime messaging and builtin documentation for Dutch-language environments.

## Important Symbols / Config
- File type: UTF-8 PO catalog (`5732` lines, `217345` bytes).
- Header metadata:
  - `Project-Id-Version: bash-5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-06 15:41+0200`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry stats:
  - `618` total entries
  - `613` active entries
  - `5` obsolete (`#~`) entries
  - `1` pluralized entry (`msgid_plural`)
  - `0` active untranslated entries
  - `0` fuzzy markers (`#, fuzzy`)
  - `240` entries marked `#, c-format` (placeholder-sensitive)

## Dependencies
- Consumed by GNU gettext/libintl message lookup at runtime.
- Coupled to Bash source msgids and source-reference locations (e.g., `builtins.c`, `variables.c`, `shell.c`, `parse.y`, `jobs.c`, `subst.c`).
- Build/packaging flow typically compiles `.po` to binary `.mo` for runtime locale loading.

## Integration Role
- Acts as the Dutch localization layer for Bash’s CLI UX.
- Covers both short diagnostics and long-form builtin help/man-style docstrings.
- Source references show broad integration across parsing, execution, job control, variable handling, signal text, and builtin command implementations.

## Risks
- `c-format` string drift risk: placeholder count/order/type mismatches can break formatting or produce runtime warnings/errors.
- Upstream msgid churn risk: when Bash changes msgids, entries can become obsolete and require merge/update.
- Terminology consistency risk in long help text blocks (style and technical precision across many contributors/years).
- Plural logic risk is low but present if pluralized strings expand in future updates.

## Study Notes
- Translator comments document explicit terminology/style choices (e.g., treatment of “Stopped”).
- Translation appears complete for active strings (`active_untranslated=0`) and currently clean of fuzzy entries.
- Top source-reference concentration indicates highest message volume in:
  - `builtins.c` (largest share)
  - `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`
- Obsolete tail entries (`#~`) provide provenance of recently removed/changed upstream messages and help track churn.
