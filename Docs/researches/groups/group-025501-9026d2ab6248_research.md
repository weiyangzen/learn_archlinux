## FILE: `sources/multimedia/libcamera/utils/codegen/ipc/tools/diagnosis/crbug_1001171.py`

### Purpose
Temporary diagnostic helper for Chromium bug `crbug.com/1001171`. It wraps code execution and, on `LookupError`, dumps Python import-path state to aid debugging, then re-raises the exception.

### Important Symbols / Configuration
- `DumpStateOnLookupError()`:
  - `@contextlib.contextmanager`-based wrapper.
  - Behavior:
    1. `yield` runs caller code.
    2. On `LookupError`, prints structured diagnostics.
    3. Re-raises original error (`raise`) to preserve failure semantics.
- Diagnostic output includes:
  - Each `sys.path` entry with classification:
    - `missing`, `link -> <realpath>`, `file`, `dir`, `unknown`.
  - Special-case probe for entries ending in `lib/python2.7`:
    - Checks `<realpath>/encodings`.
    - Prints directory contents or missing/type mismatch.

### Dependencies
- Standard library only:
  - `contextlib` (context manager helper)
  - `os` (path/file inspection)
  - `sys` (`sys.path` introspection)
  - `__future__.print_function` for cross-version print compatibility.

### Integration Role
- Designed to be used as:
  ```python
  with DumpStateOnLookupError():
      # code that may trigger import/encoding LookupError
  ```
- Acts as instrumentation around fragile import/runtime setup in codegen IPC tooling.
- Explicitly marked removable once upstream bug is fixed.

### Risks / Caveats
- Python-version coupling: special handling targets `python2.7` path layout; less useful for Python 3-only environments.
- Potential noisy logs: printing full `sys.path` and directory listings may be verbose.
- Information exposure risk in shared logs (filesystem layout leakage).
- Temporary code can become stale technical debt if bug is resolved but helper remains.

### Study Notes
- This is defensive observability, not business logic.
- Key troubleshooting signal: mismatch between `sys.path` entries and expected stdlib `encodings` package availability.
- Re-raise pattern is correct for non-invasive diagnostics (no exception swallowing).
