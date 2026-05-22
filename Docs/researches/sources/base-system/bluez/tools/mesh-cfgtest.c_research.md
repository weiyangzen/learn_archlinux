# Research: `sources/base-system/bluez/tools/mesh-cfgtest.c`

## Purpose
Automated mesh configuration integration test harness using `ell` tester + D-Bus. It spins up `bluetooth-meshd`, constructs client/server app objects, performs startup provisioning/key bootstrap, then validates configuration message exchanges and expected responses.

## Important symbols and configuration
- Primary app models: `client_app` and `server_app` with element/model layouts.
- Startup chain (`startup_chain`) sequence:
  1. `create_network`
  2. `import_node`
  3. `attach_node`
  4. `import_subnet`
  5. `import_remote`
  6. `add_netkey`
  7. `create_appkey`
  8. `add_appkey`
- Test vectors defined as static request/response buffers (for TTL set, bind, composition read, etc.).
- Response validation in `dev_msg_recv_call()`, including relaxed model-order check via `check_device_composition()`.

## Dependencies
- `ell` modules: D-Bus client/server APIs, tester framework, queue utilities.
- BlueZ mesh constants/interfaces (`mesh-defs.h`, `mesh.h`).
- External runtime dependency: launches `mesh/bluetooth-meshd` from build tree.

## Integration role
Provides regression coverage for mesh config workflows and wire-format correctness across D-Bus API boundaries and daemon behavior.

## Risks and notable issues
- Environment-sensitive assumptions: `/proc/self/exe`, writable `/tmp/mesh`, and nearby `bluetooth-meshd` binary path.
- Cleanup/destructive behavior in test temp tree removal (`nftw` over fixed test dir).
- High coupling to exact response bytes can be brittle across protocol or daemon behavior changes.

## Study notes
- `init_startup_chain()` is the best map for pre-test state setup.
- Use `tester_add_with_response` and explicit `exp_rsp` blocks to trace each expected transaction.
- Good reference for building structured D-Bus payloads with `l_dbus_message_builder`.
