# Research: sources/arch-packaging/aurweb/aurweb/testing/email.py

## Purpose
Defines an `Email` helper class that reads, parses, decodes, counts, resets, and dumps email artifacts generated during tests. It maps email files to current pytest test context.

## Important Symbols / Config
- `Email.TEST_DIR = "test-emails"`: storage directory.
- `Email(serial=1, autoparse=True)`: loads nth email for current test and parses by default.
- `email_prefix(suite=False)`: derives filename prefix from `PYTEST_CURRENT_TEST`; sanitizes `/ . , :` into `_`.
- `count()`: counts matching `<prefix>.<n>.txt` files.
- `_parse()`: parses MIME headers and base64-decodes payload when possible.
- `glue()`: reconstructs human-readable email (removes `Content-Transfer-Encoding` header).
- `dump(file=sys.stdout)`: prints all current test emails.

## Dependencies
- Stdlib: `email`, `base64`, `binascii`, `os`, `re`, `copy`, `sys`.
- Environment variable dependency: `PYTEST_CURRENT_TEST` for deterministic file naming.

## Integration Role
Acts as test-time introspection utility for notification flows. Test assertions can inspect decoded body and headers without duplicating parsing logic.

## Risks
- `parse()` is a no-op wrapper returning `self`; parsing actually occurs in constructor unless `autoparse=False`.
- `_parse()` rewrites email files with decoded content, mutating original artifacts.
- `count()` and file operations are not concurrency-safe; docstring warns about races outside pytest function scope.
- Constructor defaults (`user` style issue absent here) are fine; main state risk is filesystem contention in shared `TEST_DIR`.

## Study Notes
- Graceful fallback keeps raw payload when base64 decode fails.
- Useful debug pattern: call `Email.dump()` on test failure to emit all captured messages.
- Suite-level cleanup via `reset()` is prefix based and can preserve unrelated test suite artifacts.
