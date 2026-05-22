# tester.h Research

## Purpose
Public interface for the BlueZ shared test harness.

## Important Symbols and Config
- Convenience byte macros: `data(...)`, `IOV_DATA(...)`, `IOV_NULL` for compact expected packet definitions.
- Lifecycle: `tester_init()`, `tester_run()`.
- Logging/verbosity APIs: `tester_print`, `tester_warn`, `tester_debug`, `tester_monitor`.
- Test registration and state APIs: `tester_add_full`, `tester_add`, `tester_get_data`.
- Stage transition helpers (`tester_pre_setup_complete`, `tester_setup_failed`, `tester_teardown_complete`, etc.).
- Async wait helper: `tester_wait()`.
- IO scripting helpers: `tester_setup_io`, `tester_io_send`, `tester_io_set_complete_func`, `tester_shutdown_io`.

## Dependencies
- Standard integer/size types and `struct iovec`.

## Integration Role
Forms the stable API consumed by test programs in BlueZ tree to declare and drive tests.

## Risks and Edge Cases
- API is callback-order sensitive; misuse can strand a test stage.
- `tester_get_data()` returns raw user pointer with caller-managed lifetime.

## Study Notes
- Header is intentionally declarative and delegates complex behavior to `tester.c`.
