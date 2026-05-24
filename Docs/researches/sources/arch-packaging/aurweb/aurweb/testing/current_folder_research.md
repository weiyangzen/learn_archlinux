# Folder Research: sources/arch-packaging/aurweb/aurweb/testing

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 9
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/testing/__init__.py`

- Status: `OK`
- Provides `setup_test_db(*args)` to reset aurweb database tables for isolated tests. It is a shared test helper intended to clear table contents before fixtures or test cases run.
- - `setup_test_db(*args)`: main utility.

### `sources/arch-packaging/aurweb/aurweb/testing/alpm.py`

- Status: `OK`
- Implements `AlpmDatabase`, a fake libalpm repository/database manager for tests. It creates package metadata directories and compiles a `test.db` archive to simulate repository state.
- - `AlpmDatabase.repo = "test"`: fixed repository namespace.

### `sources/arch-packaging/aurweb/aurweb/testing/email.py`

- Status: `OK`
- Defines an `Email` helper class that reads, parses, decodes, counts, resets, and dumps email artifacts generated during tests. It maps email files to current pytest test context.
- - `Email.TEST_DIR = "test-emails"`: storage directory.

### `sources/arch-packaging/aurweb/aurweb/testing/filelock.py`

- Status: `OK`
- Provides a lightweight inter-process file lock helper (`FileLock`) for test setup coordination, using POSIX named semaphores and a marker file.
- - `default_on_create(path)`: logs lock-acquired/setup event.

### `sources/arch-packaging/aurweb/aurweb/testing/git.py`

- Status: `OK`
- Implements `GitRepository`, a test utility that initializes and manages a local `aur.git` repository, then writes/commits package metadata (`PKGBUILD`, `.SRCINFO`) for package-centric tests.
- - `GitRepository(tmpdir)`: initializes `FileLock` for `aur.git` and one-time setup.

### `sources/arch-packaging/aurweb/aurweb/testing/html.py`

- Status: `OK`
- Offers compact HTML parsing helpers for tests to extract common message lists (errors/successes) from rendered pages.
- - Module-level `parser = etree.HTMLParser()`.

### `sources/arch-packaging/aurweb/aurweb/testing/prometheus.py`

- Status: `OK`
- Contains a single test helper to reset in-memory Prometheus-related counters/registries between tests.
- - `clear_metrics()`: clears `prometheus.PACKAGES`, `REQUESTS`, `SEARCH_REQUESTS`, and `USERS` containers.

### `sources/arch-packaging/aurweb/aurweb/testing/requests.py`

- Status: `OK`
- Defines fake request-related classes (`User`, `Client`, `URL`, `Request`) to emulate minimal FastAPI request context in tests without requiring full framework objects.
- - `User`:

### `sources/arch-packaging/aurweb/aurweb/testing/smtp.py`

- Status: `OK`
- Provides fake SMTP client classes (`FakeSMTP`, `FakeSMTP_SSL`) for deterministic email-sending tests without network dependency.
- - `FakeSMTP` state fields:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
