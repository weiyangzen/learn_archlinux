# Research: sources/base-system/gawk/old-extension/testdbarray.awk

Source group: `group-002137-f08fbd995c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/old-extension/ChangeLog`
- **Purpose:** Historical maintenance/release log for the `old-extension` examples and support code.
- **Important symbols/configuration:** Version milestones (`4.2.0` → `5.4.0`), migration note (2013 move from `extension/`), and targeted fixes (`bindarr.c`, `fileop.c`, `spec_array.c`).
- **Dependencies:** Tracks coupling between AWK scripts and C shared objects (`bindarr`, `fileop`, `sparr/spec_array`).
- **Integration role:** Establishes provenance of the “old mechanism” extension set and confirms it is still periodically refreshed for packaging/release.
- **Risks:** Indicates compatibility churn over time; examples may compile but still represent legacy APIs/idioms.
- **Study notes:** Use as timeline when reconciling behavior differences across gawk versions (notably 2013 move + later release-tar updates).

### `sources/base-system/gawk/old-extension/bindarr.c`
- **Purpose:** Implements legacy `bind_array` / `unbind_array` builtins to attach AWK callback functions to array operations.
- **Important symbols/configuration:**  
  - `bind_array_func[]`: operation hooks (`length/lookup/exists/clear/remove/list/store`).  
  - `bfn[]`: callback names expected in AWK config array (`init`, `fini`, `count`, `exists`, `lookup`, `store`, `delete`, `clear`, `fetchall`).  
  - `array_t`: stores callback function nodes + copied config (`arg0`).
  - `array_func_call()`: guard against recursion via `symbol->a_opaque = NULL`.
- **Dependencies:** `awk.h` internals (`NODE`, `assoc_*`, interpreter opcodes, `make_old_builtin`), AWK-side callback arrays (e.g., `dbarray.awk`, `record.awk`).
- **Integration role:** Core bridge allowing AWK code to virtualize array semantics while keeping underlying storage in `symbol->xarray`.
- **Risks:**  
  - Fatal-on-error behavior (negative callback return aborts execution).  
  - Tight coupling to internal `NODE`/interpreter details (legacy ABI fragility).  
  - Reentrancy restrictions (bound arrays cannot be accessed recursively in callbacks).
- **Study notes:** Read with `dbarray.awk` and `record.awk` to map callback contract and expected return/error semantics.

### `sources/base-system/gawk/old-extension/dbarray.awk`
- **Purpose:** Example persistent associative array backed by SQLite through `bindarr` callbacks.
- **Important symbols/configuration:**  
  - `db_bind(arr, database, table)` registers `_db_*` handlers.  
  - `sq["sqlc"]` and `sq["sqlc2"]` configure sqlite3 coprocess commands (`-nullvalue`, `-line` for fetchall parser).  
  - Escaping via `gensub(/'/, "''", "g", ...)`.
- **Dependencies:** Requires `bindarr.so` (`extension("./bindarr.so")`) and external `sqlite3` CLI via coprocess `|&`.
- **Integration role:** Demonstrates delayed read-through, write-through, and full-load behaviors for external persistence.
- **Risks:**  
  - SQL built by string interpolation (manual quote escaping only).  
  - Schema check is brittle regex against `.schema` output format.  
  - Heavy process I/O and `close()` error handling can be platform-sensitive.
- **Study notes:** Callback return convention is critical: `0` success, negative triggers `bindarr` fatal with `ERRNO`.

### `sources/base-system/gawk/old-extension/fileop.c`
- **Purpose:** Legacy builtin extension for binary/file operations (`fread`, `fwrite`, `fseek`, `ftruncate`, `flush`, `fclose`, `filesize`, `file_exists`, `unlink`).
- **Important symbols/configuration:**  
  - `file_t` linked list caches open files by `(path, mode flags)`.  
  - `file_open()` optionally opens or only resolves existing handle (`do_open`).  
  - `mode2flags()` parses C-style mode strings including optional `b`.
- **Dependencies:** `awk.h` runtime; libc/POSIX file APIs (`fopen`, `fseek`, `ftruncate`, `stat`, `unlink`).
- **Integration role:** Provides low-level I/O primitives used by AWK examples like `record.awk`.
- **Risks:**  
  - `fclose` assumes target file is list head (`assert(files == f)`), fragile if close order differs.  
  - Fatal on open failures; mixed error signaling (`ERRNO` updates vs immediate fatal).  
  - Legacy mode parsing quirks (`'w'` accepted as second char after `'r'`).
- **Study notes:** `dlunload()` closes remaining handles; understand lifecycle when AWK code omits explicit `fclose`.

### `sources/base-system/gawk/old-extension/notes.mbx`
- **Purpose:** Archived mailing-list message documenting origin/design intent of new array interface work.
- **Important symbols/configuration:** Mentions branch `array-iface`, deferred loading concept, optional extension shutdown routine.
- **Dependencies:** Human context for `spec_array`/`sparr` and old-vs-new API discussions.
- **Integration role:** Explains why examples exist: proving custom array behavior and deferred loading patterns.
- **Risks:** Informal historical artifact; not normative implementation spec.
- **Study notes:** Useful for intent and rationale, especially around deferred loading and shutdown hooks.

### `sources/base-system/gawk/old-extension/record.awk`
- **Purpose:** Binds an array to fixed-length file records; element access maps to record I/O.
- **Important symbols/configuration:**  
  - `record(array, path, reclen, mode)` API (`mode` normalized to `"r"` or `"r+"`).  
  - `_record_*` callbacks implement count/exists/lookup/store/delete/clear/fetchall/init/fini.  
  - `reclen <= 0` means entire file treated as one record.
- **Dependencies:** Requires `fileop.so` and `bindarr.so`.
- **Integration role:** Practical hybrid example using bound-array hooks plus low-level binary file builtins.
- **Risks:**  
  - Deletion shifts file tail in-memory (`tmp = fread(...)`), expensive for large files.  
  - Cache coherence complexity (`symbol` cache + on-disk mutations).  
  - Strict fixed-length validation on writes; error path depends on `ERRNO`.
- **Study notes:** Good reference for read-through cache + write-through semantics; TODOs in header indicate known scalability limits.

### `sources/base-system/gawk/old-extension/sparr.c`
- **Purpose:** Demonstration extension for specialized arrays: dynamic `SYS` and deferred `READLINE`.
- **Important symbols/configuration:**  
  - `sdata_t` shares `load_file` + `filename` state.  
  - `fetch_SYS()` supplies `SYS["time"]` via `do_strftime(0)`.  
  - `store_SYS()` watches `SYS["readline"]` writes to trigger deferred load.
  - `load_READLINE()` populates `READLINE[i]` from file lines.
- **Dependencies:** `awk.h`, `spec_array.h`, and runtime registration functions from `spec_array.c`.
- **Integration role:** Concrete consumer of `register_dyn_array` and `register_deferred_array`.
- **Risks:**  
  - Static line buffer truncation/long-line handling is lossy.  
  - Shared mutable state between arrays can be subtle.  
  - Depends on internal node/reference discipline (`dupnode`, `unref`).
- **Study notes:** Read alongside `testsparr.awk` to understand trigger flow: assign `SYS["readline"]` then touch `READLINE`.

### `sources/base-system/gawk/old-extension/spec_array.c`
- **Purpose:** Infrastructure for two specialized array types: deferred-load arrays and dynamic fetch/store arrays.
- **Important symbols/configuration:**  
  - `array_t` stores callback pointers (`fetch_func`, `store_func`, `load_func`) + opaque `data`.  
  - `deferred_array_func[]` and `dyn_array_func[]` replace default array dispatch table.  
  - `SUPER(...)` macro delegates to standard `str_array_func` operations.
  - Public APIs: `register_deferred_array`, `register_dyn_array`, `unregister_array_s`.
- **Dependencies:** `awk.h` internals (`NODE`, `str_array_func`, `assoc_clear`, `null_array`), `spec_array.h`.
- **Integration role:** Core mechanism enabling `sparr`-style runtime hooks without rewriting all array behavior.
- **Risks:**  
  - Heavy reliance on internal node layout (`xarray` repurposed for callback metadata).  
  - Comments acknowledge structural fragility (“just enough free space”).  
  - Potential semantic edge cases around clear/unregister lifecycle (`FIXME` on `assoc_clear`).
- **Study notes:** This is the key technical layer; validate against current gawk internals before port/reuse.

### `sources/base-system/gawk/old-extension/spec_array.h`
- **Purpose:** Header declaring callback signatures and registration API for specialized arrays.
- **Important symbols/configuration:** `Fetch_func_t`, `Store_func_t`, `Load_func_t`, and three extern APIs.
- **Dependencies:** Requires `NODE` type from gawk core headers.
- **Integration role:** Contract boundary between extension modules (e.g., `sparr.c`) and `spec_array.c`.
- **Risks:** Minimal by itself; ABI depends on exact `NODE` semantics.
- **Study notes:** Use as authoritative callback prototypes when auditing/porting extension code.

### `sources/base-system/gawk/old-extension/steps`
- **Purpose:** Manual Linux build recipe for shared objects.
- **Important symbols/configuration:** Compile flags (`-fPIC -shared -DGAWK -DHAVE_CONFIG_H -I..`) and link targets (`sparr.so`, `bindarr.so`, `fileop.so`).
- **Dependencies:** GCC toolchain and parent-directory gawk headers/config.
- **Integration role:** Operational note for reproducing legacy extension binaries outside full build system.
- **Risks:** Hard-coded, dated commands; may not match modern build flags/paths.
- **Study notes:** Treat as historical quickstart, not canonical build system.

### `sources/base-system/gawk/old-extension/testdbarray.awk`
- **Purpose:** Smoke test for SQLite-backed bound array behavior.
- **Important symbols/configuration:** `db_bind(A, "testdb", "table_A")`, optional `-vINIT=1` reset via `delete A`, numeric index ordering with `PROCINFO["sorted_in"]`.
- **Dependencies:** `@include "dbarray.awk"` and its runtime dependencies (`bindarr.so`, sqlite3).
- **Integration role:** Demonstrates persistence across runs by appending timestamp entries.
- **Risks:** Test relies on environment state (`testdb` file/table existing or creatable).
- **Study notes:** Good minimal reproduction for verifying bind/callback flow and table lifecycle.

### `sources/base-system/gawk/old-extension/testrecord.sh`
- **Purpose:** Looping shell test for `record.awk` record deletion and iteration behavior.
- **Important symbols/configuration:** Generates `_rec.in`, repeatedly runs gawk with `record(r, infile, reclen, "r+")`, then `delete r[1]`.
- **Dependencies:** `../gawk`, `record.awk`, and extension `.so` files loadable at runtime.
- **Integration role:** Exercises cache+file mutation across multiple passes.
- **Risks:** Relative paths and in-place test file mutation; assumes executable `../gawk`.
- **Study notes:** Useful for regression around delete-shift semantics and output stability.

### `sources/base-system/gawk/old-extension/testsparr.awk`
- **Purpose:** Usage test for `sparr.so` specialized arrays.
- **Important symbols/configuration:**  
  - `extension("./sparr.so")`  
  - Reads `SYS["time"]`, sets `SYS["readline"]`, then checks `length(READLINE)` and prints contents.
- **Dependencies:** `sparr.so` (which depends on `spec_array` machinery).
- **Integration role:** End-to-end demo of dynamic fetch (`SYS`) and deferred loading (`READLINE`).
- **Risks:** File path assumptions (`sparr.c`, `testsparr.awk` in working dir), no error guard for missing files.
- **Study notes:** Confirms deferred-load trigger model: set control key first, data array populates on access.

