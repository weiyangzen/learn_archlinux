## `sources/gaming/wine/dlls/ntdll/unix/file.c` (chunk `f782b3d22f55-00002-of-00002`)

### Purpose
This chunk implements object metadata query/set paths in Wine’s NTDLL Unix layer, specifically:
- Tail of `NtQueryObject(...)` handling several `OBJECT_INFORMATION_CLASS` cases.
- Full `NtSetInformationObject(...)` with support for handle flag updates.

### Important symbols and configuration
- `NtSetInformationObject(HANDLE, OBJECT_INFORMATION_CLASS, void*, ULONG)`
- `ObjectTypeInformation`, `ObjectTypesInformation`, `ObjectHandleFlagInformation` switch cases.
- `OBJECT_TYPE_INFORMATION`, `OBJECT_TYPES_INFORMATION`, `OBJECT_HANDLE_FLAG_INFORMATION`.
- Wine server request macros and helpers:
  - `SERVER_START_REQ(...)` / `SERVER_END_REQ`
  - `wine_server_call(req)`
  - `wine_server_obj_handle(handle)`
  - `wine_server_set_reply(req, buffer, size)`
- Status/error handling:
  - `STATUS_SUCCESS`
  - `STATUS_INFO_LENGTH_MISMATCH`
  - `STATUS_BUFFER_OVERFLOW`
  - `STATUS_INVALID_BUFFER_SIZE`
  - `STATUS_NOT_IMPLEMENTED`
- Handle flags:
  - `HANDLE_FLAG_INHERIT`
  - `HANDLE_FLAG_PROTECT_FROM_CLOSE`

### Dependencies
- Strong dependency on Wine server RPC contract (`get_object_type`, `get_object_types`, `set_handle_info`) and reply layout (`struct object_type_info`, `reply->count`, `reply->old_flags`, `reply->total`).
- Depends on Windows-compatible structure sizing/alignment behavior (`DWORD_PTR` alignment, `MaximumLength`, explicit null terminator accounting).

### Integration role
- Acts as compatibility bridge between Windows NT object APIs and Wine server internals.
- Converts server-side object type data into Windows ABI-visible output buffers.
- Enforces NT-style buffer-sizing semantics (`used_len` out-size + mismatch status).
- Supports querying and setting inheritable/protect-close handle flags through shared server request path.

### Risks / edge cases
- Fixed temporary allocation in `ObjectTypesInformation` (`size` assumes max ~32 types, avg 16 chars) can underfit; currently only logs `FIXME` on overflow status.
- Manual pointer arithmetic and alignment (`total`, `pos`, casted pointer moves) are error-prone if server reply format changes.
- Buffer length checks vary by case; correctness relies on exact structure and terminator size math.
- Unsupported info classes return `STATUS_NOT_IMPLEMENTED`, which may cause app compatibility gaps.

### Study notes
- Trace the corresponding server-side handlers for `get_object_type(s)` and `set_handle_info` to verify reply-size guarantees.
- Compare `ObjectTypesInformation` packing/alignment with native Windows behavior for ABI fidelity.
- Investigate whether dynamic resize/retry should replace fixed-size `malloc(size)` for object types enumeration.
- Review call sites relying on `ObjectHandleFlagInformation` query path (implemented via `set_handle_info` with zero mask) to ensure semantics match expectations.
