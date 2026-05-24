# Folder Research: sources/arch-packaging/aurweb/test

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 87
- Recursive files: 88
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/aurweb/test/scripts`

## Direct File Signals

### `sources/arch-packaging/aurweb/test/Makefile`

- Status: `OK`
- Defines local test orchestration for the `test/` subtree, combining legacy sharness suites and pytest coverage runs.
- - `T = $(sort $(wildcard *.t))`: discovers all sharness test scripts.

### `sources/arch-packaging/aurweb/test/README.md`

- Status: `OK`
- Human-facing test handbook for aurweb, explaining how to configure environment, run legacy sharness and modern pytest suites, and write new tests.
- - Primary commands: `make -C test sh`, `poetry run pytest`, `coverage report`, `coverage html`.

### `sources/arch-packaging/aurweb/test/__init__.py`

- Status: `OK`
- Package marker file for the `test` Python package namespace.
- - No code symbols.

### `sources/arch-packaging/aurweb/test/conftest.py`

- Status: `OK`
- Global pytest fixture layer for aurweb tests: database lifecycle, email cleanup, git helper fixture, and prometheus metric reset.
- - `test_engine()`: builds privileged SQLAlchemy engine (no database selected) from `aurweb.config`.

### `sources/arch-packaging/aurweb/test/setup.sh`

- Status: `OK`
- Bootstraps sharness integration-test environment: temp config, helper scripts, sqlite seed data, SSH context, and a namespaced git fixture repository.
- - Path exports to key scripts: `GIT_AUTH`, `GIT_SERVE`, `GIT_UPDATE`, `MKPKGLISTS`, `AURBLUP`, etc.

### `sources/arch-packaging/aurweb/test/sharness.sh`

- Status: `OK`
- Vendored sharness test framework (TAP-compatible) used to execute shell integration tests with consistent environment, reporting, and helper assertions.
- - Framework version: `SHARNESS_VERSION="1.0.0"`.

### `sources/arch-packaging/aurweb/test/t1100-git-auth.t`

- Status: `OK`
- Validates `aurweb/git/auth.py` SSH key authentication behavior for normal users, package maintainers, unsupported key types, and unknown keys.
- - `test_description='git-auth tests'`.

### `sources/arch-packaging/aurweb/test/t1200-git-serve.t`

- Status: `OK`
- Large end-to-end sharness suite for `aurweb/git/serve.py`, covering command routing, permission checks, package ownership workflows, flags/votes, and request lifecycle side effects.
- - `test_description='git-serve tests'`.

### `sources/arch-packaging/aurweb/test/t1300-git-update.t`

- Status: `OK`
- Comprehensive integration tests for `aurweb/git/update.py` using ALPM parser mode, validating push-hook policy, metadata validation, and anti-abuse constraints.
- - `test_description='git-update tests (ALPM parser)'`.

### `sources/arch-packaging/aurweb/test/t1400-git-update-legacy.t`

- Status: `OK`
- Legacy-parser counterpart to `t1300`, validating git update hook behavior under historical `.SRCINFO` parsing path.
- - `test_description='git-update tests (legacy parser)'`.

### `sources/arch-packaging/aurweb/test/test_accepted_term.py`

- Status: `OK`
- Unit tests for `AcceptedTerm` model creation and relationship integrity (`User` <-> `Term`).
- - Fixtures: `user`, `term`, `accepted_term` with `db.begin()` lifecycle.

### `sources/arch-packaging/aurweb/test/test_account_type.py`

- Status: `OK`
- Validates `AccountType` model behavior, string representation, persistence, and relationship binding with `User`.
- - Fixture `account_type` creates temporary `AccountType("TestUser")` and tears it down.

### `sources/arch-packaging/aurweb/test/test_accounts_routes.py`

- Status: `OK`
- Extensive integration test suite for account-related web routes: password reset, registration, account edit/view, account search/filtering, terms acceptance, and account deletion.
- - Key fixtures/helpers:

### `sources/arch-packaging/aurweb/test/test_adduser.py`

- Status: `OK`
- Tests `aurweb.scripts.adduser` CLI behavior for argument handling, default user creation, PM type assignment, and SSH public key ingestion.
- - `run_main(args)` patches `sys.argv` to invoke `adduser.main()`.

### `sources/arch-packaging/aurweb/test/test_api_rate_limit.py`

- Status: `OK`
- Model-level tests for `ApiRateLimit` entity fields and nullability constraints.
- - Creates record with `IP`, `Requests`, `WindowStart` and verifies persistence.

### `sources/arch-packaging/aurweb/test/test_asgi.py`

- Status: `OK`
- Tests ASGI application startup/exception handling behavior, including session secret checks, backend compatibility, metrics toggles, and internal-server-error reporting flow.
- - Uses async tests for startup and handler paths.

### `sources/arch-packaging/aurweb/test/test_aurblup.py`

- Status: `OK`
- Validates `aurweb.scripts.aurblup` synchronization behavior for official provider data import, cleanup, and repository change handling.
- - Fixtures create temporary ALPM DB environment via `aurweb.testing.alpm.AlpmDatabase`.

### `sources/arch-packaging/aurweb/test/test_auth.py`

- Status: `OK`
- Unit tests for authentication backend/session validation and authorization helper predicates.
- - Fixtures: `user`, `backend(BasicAuthBackend)` with DB session rows.

### `sources/arch-packaging/aurweb/test/test_auth_routes.py`

- Status: `OK`
- Integration tests for login/logout HTTP routes and session behavior, including secure cookies, remember-me, redirect/referrer controls, and SID generation edge cases.
- - Fixtures: `client()` with referer header and no auto-redirect, `user()` seeded account.

### `sources/arch-packaging/aurweb/test/test_ban.py`

- Status: `OK`
- Tests `Ban` model and `is_banned` lookup behavior for current and expired bans.
- - Fixture `ban()` inserts ban with explicit `IPAddress` and `BanTS`.

### `sources/arch-packaging/aurweb/test/test_cache.py`

- Status: `OK`
- Verifies DB query/count caching behavior and cache invalidation using fake Redis-backed cache layer.
- - Autouse fixture clears fakeredis cache between tests.

### `sources/arch-packaging/aurweb/test/test_captcha.py`

- Status: `OK`
- Unit tests for captcha token/challenge generation and sanitization filters.
- - Validates random salt generation uniqueness assumptions.

### `sources/arch-packaging/aurweb/test/test_config.py`

- Status: `OK`
- Tests configuration getter/setter behavior and CLI config script interactions, including error paths and immutable options.
- - Covers `config.get`, `getboolean`, `getint` read APIs.

### `sources/arch-packaging/aurweb/test/test_cookies.py`

- Status: `OK`
- Integration tests for auth/language cookie behavior and attributes during login and localization workflows.
- - Fixtures: `client()` (referer preset, no redirects), `user()` seeded login account.

### `sources/arch-packaging/aurweb/test/test_db.py`

- Status: `OK`
- Comprehensive DB utility tests: connection URL construction, backend selection, create/delete/commit helpers, executor paramstyle handling, dynamic test DB naming, and deadlock retry wrappers.
- - Stub classes: `Args`, `DBCursor`, `DBConnection` for controlled DB interaction simulation.

### `sources/arch-packaging/aurweb/test/test_defaults.py`

- Status: `OK`
- Validates default pagination constants and fallback function behavior in `aurweb.defaults`.
- - `defaults.PP == 50`, `defaults.O == 0`.

### `sources/arch-packaging/aurweb/test/test_dependency_type.py`

- Status: `OK`
- Tests `DependencyType` model bootstrap data presence and create/default behaviors.
- - Confirms canonical dependency type rows exist: `depends`, `makedepends`, `checkdepends`, `optdepends`.

### `sources/arch-packaging/aurweb/test/test_email.py`

- Status: `OK`
- Tests email test harness integration and `aurweb.testing.email.Email` inspection utilities.
- - Local `sendmail()` helper executes configured sendmail binary and writes RFC822-like content.

### `sources/arch-packaging/aurweb/test/test_exceptions.py`

- Status: `OK`
- Verifies stringification/message contracts for aurweb custom exception classes.
- - Covers broad exception set: `AurwebException`, `MaintenanceException`, `BannedException`, `AlreadyVotedException`, `BrokenUpdateHookException`, `Invalid*`, `NotVotedException`, `PackageBaseExistsException`, `Permiss...

### `sources/arch-packaging/aurweb/test/test_filelock.py`

- Status: `OK`
- Tests test-helper `FileLock` behavior for first-acquire callback path and default logging callback path.
- - `test_filelock` validates `on_create` callback invocation and subsequent lock acquisition behavior.

### `sources/arch-packaging/aurweb/test/test_filters.py`

- Status: `OK`
- Validates common presentation/query helper filters used by templates and route utilities.
- - Time conversions: `timestamp_to_datetime`, `as_timezone`.

### `sources/arch-packaging/aurweb/test/test_git_archives.py`

- Status: `OK`
- Integration tests for git-archive export script behavior, including metadata/users/pkgbase/pkgname archive repos and commit generation on data changes.
- - Fixture family patches `aurweb.config.get` for archive repo paths:

### `sources/arch-packaging/aurweb/test/test_git_update.py`

- Status: `OK`
- Validates git update parsing behavior shared between ALPM relation parser and legacy parser, plus CLI dispatch selection.
- - `size_humanize`

### `sources/arch-packaging/aurweb/test/test_git_update_legacy.py`

- Status: `OK`
- Exercises legacy .SRCINFO parsing compatibility and architecture-specific source field extraction.
- - `SRCINFO fixture blob`

### `sources/arch-packaging/aurweb/test/test_group.py`

- Status: `OK`
- Checks ORM constraints for Group model creation and non-null name enforcement.
- - `Group model`

### `sources/arch-packaging/aurweb/test/test_homepage.py`

- Status: `OK`
- Validates homepage rendering, stats, update listings, SSH fingerprint section, and authenticated dashboard widgets.
- - `TestClient(app)`

### `sources/arch-packaging/aurweb/test/test_html.py`

- Status: `OK`
- Covers shared HTML helpers and global pages: navbar variants, flash blocks, archive signature endpoint, metrics gate, RTL mode, and error pages.
- - `get_errors/get_successes helpers`

### `sources/arch-packaging/aurweb/test/test_initdb.py`

- Status: `OK`
- Smoke-tests initdb.run by ensuring bootstrap account types exist in a clean test database.
- - `aurweb.initdb.run`

### `sources/arch-packaging/aurweb/test/test_l10n.py`

- Status: `OK`
- Verifies translation plumbing, request language negotiation, raw translator lookup, and tn filter behavior.
- - `l10n.translator/get_translator_for_request`

### `sources/arch-packaging/aurweb/test/test_license.py`

- Status: `OK`
- Tests License model persistence and required Name constraint.
- - `License model`

### `sources/arch-packaging/aurweb/test/test_logging.py`

- Status: `OK`
- Ensures aurweb logging bootstrap can be imported/executed without runtime failure.
- - `aurweb.aur_logging import side effects`

### `sources/arch-packaging/aurweb/test/test_metrics.py`

- Status: `OK`
- Checks Prometheus exposure for search cache instrumentation after cache activity.
- - `db_query_cache`

### `sources/arch-packaging/aurweb/test/test_mkpkglists.py`

- Status: `OK`
- Validates mkpkglists output generation for base and extended package lists, including gzip/json payload shape.
- - `aurweb.scripts.mkpkglists entrypoint usage via sys.argv patch`

### `sources/arch-packaging/aurweb/test/test_notify.py`

- Status: `OK`
- Comprehensive regression suite for notification email generation across package lifecycle events and request workflows.
- - `aurweb.scripts.notify main paths`

### `sources/arch-packaging/aurweb/test/test_official_provider.py`

- Status: `OK`
- Tests OfficialProvider model creation, case-sensitivity behavior, and required columns.
- - `OfficialProvider(Name, Repo, Provides)`

### `sources/arch-packaging/aurweb/test/test_package.py`

- Status: `OK`
- Validates Package model creation, relationship wiring to PackageBase/User, and non-null constraints.
- - `Package + PackageBase + User fixtures`

### `sources/arch-packaging/aurweb/test/test_package_base.py`

- Status: `OK`
- Checks PackageBase construction, case-insensitive behavior, relationship defaults, and required Name constraint.
- - `PackageBase fields and computed relationships`

### `sources/arch-packaging/aurweb/test/test_package_blacklist.py`

- Status: `OK`
- Tests PackageBlacklist model insertion and required PackageName behavior.
- - `PackageBlacklist model`

### `sources/arch-packaging/aurweb/test/test_package_comaintainer.py`

- Status: `OK`
- Validates PackageComaintainer association model, including required user/pkgbase/priority fields.
- - `PackageComaintainer(UserID, PackageBaseID, Priority)`

### `sources/arch-packaging/aurweb/test/test_package_comment.py`

- Status: `OK`
- Tests PackageComment creation and mandatory fields, including rendered comment defaulting behavior.
- - `PackageComment(Comments, RenderedComment)`

### `sources/arch-packaging/aurweb/test/test_package_dependency.py`

- Status: `OK`
- Validates PackageDependency rows including dependency type and optional official provider linkage.
- - `PackageDependency with DEPENDS_ID`

### `sources/arch-packaging/aurweb/test/test_package_group.py`

- Status: `OK`
- Tests PackageGroup join model between Package and Group with required FK constraints.
- - `PackageGroup model`

### `sources/arch-packaging/aurweb/test/test_package_keyword.py`

- Status: `OK`
- Validates PackageKeyword persistence and mandatory PackageBase binding.
- - `PackageKeyword model`

### `sources/arch-packaging/aurweb/test/test_package_license.py`

- Status: `OK`
- Tests PackageLicense join model integrity between Package and License entities.
- - `PackageLicense model`

### `sources/arch-packaging/aurweb/test/test_package_maintainer_routes.py`

- Status: `OK`
- Extensive route-level tests for package maintainer pages: index, stats, proposal details, voting, and add-vote workflow/validation.
- - `Routes under /package-maintainer and related POST actions`

### `sources/arch-packaging/aurweb/test/test_package_notification.py`

- Status: `OK`
- Checks PackageNotification model creation and required user/pkgbase foreign keys.
- - `PackageNotification model`

### `sources/arch-packaging/aurweb/test/test_package_relation.py`

- Status: `OK`
- Validates PackageRelation model for provides/conflicts/replaces style rows and required fields.
- - `PackageRelation with relation type IDs (PROVIDES/CONFLICTS/REPLACES)`

### `sources/arch-packaging/aurweb/test/test_package_request.py`

- Status: `OK`
- Tests PackageRequest lifecycle fields, null constraints, status display text, and mailing-list message id/url derivation.
- - `PackageRequest status constants (PENDING/ACCEPTED/REJECTED/CLOSED)`

### `sources/arch-packaging/aurweb/test/test_package_source.py`

- Status: `OK`
- Validates PackageSource model persistence and required Package foreign key.
- - `PackageSource model`

### `sources/arch-packaging/aurweb/test/test_package_vote.py`

- Status: `OK`
- Tests PackageVote row creation with timestamp and required user/pkgbase references.
- - `PackageVote model`

### `sources/arch-packaging/aurweb/test/test_packages_routes.py`

- Status: `OK`
- Primary integration suite for package detail/search/list routes and POST actions (vote, notify, adopt/disown, delete, comments).
- - `Large TestClient coverage for /packages routes`

### `sources/arch-packaging/aurweb/test/test_packages_util.py`

- Status: `OK`
- Unit tests for aurweb.packages.util helpers: package links, update queries, vote/notify filters, source URI parsing, required deps, provides markup.
- - `package_link/offical package handling via OFFICIAL_BASE`

### `sources/arch-packaging/aurweb/test/test_pkgbase_routes.py`

- Status: `OK`
- Integration-heavy route test suite for package base and package actions in FastAPI (`/pkgbase/*`, `/packages` POST actions). It validates behavior, permissions, side effects, redirects, and rendered HTML around commen...
- - Helpers: `package_endpoint`, `create_package`, `create_package_dep`, `create_package_rel`, `create_user`.

### `sources/arch-packaging/aurweb/test/test_pkgmaint.py`

- Status: `OK`
- Validates `aurweb.scripts.pkgmaint` scheduled maintenance behavior on package records.
- - Fixtures: `user`, `packages` (creates 5 package/package-base records).

### `sources/arch-packaging/aurweb/test/test_pm_vote.py`

- Status: `OK`
- Unit tests for PM vote model wiring between `Vote`, `VoteInfo`, and `User`.
- - Fixtures: `user` (PM account type), `voteinfo`.

### `sources/arch-packaging/aurweb/test/test_popupdate.py`

- Status: `OK`
- Smoke test for popularity update script entrypoint.
- - Single test: `test_popupdate` calling `popupdate.main()`.

### `sources/arch-packaging/aurweb/test/test_ratelimit.py`

- Status: `OK`
- Validates API rate-limiting behavior across Redis-backed and DB-backed paths.
- - Target function: `check_ratelimit`.

### `sources/arch-packaging/aurweb/test/test_redis.py`

- Status: `OK`
- Tests Redis stub behavior selected when cache option is effectively disabled.
- - Fixture `redis` monkeypatches `aurweb.config.get` to return `"none"`, then rehashes config.

### `sources/arch-packaging/aurweb/test/test_relation_type.py`

- Status: `OK`
- Model-level tests for package relation types and seeded default records.
- - Tests custom creation (`Name="test-relation"`) and preseeded rows (`conflicts`, `provides`, `replaces`).

### `sources/arch-packaging/aurweb/test/test_rendercomment.py`

- Status: `OK`
- Comprehensive tests for comment rendering pipeline (`aurweb-rendercomment` + `update_comment_render`), including markdown parsing, sanitization, and linkification rules.
- - Config-mocked `repo-path` and `commit_uri` to test git commit linking.

### `sources/arch-packaging/aurweb/test/test_request_type.py`

- Status: `OK`
- Validates package request type model behavior and display-name mapping.
- - Tests creation, null-name normalization (`Name == ""`), and `name_display()` for `DELETION_ID`, `ORPHAN_ID`, `MERGE_ID`.

### `sources/arch-packaging/aurweb/test/test_requests.py`

- Status: `OK`
- Extensive integration suite for package request lifecycle routes and request utilities: open/create, auto-accept/auto-close logic, list filtering/pagination, and close actions.
- - Helpers/fixtures: `create_user`, `create_pkgbase`, `create_request`, `create_notification`, authenticated fixtures (`auser`, `pm_user`).

### `sources/arch-packaging/aurweb/test/test_routes.py`

- Status: `OK`
- Core route-level regression tests for shared/public endpoints and security header behavior.
- - Tests index, favicon redirect parity, language setting endpoint, invalid `next` rejection.

### `sources/arch-packaging/aurweb/test/test_rpc.py`

- Status: `OK`
- Large integration suite for RPC v5 behavior (classic `/rpc` and OpenAPI-like `/rpc/v5/*` endpoints), covering info/search/suggest semantics, validation errors, ETag/caching, rate limiting, JSONP, and result-limit enfo...
- - Rich data fixtures create packages, dependencies, relations, groups/licenses, keywords, co-maintainers, and votes.

### `sources/arch-packaging/aurweb/test/test_rss.py`

- Status: `OK`
- Tests RSS feed endpoints for package submissions and modifications, including item ordering/limits and cache-header behavior.
- - Fixture creates 101 packages to verify hard limit of 100 feed items.

### `sources/arch-packaging/aurweb/test/test_session.py`

- Status: `OK`
- Model tests for session persistence, case handling, and unique SID generation behavior.
- - Fixtures: `user`, `session`.

### `sources/arch-packaging/aurweb/test/test_spawn.py`

- Status: `OK`
- Validates process orchestration utilities for local server spawning and nginx config generation.
- - Fake process abstractions: `FakeProcess`, `MockFakeProcess`.

### `sources/arch-packaging/aurweb/test/test_ssh_pub_key.py`

- Status: `OK`
- Tests SSH public key model behavior and fingerprint extraction helper.
- - Constant sample key `TEST_SSH_PUBKEY`.

### `sources/arch-packaging/aurweb/test/test_statistics.py`

- Status: `OK`
- Tests statistics counter calculations and Prometheus gauge export updates.
- - Fixtures generate controlled dataset with varied package ages, maintainer status, and request states.

### `sources/arch-packaging/aurweb/test/test_templates.py`

- Status: `OK`
- Covers template helper registration, context creation, pager rendering, commit-hash footer rendering, and package details partial correctness.
- - Decorator registrations: `@register_filter("func")`, `@register_function("function")`; duplicate function key must raise `KeyError`.

- ... 7 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
