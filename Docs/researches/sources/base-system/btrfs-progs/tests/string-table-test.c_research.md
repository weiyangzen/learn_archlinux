# Research: sources/base-system/btrfs-progs/tests/string-table-test.c

## Purpose
Small unit-style exerciser for `common/string-table` rendering helpers.

## Important symbols/config
- Test cases:
- basic create/fill/dump/free;
- header/body separation with alignment markers (`>`, `<`, `*` patterns);
- simple pagination output over multiple pages.
- CLI convention: no args prints available test count; numeric arg selects 1-based case.

## Dependencies
- Internal headers: `common/utils.h`, `common/string-table.h`.

## Integration role
Validates reusable table formatting primitives used by CLI/reporting code.

## Risks
- Output inspection is manual/text-based; no machine assertions beyond range checks.

## Study notes
- Demonstrates `hrows`, `table_dump_header`, `table_dump_body`, and `table_dump_range` usage idioms.
