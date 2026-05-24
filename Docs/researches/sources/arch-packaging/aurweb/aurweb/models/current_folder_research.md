# Folder Research: sources/arch-packaging/aurweb/aurweb/models

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 32
- Recursive files: 32
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/models/__init__.py`

- Status: `OK`
- - Purpose: Aggregates and re-exports all SQLAlchemy ORM model classes in `aurweb.models` for centralized import side effects and convenience.
- - Important symbols/config: Module-level import list for every model (`AcceptedTerm`, `User`, `PackageBase`, `VoteInfo`, etc.); `# noqa: F401` suppresses unused import linting.

### `sources/arch-packaging/aurweb/aurweb/models/accepted_term.py`

- Status: `OK`
- - Purpose: Defines `AcceptedTerm`, linking users to terms they accepted.
- - Important symbols/config: `AcceptedTerm` maps `schema.AcceptedTerms`; explicit mapper primary key is `TermsID`; relationships `User` and `Term`; constructor raises `IntegrityError` if `UsersID`/`TermsID` missing.

### `sources/arch-packaging/aurweb/aurweb/models/account_type.py`

- Status: `OK`
- - Purpose: Declares account type constants/ID mappings and the `AccountType` ORM model.
- - Important symbols/config: Role strings (`USER`, `DEVELOPER`, etc.), numeric IDs, `ACCOUNT_TYPE_ID`, reverse map `ACCOUNT_TYPE_NAME`, model `AccountType` on `schema.AccountTypes`.

### `sources/arch-packaging/aurweb/aurweb/models/api_rate_limit.py`

- Status: `OK`
- - Purpose: Represents per-IP API rate-limit state.
- - Important symbols/config: `ApiRateLimit` maps `schema.ApiRateLimit` with PK `IP`; constructor enforces non-null `Requests` and `WindowStart`.

### `sources/arch-packaging/aurweb/aurweb/models/ban.py`

- Status: `OK`
- - Purpose: Stores banned client IPs and provides ban lookup helper.
- - Important symbols/config: `Ban` model on `schema.Bans` (PK `IPAddress`); `is_banned(request)` resolves client IP via `get_client_ip` and executes SQL `exists()` check.

### `sources/arch-packaging/aurweb/aurweb/models/declarative.py`

- Status: `OK`
- - Purpose: Defines shared SQLAlchemy declarative base and object serialization helpers.
- - Important symbols/config: `Base = declarative_base()`, global `Base.__table_args__ = {"autoload": False, "extend_existing": True}`, helper methods `to_dict`, `to_json`, and monkey-patched `Base.as_dict`/`Base.json`.

### `sources/arch-packaging/aurweb/aurweb/models/dependency_type.py`

- Status: `OK`
- - Purpose: Encodes dependency type taxonomy and ORM record model.
- - Important symbols/config: String constants (`depends`, `makedepends`, `checkdepends`, `optdepends`), fixed IDs 1..4, `DependencyType` model on `schema.DependencyTypes`.

### `sources/arch-packaging/aurweb/aurweb/models/group.py`

- Status: `OK`
- - Purpose: Defines package group entity model.
- - Important symbols/config: `Group` on `schema.Groups` (PK `ID`); constructor enforces non-null `Name`.

### `sources/arch-packaging/aurweb/aurweb/models/license.py`

- Status: `OK`
- - Purpose: Represents software license records.
- - Important symbols/config: `License` on `schema.Licenses` (PK `ID`); constructor rejects empty `Name`.

### `sources/arch-packaging/aurweb/aurweb/models/official_provider.py`

- Status: `OK`
- - Purpose: Tracks official repository providers for virtual/provided packages.
- - Important symbols/config: `OFFICIAL_BASE = "https://archlinux.org"`; model `OfficialProvider` on `schema.OfficialProviders`; class flag `is_official = True`; constructor enforces `Name`, `Repo`, `Provides`.

### `sources/arch-packaging/aurweb/aurweb/models/package.py`

- Status: `OK`
- - Purpose: Defines individual package rows belonging to a package base.
- - Important symbols/config: `Package` on `schema.Packages`; relationship `PackageBase` with backref `packages` (`lazy="dynamic"`, cascade delete); `is_official = False`; constructor enforces `PackageBaseID` and `Name`.

### `sources/arch-packaging/aurweb/aurweb/models/package_base.py`

- Status: `OK`
- - Purpose: Defines package base metadata and popularity helpers.
- - Important symbols/config: `PackageBase` on `schema.PackageBases`; user relationships (`Flagger`, `Submitter`, `Maintainer`, `Packager`); default timestamps `SubmittedTS`/`ModifiedTS` via `time.utcnow`; default empty...

### `sources/arch-packaging/aurweb/aurweb/models/package_blacklist.py`

- Status: `OK`
- - Purpose: Stores blacklisted package names.
- - Important symbols/config: `PackageBlacklist` maps `schema.PackageBlacklist`; constructor requires truthy `Name`.

### `sources/arch-packaging/aurweb/aurweb/models/package_comaintainer.py`

- Status: `OK`
- - Purpose: Join model assigning co-maintainers to package bases with priority ordering.
- - Important symbols/config: Composite PK (`UsersID`, `PackageBaseID`); relationships `User` and `PackageBase` with cascading backrefs; constructor validates `UsersID`, `PackageBaseID`, `Priority`.

### `sources/arch-packaging/aurweb/aurweb/models/package_comment.py`

- Status: `OK`
- - Purpose: Represents comments on package bases, including edit/delete attribution.
- - Important symbols/config: `PackageComment` on `schema.PackageComments`; relationships `PackageBase`, `User`, `Editor`, `Deleter`; constructor requires package base, author, and `Comments`; defaults `RenderedComment`...

### `sources/arch-packaging/aurweb/aurweb/models/package_dependency.py`

- Status: `OK`
- - Purpose: Join model for package dependency declarations.
- - Important symbols/config: Composite PK (`PackageID`, `DepTypeID`, `DepName`); relationship to `Package`; relationship to `DependencyType` with `lazy="joined"`; constructor enforces package, dep type, and `DepName`.

### `sources/arch-packaging/aurweb/aurweb/models/package_group.py`

- Status: `OK`
- - Purpose: Associates packages with named groups.
- - Important symbols/config: Composite PK (`PackageID`, `GroupID`); relationships to `Package` and `Group` with delete cascades; constructor validates both keys.

### `sources/arch-packaging/aurweb/aurweb/models/package_keyword.py`

- Status: `OK`
- - Purpose: Stores freeform keywords attached to package bases.
- - Important symbols/config: Composite PK (`PackageBaseID`, `Keyword`); relationship to `PackageBase` with cascade; constructor enforces package base reference.

### `sources/arch-packaging/aurweb/aurweb/models/package_license.py`

- Status: `OK`
- - Purpose: Join table model connecting packages to licenses.
- - Important symbols/config: Composite PK (`PackageID`, `LicenseID`); relationships to `Package` and `License` with cascade; constructor validates both FKs.

### `sources/arch-packaging/aurweb/aurweb/models/package_notification.py`

- Status: `OK`
- - Purpose: Tracks user subscription/notification links to package bases.
- - Important symbols/config: Composite PK (`UserID`, `PackageBaseID`); relationships `User` and `PackageBase` with cascade; constructor validates both foreign keys.

### `sources/arch-packaging/aurweb/aurweb/models/package_relation.py`

- Status: `OK`
- - Purpose: Persists package relations like conflicts/provides/replaces.
- - Important symbols/config: Composite PK (`PackageID`, `RelTypeID`, `RelName`); relationships to `Package` and `RelationType`; constructor validates both FKs plus `RelName`.

### `sources/arch-packaging/aurweb/aurweb/models/package_request.py`

- Status: `OK`
- - Purpose: Models package moderation workflow requests (deletion/orphan/merge) and their lifecycle.
- - Important symbols/config: Status labels and IDs (`PENDING_ID`, `ACCEPTED_ID`, etc.); `PackageRequest` relationships (`RequestType`, `User`, `PackageBase`, `Closer`); `STATUS_DISPLAY`; constructor validates required...

### `sources/arch-packaging/aurweb/aurweb/models/package_source.py`

- Status: `OK`
- - Purpose: Stores source entries associated with packages.
- - Important symbols/config: Composite PK (`PackageID`, `Source`); relationship to `Package`; constructor enforces package FK and defaults empty `Source` to `"/dev/null"`.

### `sources/arch-packaging/aurweb/aurweb/models/package_vote.py`

- Status: `OK`
- - Purpose: Join model recording user votes on package bases.
- - Important symbols/config: Composite PK (`UsersID`, `PackageBaseID`); relationships to `User` and `PackageBase` with cascade; constructor validates both FKs and requires `VoteTS`.

### `sources/arch-packaging/aurweb/aurweb/models/relation_type.py`

- Status: `OK`
- - Purpose: Declares relation type constants and ORM record model.
- - Important symbols/config: Names (`conflicts`, `provides`, `replaces`) and IDs 1..3; `RelationType` model on `schema.RelationTypes`.

### `sources/arch-packaging/aurweb/aurweb/models/request_type.py`

- Status: `OK`
- - Purpose: Defines moderation request types and display helper.
- - Important symbols/config: Type constants (`deletion`, `orphan`, `merge`) with IDs 1..3; `RequestType` model; method `name_display()` title-cases `Name`.

### `sources/arch-packaging/aurweb/aurweb/models/session.py`

- Status: `OK`
- - Purpose: Manages one-to-one user session persistence and SID generation helper.
- - Important symbols/config: `Session` on `schema.Sessions` keyed by `UsersID`; relationship `User` (`uselist=False`, cascade delete); constructor validates referenced user exists via DB query; `generate_unique_sid()`...

### `sources/arch-packaging/aurweb/aurweb/models/ssh_pub_key.py`

- Status: `OK`
- - Purpose: Stores SSH public keys and extracts fingerprints.
- - Important symbols/config: `SSHPubKey` on `schema.SSHPubKeys` keyed by `Fingerprint`; relationship to `User`; utility `get_fingerprint(pubkey)` shells out to `ssh-keygen -l -f -` and parses output.

### `sources/arch-packaging/aurweb/aurweb/models/term.py`

- Status: `OK`
- - Purpose: Represents legal/policy terms metadata.
- - Important symbols/config: `Term` model on `schema.Terms`; constructor requires non-empty `Description` and `URL`.

### `sources/arch-packaging/aurweb/aurweb/models/user.py`

- Status: `OK`
- - Purpose: Core user/account model with authentication, authorization helpers, notification/voting checks, and account-type predicates.
- - Important symbols/config: `User` on `schema.Users`; relationship `AccountType`; auth state fields (`authenticated`, `nonce`); password hashing via `bcrypt` with configurable `salt_rounds`; legacy salted-MD5 fallback...

### `sources/arch-packaging/aurweb/aurweb/models/vote.py`

- Status: `OK`
- - Purpose: Stores individual user ballots for governance votes.
- - Important symbols/config: `Vote` on `schema.Votes` with composite PK (`VoteID`, `UserID`); relationships to `VoteInfo` and `User`; constructor validates both foreign keys.

### `sources/arch-packaging/aurweb/aurweb/models/voteinfo.py`

- Status: `OK`
- - Purpose: Represents governance vote metadata, quorum, and aggregate counts.
- - Important symbols/config: `VoteInfo` on `schema.VoteInfo`; relationship `Submitter`; constructor defaults `Quorum/Yes/No/Abstain` to `0`, validates agenda/user/submitted/end/submitter; custom `__setattr__` stringifi...


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
