# Research: `sources/base-system/bash/po/hu.gmo`

## File Identity
- Path: `sources/base-system/bash/po/hu.gmo`
- Type: GNU gettext message catalog (`.gmo`/`.mo`, little-endian)
- Size: `116359` bytes
- Permissions: `-rw-r--r--`
- Last modified: `May 22 12:13:09 2026`
- Catalog entries: `505` `msgid` records (with plural forms yielding `506` `msgstr` lines when unfolded)

## Purpose
This file is the compiled Hungarian translation catalog for Bash user-facing messages. It is runtime localization data loaded by gettext to render diagnostics/help/status text in Hungarian (`hu`) when locale selection resolves to that language.

## Important Symbols / Config Signals
- Catalog header (decoded via `msgunfmt`) declares:
  - `Project-Id-Version: bash 5.0`
  - `Language: hu`
  - `PO-Revision-Date: 2019-11-16 17:58+0100`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: text/plain; charset=UTF-8`
- Representative message domains include shell errors, builtin usage hints, job control text, allocation failures, parser diagnostics, and startup/login timeout text.
- Escaped control characters (`\a`, `\r`) exist in some messages; local `msgunfmt` emits warnings while decoding, signaling special-character-bearing strings in the catalog payload.

## Dependencies
- Source dependency: generated from sibling Hungarian PO source `sources/base-system/bash/po/hu.po`.
- Toolchain dependency: GNU gettext utilities (`msgfmt`/`gmsgfmt` for generation, gettext runtime for lookup).
- Build-system dependency:
  - `sources/base-system/bash/po/Makefile.in.in` defines `.po.gmo` compilation rule using `$(GMSGFMT) -c --statistics`.
  - `sources/base-system/bash/configure` and `configure.ac` set `CATOBJEXT=.gmo`, discover gettext stack, and wire `po/Makefile.in`.
  - `sources/base-system/bash/po/LINGUAS` controls language inclusion set.

## Integration Role In Repository
Within `sources/base-system/bash/po`, this file is one locale artifact among many language catalogs. It participates in NLS packaging/installation and is consumed at runtime by Bash through gettext message resolution; code does not execute from this file, but user-visible behavior (language and phrasing of output) depends on it.

## Risks
- Staleness risk: header indicates Bash 5.0-era translation revision; if source messages evolve, this binary may lag and produce untranslated/fuzzy/fallback English output.
- Binary-review risk: direct diffs are low readability; semantic review should be performed on `hu.po` instead.
- Control-character handling risk: escaped bell/CR sequences can trigger tool warnings and may cause subtle display differences across terminals.
- Packaging risk: omission from install catalogs (LINGUAS/config mismatch) silently drops Hungarian localization at runtime.

## Study Notes
- For maintainable review, treat `hu.po` as canonical editable source and regenerate `hu.gmo` deterministically via gettext toolchain.
- When auditing localization regressions, verify:
  1. `LINGUAS` includes `hu`.
  2. `msgfmt -c` passes cleanly.
  3. Runtime locale (`LANG`/`LC_MESSAGES`) selects `hu` and resolves this catalog in installed locale paths.
- Provenance confirmation came from local `file`, `stat`, and `msgunfmt` inspection in this workspace.
