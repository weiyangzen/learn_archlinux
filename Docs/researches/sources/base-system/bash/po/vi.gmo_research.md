# Research: sources/base-system/bash/po/vi.gmo

## Purpose
`vi.gmo` is the compiled GNU gettext message catalog used by Bash for Vietnamese (`vi`) localization at runtime. It supplies translated diagnostics, usage text, and builtin/help messages.

## Metadata and Provenance
- Path: `sources/base-system/bash/po/vi.gmo`
- Size: `108706` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Reported message count: `480`
- Mode: `-rw-r--r--`
- Mtime: `May 22 12:13:09 2026`
- SHA-256: `20e77b23216dbbe50992ed239e76e2b589cb121404e5e2f4e615a8495d5be081`
- MD5: `2cbf6959234ef6d113c269139906eff0`

## Important Symbols / Config Signals
- Catalog header strings indicate:
  - `Project-Id-Version: bash 4.4-beta1`
  - `Language: vi`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Extracted string evidence shows translated shell error/help domains (timeouts, option parsing, job/process errors, allocation/parse failures), consistent with a full Bash UI catalog.

## Dependencies
- GNU gettext toolchain and runtime message lookup (`msgfmt`-produced `.gmo/.mo` usage).
- Bash built with NLS support and locale loading.
- Source translation companion in same tree: `sources/base-system/bash/po/vi.po`.

## Integration Role
- Resides in Bash `po/` with other locale catalogs (`*.gmo` + `*.po`).
- Acts as deployable binary localization artifact consumed at runtime; not source code, but directly affects user-visible behavior in Vietnamese locales.

## Risks
- Binary artifact is not human-review-friendly; semantic review should happen in `vi.po`.
- Format placeholder integrity (`%s`, `%d`, etc.) is critical; malformed translations can break runtime formatting.
- Potential translation drift risk because header project version points to `bash 4.4-beta1`; newer strings may fallback to English.

## Study Notes
- For content changes, edit `vi.po` then regenerate catalog via gettext tooling.
- For QA, compare msgids against current `bash.pot` and run locale-specific smoke tests under `LANG=vi_VN.UTF-8`.
