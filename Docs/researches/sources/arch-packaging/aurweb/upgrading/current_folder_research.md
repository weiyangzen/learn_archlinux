# Folder Research: sources/arch-packaging/aurweb/upgrading

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 32
- Recursive files: 32
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/upgrading/1.2.10.txt`

- Status: `OK`
- Single-step schema migration that normalizes the `Packages.Description` default and enforces non-null description values.
- - SQL: `ALTER TABLE Packages MODIFY Description CHAR(255) NOT NULL DEFAULT "An Arch Package";`

### `sources/arch-packaging/aurweb/upgrading/1.3.0.txt`

- Status: `OK`
- Adds dependency condition support and introduces a first-class license field on packages.
- - `ALTER TABLE PackageDepends ADD COLUMN DepCondition VARCHAR(20) AFTER DepPkgID;`

### `sources/arch-packaging/aurweb/upgrading/1.5.2.txt`

- Status: `OK`
- Hybrid operational migration: validates PEAR tooling, updates notify script, runs PHP-based data rewrite, and drops obsolete maintainer field.
- - Runtime requirements: PEAR + `File/Find.php`.

### `sources/arch-packaging/aurweb/upgrading/1.5.3.txt`

- Status: `OK`
- Minimal config hardening note requiring a default language constant.
- - `define("DEFAULT_LANG", "en");` in `config.inc`.

### `sources/arch-packaging/aurweb/upgrading/1.7.0.txt`

- Status: `OK`
- Introduces password reset/security metadata and standardizes language preference defaults in `Users`.
- - Adds `Users.Salt CHAR(32) NOT NULL DEFAULT ''`.

### `sources/arch-packaging/aurweb/upgrading/1.8.0.txt`

- Status: `OK`
- Major upgrade combining schema normalization, legacy field removals, indexing guidance, upload tree conversion, optional blacklist automation (`aurblup`), and storage-engine guidance.
- - Core schema changes:

### `sources/arch-packaging/aurweb/upgrading/1.8.1.txt`

- Status: `OK`
- Repairs and strengthens referential integrity by rebuilding foreign keys, normalizing nullable user references, and aligning runtime configuration.
- - Requires dropping old `Sessions` FK (name may vary).

### `sources/arch-packaging/aurweb/upgrading/1.8.2.txt`

- Status: `OK`
- Refactors dependency storage from package-ID-linked dummy packages to direct dependency-name storage, and cleans legacy artifacts.
- - Timestamp fix: `UPDATE Packages SET ModifiedTS = SubmittedTS WHERE ModifiedTS = 0;`

### `sources/arch-packaging/aurweb/upgrading/1.9.0.txt`

- Status: `OK`
- Combines i18n pipeline change, config filename change, dependency indexing, upload layout transformation, and URL rewrite compatibility.
- - i18n build step: run `make install` in `po/`.

### `sources/arch-packaging/aurweb/upgrading/1.9.1.txt`

- Status: `OK`
- Patch-level operational follow-up enforcing config merge and translation installation.
- - Merge `web/lib/config.inc.php.proto` into `web/lib/config.inc.php`.

### `sources/arch-packaging/aurweb/upgrading/2.0.0.txt`

- Status: `OK`
- Adds user login auditing + PGP identity metadata and formalizes PHP runtime requirements.
- - SQL:

### `sources/arch-packaging/aurweb/upgrading/2.1.0.txt`

- Status: `OK`
- Single directive to update `aurblup` configuration based on upstream changes.
- - References commit: `6dc61e7d9e87ad6821869dab61e5f005af2e0252`.

### `sources/arch-packaging/aurweb/upgrading/2.2.0.txt`

- Status: `OK`
- Adds login IP tracking and introduces an IP-based ban table.
- - `Users.LastLoginIPAddress INTEGER UNSIGNED NOT NULL DEFAULT 0`.

### `sources/arch-packaging/aurweb/upgrading/2.3.0.txt`

- Status: `OK`
- Adds user lifecycle timestamps, enriches TU vote metadata, and inserts a new package category.
- - `Users` additions:

### `sources/arch-packaging/aurweb/upgrading/3.0.0.txt`

- Status: `OK`
- Large relational redesign centered on package bases; introduces normalized tables for dependencies, relations, groups, and licenses.
- - Converts package-centric metadata to `PackageBases` and rewires `Packages` through `PackageBaseID`.

### `sources/arch-packaging/aurweb/upgrading/3.1.0.txt`

- Status: `OK`
- Increases field sizes for package and metadata identifiers to support longer names/versions and constraint expressions.
- - `PackageBases.Name` -> `VARCHAR(255)`.

### `sources/arch-packaging/aurweb/upgrading/3.2.0.txt`

- Status: `OK`
- Introduces package request workflow support (deletion/orphan/merge) via new request type and request record tables.
- - `RequestTypes` lookup table with seeded rows:

### `sources/arch-packaging/aurweb/upgrading/3.4.0.txt`

- Status: `OK`
- Seeds a new account type representing combined maintainer/developer role.
- - `INSERT INTO AccountTypes (ID, AccountType) VALUES (4, 'Package Maintainer & Developer');`

### `sources/arch-packaging/aurweb/upgrading/3.5.0.txt`

- Status: `OK`
- Adds architecture-qualified dependency/source support, vote timestamping, category seed update, and major config format migration.
- - New arch columns:

### `sources/arch-packaging/aurweb/upgrading/4.0.0.txt`

- Status: `OK`
- Git-era migration for aurweb package storage and auth workflows, including SSH key management and keyword-based categorization.
- - Explicit warning: upgrade resets all packages unless source tarballs are backed up/imported later.

### `sources/arch-packaging/aurweb/upgrading/4.1.0.txt`

- Status: `OK`
- Adds moderation/audit metadata for comments, enhanced out-of-date flag context, and user privacy preference.
- - `PackageComments` additions:

### `sources/arch-packaging/aurweb/upgrading/4.2.0.txt`

- Status: `OK`
- Adds official provider mapping, notification preference expansion, comment lifecycle fields, and request-closure context support.
- - New table: `OfficialProviders` + unique index `(Name, Provides)`.

### `sources/arch-packaging/aurweb/upgrading/4.2.1.txt`

- Status: `OK`
- Converts stored login IP format from integer to string to support expanded address representations.
- - `ALTER TABLE Users MODIFY LastLoginIPAddress VARCHAR(40) NULL DEFAULT NULL;`

### `sources/arch-packaging/aurweb/upgrading/4.3.0.txt`

- Status: `OK`
- Adds user ownership notification preference, finalizes larger IP field, enriches official provider metadata, and adds profile homepage support.
- - `Users.OwnershipNotify` added.

### `sources/arch-packaging/aurweb/upgrading/4.4.0.txt`

- Status: `OK`
- Increases URL/source length capacity and updates deployment paths for Git interface wrapper scripts.
- - `Packages.URL` -> `VARCHAR(8000) NULL`.

### `sources/arch-packaging/aurweb/upgrading/4.4.1.txt`

- Status: `OK`
- Adjusts configuration discovery defaults and renames maintenance script conventions.
- - New default config lookup path: `/etc/aurweb/config`.

### `sources/arch-packaging/aurweb/upgrading/4.5.0.txt`

- Status: `OK`
- Adds timezone and SSH login audit fields, updates ban IP storage for IPv6, and expands password hash capacity.
- - Adds `Users.Timezone VARCHAR(32) DEFAULT 'UTC'`.

### `sources/arch-packaging/aurweb/upgrading/4.6.0.txt`

- Status: `OK`
- Introduces split dependency descriptions, pre-rendered comments, and terms-acceptance tracking.
- - `PackageDepends.DepDesc` added; migration splits `DepName` on `': '` into name + description.

### `sources/arch-packaging/aurweb/upgrading/4.7.0.txt`

- Status: `OK`
- Adds persistent API rate-limit storage keyed by client IP and request window.
- - New `ApiRateLimit` table:

### `sources/arch-packaging/aurweb/upgrading/5.x.x.txt`

- Status: `OK`
- Marks migration-framework transition from manual SQL files to Alembic-managed upgrades, with a one-time manual pre-step for 4.8.0 upgraders.
- - New standard workflow: `alembic upgrade head` from aurweb root.

### `sources/arch-packaging/aurweb/upgrading/longerpkgname.txt`

- Status: `OK`
- Standalone legacy adjustment to enlarge `Packages.Name` length to 64 characters.
- - `ALTER TABLE Packages MODIFY Name CHAR(64) NOT NULL;`

### `sources/arch-packaging/aurweb/upgrading/post-checkout`

- Status: `OK`
- Simple Git hook script to rebuild docs and compile/install translations after checkout.
- - Shebang: `#!/bin/sh`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
