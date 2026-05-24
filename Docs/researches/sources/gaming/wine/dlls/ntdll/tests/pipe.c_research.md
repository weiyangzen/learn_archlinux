# Research: sources/gaming/wine/dlls/ntdll/tests/pipe.c

Source group: `group-019250-ddf280e6b5ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/tests/pipe.c`

- **Purpose:** Exhaustive Wine `ntdll` conformance tests for named-pipe behavior at Native API level (`NtCreateNamedPipeFile`, `NtFsControlFile`, `NtReadFile`, cancel APIs, info/security queries), including many edge/error states.
- **Important symbols/configuration:** Dynamic function-pointer loading in `init_func_ptrs()` gates coverage; core helpers include `create_pipe()`, `listen_pipe()`, `wait_pipe()`, `create_pipe_pair()`, `pipe_for_each_state()`. Key constants include `FSCTL_PIPE_*`, `FILE_SYNCHRONOUS_IO_ALERT/NONALERT`, test names (`testpipe`, `testpipe_nt`, `PIPENAME`), and global APC flags (`ioapc_called`, `userapc_called`).
- **Major coverage areas:**  
  `test_create*` (creation/access/share validation), `test_overlapped`, `test_alertable`/`test_nonalertable`, `test_cancelio`/`test_cancelsynchronousio`, `test_completion`, `test_blocking`, `read_pipe_test`, `test_transceive`, `test_volume_info`, `test_filepipeinfo`, `test_file_info`, `test_security_info`, `test_empty_name`, `test_pipe_names`, `test_async_cancel_on_handle_close`, and state-machine checks (`FILE_PIPE_*_STATE`) with and without queued data.
- **Dependencies:** `wine/test.h` assertion framework (`ok`, `todo_wine`, `broken`, `win_skip`), `ntdll.dll` native exports, `kernel32` threading/APC/process APIs, security/token APIs, and Windows pipe/file/object manager semantics.
- **Integration role:** Acts as a regression/spec lock for Wine’s named-pipe implementation, especially undocumented/native corner cases (completion signaling, APC delivery timing, cancellation semantics, object naming/path rules, and security descriptor propagation).
- **Risks and study notes:** Timing-sensitive assertions (`Sleep(1)`, polling loops) can be flaky; many OS-version branches (`broken`, `todo_wine`) indicate known divergence windows; early returns when optional APIs are missing reduce exercised surface; valuable file for understanding handle-signaling precedence (event vs handle vs IOCP vs APC), pipe state transitions, and Native API error-code contracts.

## `sources/gaming/wine/dlls/ntdll/tests/port.c`

- **Purpose:** Conformance tests for legacy LPC port APIs in `ntdll` (`NtCreatePort`, `NtConnectPort`, `NtReplyWaitReceivePort`, request/reply flow, and thread-termination notifications).
- **Important symbols/configuration:** Uses dual message layouts via `union lpc_message` to handle WoW64 (`LPC_MESSAGE64`) vs native (`LPC_MESSAGE`). Core routines: `ProcessConnectionRequest()`, `ProcessLpcRequest()`, `test_ports_client()`, `test_ports_server()`. Message types validated include `LPC_CONNECTION_REQUEST`, `LPC_DATAGRAM`, `LPC_REQUEST`, `LPC_REPLY`, `LPC_CLIENT_DIED`.
- **Dependencies:** Runtime-loaded `ntdll` exports, `IsWow64Process` from `kernel32`, Wine test macros, and thread orchestration (`CreateThread`, `WaitForSingleObject`).
- **Integration role:** Verifies end-to-end client/server LPC handshake and message lifecycle, ensuring Wine’s low-level IPC compatibility for software relying on native LPC behavior.
- **Risks:** Highly platform/privilege-dependent (`STATUS_ACCESS_DENIED`, `STATUS_NOT_IMPLEMENTED`, `STATUS_INVALID_HANDLE` branches); fragile against structure-layout mistakes under WoW64; tests assume strict message content/order and fixed-size payload handling.
- **Study notes:** Good minimal reference for LPC request/reply sequencing and accept/complete connect flow; also highlights how architecture differences affect raw Native API struct packing and why tests branch on `is_wow64`.

