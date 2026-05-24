# Research: sources/virtualization-containers/crun/python/crun_python.c

Source group: `group-029457-922283950614`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/crun/python/crun_python.c`

**Purpose**
- CPython extension module (`python_crun`) that wraps `libcrun` APIs so Python can load OCI specs, create/run/manage containers, query state, and generate default specs.

**Important symbols / configuration**
- Capsule tags: `CONTEXT_OBJ_TAG`, `CONTAINER_OBJ_TAG` enforce typed opaque handles in Python.
- Error bridge: `set_error(libcrun_error_t *err)` converts libcrun errors to `PyExc_RuntimeError`.
- Context builder: `make_context(...)` exposes key runtime options:
  - `id`, `bundle`, `state_root`, `systemd_cgroup`, `notify_socket`, `detach`, `no_new_keyring`, `force_no_cgroup`, `no_pivot`.
- Core exported methods in `CrunMethods`:
  - `load_from_file`, `load_from_memory`, `run`, `create`, `delete`, `kill`, `list`, `status`, `update`, `spec`, `make_context`, `set_verbosity`, `get_verbosity`.
- Verbosity constants exported at init:
  - `VERBOSITY_ERROR`, `VERBOSITY_WARNING`, `VERBOSITY_DEBUG`.

**Dependencies**
- Python C API (`Python.h`, capsules, method table, module init).
- `libcrun` public APIs (`container.h`, `status.h`, `utils.h`, `error.h`).
- JSON/parser path in `container_update` (`json_object`, `parse_json_file`, schema-generated process parser/free functions).
- libc helpers (`asprintf`, `fmemopen`, `strerror`, `malloc/free`).

**Integration role**
- Thin binding layer between Python callsites and OCI runtime operations.
- Releases GIL (`Py_BEGIN_ALLOW_THREADS`/`Py_END_ALLOW_THREADS`) around blocking libcrun operations, allowing concurrent Python threads during container actions.

**Risks / issues spotted**
- `free_context` exists but is never attached as capsule destructor in `make_context` (`PyCapsule_New(..., NULL)`), so context allocations likely leak.
- `free_container` frees `ctr->container_def` but not `ctr` itself; potential container object leak unless ownership is external.
- `container_start` is implemented but not exported in `CrunMethods` (dead/unreachable API from Python).
- `CrunMethods` includes duplicate `"spec"` entries (redundant, maintenance risk).
- Fixed 4096-byte buffers in `status`/`spec` paths can truncate output.
- Several unused locals (`status`, `ctx_obj`, `ctx`, `err`) suggest code drift and possible maintenance debt.
- `set_error` assumes `err` and `*err` are valid; if libcrun returns error without populating, dereference risk.

**Study notes**
- This file is primarily ABI glue; correctness hinges on ownership/lifetime contracts with `libcrun`.
- Good next reading target: libcrun functions used here (`libcrun_container_*`) to verify expected allocation/free responsibilities and whether these leak concerns are real vs intentional ownership transfer.


