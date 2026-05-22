# Research: sources/arch-packaging/aurweb/aurweb/testing/filelock.py

## Purpose
Provides a lightweight inter-process file lock helper (`FileLock`) for test setup coordination, using POSIX named semaphores and a marker file.

## Important Symbols / Config
- `default_on_create(path)`: logs lock-acquired/setup event.
- `FileLock(tmpdir, name)`: builds lock path and marker file (`<name>.1`) inside tmpdir.
- `lock(on_create=default_on_create)`: acquires semaphore, checks marker, conditionally creates marker and runs setup callback; returns whether marker already existed.

## Dependencies
- `posix_ipc.Semaphore`, `O_CREAT` for IPC semaphore.
- Stdlib: `hashlib`, `os`.
- `aurweb.aur_logging` for logging.

## Integration Role
Used by higher-level test fixtures (notably git test repo setup) to ensure one-time initialization across potentially parallel test workers sharing temp roots.

## Risks
- SHA1-derived semaphore name collisions are unlikely but possible in theory.
- Marker file approach signals initialization completion but does not validate setup integrity.
- No timeout/retry strategy around semaphore acquisition.

## Study Notes
- Return value semantics: `True` means resource already initialized; `False` means current caller created it.
- Callback is executed inside critical section, avoiding duplicate expensive setup.
