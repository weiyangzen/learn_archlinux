# Folder Research: sources/arch-packaging/aurweb/migrations/versions

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 13
- Recursive files: 13
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/migrations/versions/38e5b9982eea_add_indicies_on_packagebases_for_rss_.py`

- Status: `OK`
- Adds non-unique indexes on `PackageBases.ModifiedTS` and `PackageBases.SubmittedTS` to support RSS-style ordering queries efficiently.
- - `revision = "38e5b9982eea"`

### `sources/arch-packaging/aurweb/migrations/versions/56e2ce8e2ffa_utf8mb4_charset_and_collation.py`

- Status: `OK`
- Migrates core AUR tables from `utf8`/`utf8_general_ci` to `utf8mb4` with table-specific collations, then rebuilds affected unique indexes.
- - `revision = "56e2ce8e2ffa"`, `down_revision = "ef39fcd6e1cd"`

### `sources/arch-packaging/aurweb/migrations/versions/6441d3b65270_add_popularityupdated_to_packagebase.py`

- Status: `OK`
- Adds `PopularityUpdated` column to `PackageBase`, then populates/maintains associated value via `popupdate.run_variable()`.
- - `revision = "6441d3b65270"`, `down_revision = "d64e5571bc8d"`

### `sources/arch-packaging/aurweb/migrations/versions/6a64dd126029_rename_tu_to_package_maintainer.py`

- Status: `OK`
- Renames account-type labels in data records from "Trusted User" terminology to "Package Maintainer" terminology.
- - `revision = "6a64dd126029"`, `down_revision = "c5a6a9b661a0"`

### `sources/arch-packaging/aurweb/migrations/versions/7d65d35fae45_rename_tu_tables_columns.py`

- Status: `OK`
- Renames TU-related tables and one column to generalized names:
- - `TU_VoteInfo` -> `VoteInfo`

### `sources/arch-packaging/aurweb/migrations/versions/9e3158957fd7_add_packagekeyword_packagebaseuid.py`

- Status: `OK`
- Adds a non-unique index on `PackageKeywords.PackageBaseID` (`KeywordsPackageBaseID`) to speed keyword lookups by package base.
- - `revision = "9e3158957fd7"`, `down_revision = "6441d3b65270"`

### `sources/arch-packaging/aurweb/migrations/versions/be7adae47ac3_upgrade_voteinfo_integers.py`

- Status: `OK`
- Expands vote-count column types in `TU_VoteInfo` from `TINYINT(3, unsigned)` to `INTEGER(unsigned)` to prevent overflow as counts grow.
- - `revision = "be7adae47ac3"`, `down_revision = "56e2ce8e2ffa"`

### `sources/arch-packaging/aurweb/migrations/versions/c5a6a9b661a0_add_index_on_packagebases_popularity_.py`

- Status: `OK`
- Adds composite non-unique index `BasesPopularityName` on `PackageBases(Popularity, Name)`.
- - `revision = "c5a6a9b661a0"`, `down_revision = "e4e49ffce091"`

### `sources/arch-packaging/aurweb/migrations/versions/d64e5571bc8d_fix_pkgvote_votets.py`

- Status: `OK`
- Backfills `PackageVote.VoteTS` null values to Unix epoch and then enforces `NOT NULL` on the column.
- - `revision = "d64e5571bc8d"`, `down_revision = "be7adae47ac3"`

### `sources/arch-packaging/aurweb/migrations/versions/e4e49ffce091_add_hidedeletedcomments_to_user.py`

- Status: `OK`
- Adds `HideDeletedComments` column to `Users` (via ORM `User` table metadata), with defensive handling if column already exists.
- - `revision = "e4e49ffce091"`, `down_revision = "9e3158957fd7"`

### `sources/arch-packaging/aurweb/migrations/versions/ef39fcd6e1cd_add_sso_account_id_in_table_users.py`

- Status: `OK`
- Adds nullable `Users.SSOAccountID` column and unique constraint to support SSO identity linkage.
- - `revision = "ef39fcd6e1cd"`, `down_revision = "f47cad5d6d03"`

### `sources/arch-packaging/aurweb/migrations/versions/f2701a76f4a9_add_primary_key_to_sessions_usersid.py`

- Status: `OK`
- Enforces one session per user by converting `Sessions.UsersID` from non-unique key to `PRIMARY KEY`, while preserving foreign key integrity and cleaning duplicates.
- - `revision = "f2701a76f4a9"`, `down_revision = "38e5b9982eea"`

### `sources/arch-packaging/aurweb/migrations/versions/f47cad5d6d03_initial_revision.py`

- Status: `OK`
- Defines Alembic baseline revision marker for the migration history; no schema operations are executed.
- - `revision = "f47cad5d6d03"`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
