# Research: `56e2ce8e2ffa_utf8mb4_charset_and_collation.py`

## Purpose
Migrates core AUR tables from `utf8`/`utf8_general_ci` to `utf8mb4` with table-specific collations, then rebuilds affected unique indexes.

## Important Symbols / Config
- `revision = "56e2ce8e2ffa"`, `down_revision = "ef39fcd6e1cd"`
- `tables`: explicit `(table, charset, collate)` list.
- `indexes = {"ProviderNameProvides": ["OfficialProviders", "Name", "Provides"]}`
- `src_charset = "utf8"`, `src_collate = "utf8_general_ci"` for downgrade.
- `db_backend = aurweb.config.get("database", "backend")`
- Helpers:
  - `rebuild_unique_indexes_with_str_cols()`
  - `do_all(iterable, fn)`

## Dependencies
- Alembic op executor.
- Runtime config from `aurweb.config`.
- SQL backend semantics (MySQL/MariaDB expected for `ALTER TABLE ... CONVERT TO CHARACTER SET`).

## Integration Role
Key compatibility migration enabling full Unicode (including 4-byte chars) across major entities, with index rebuild to avoid collation/index incompatibilities.

## Risks
- Downgrade is skipped on sqlite (`if db_backend == "sqlite": return None`), so reversibility differs by backend.
- Uses dynamic SQL strings with hardcoded table/index metadata; drift in names could break migration.
- Charset conversion on large tables may be operationally expensive.

## Study Notes
- `OfficialProviders` and `SSHPubKeys` use `utf8mb4_bin`, showing intentional case-sensitive/binary behavior for some data.
- Rebuilding unique indexes is a critical post-conversion step often forgotten in charset migrations.
