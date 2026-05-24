# Research: sources/virtualization-containers/qemu/storage-daemon/qapi/qapi-schema.json

Source group: `group-036648-6b74f28c61aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/storage-daemon/qapi/meson.build`

### Purpose
Defines build-time QAPI code generation for `qemu-storage-daemon`, then registers generated outputs into the storage-daemon source set.

### Important symbols / configuration
- `qsd_qapi_files = custom_target(...)`
  - Target name: `QAPI files for qemu-storage-daemon`
  - `output: qapi_nonmodule_outputs`: expects standard non-module QAPI generated artifacts.
  - `input: [ files('qapi-schema.json') ]`: root schema entrypoint for this daemon.
  - `command: [ qapi_gen, '-o', 'storage-daemon/qapi', '@INPUT@' ]`: invokes QAPI generator with output dir scoped to storage-daemon QAPI tree.
  - `depend_files: [ qapi_inputs, qapi_gen_depends ]`: expands dependency graph to all schema inputs/generator dependencies.
- `qsd_ss.add(qsd_qapi_files.to_list())`
  - Integrates generated files into storage-daemon build source set.

### Dependencies
- Build variables/tools defined elsewhere: `qapi_nonmodule_outputs`, `qapi_gen`, `qapi_inputs`, `qapi_gen_depends`, `qsd_ss`.
- Input schema: `qapi-schema.json` in same directory.

### Integration role
Acts as the bridge between schema definition and compiled daemon artifacts. Without this target, schema changes would not produce updated QAPI C sources/headers for `qemu-storage-daemon`.

### Risks
- If `qapi_nonmodule_outputs` or shared generator assumptions drift, build breakage or missing generated files can occur.
- Incorrect dependency coverage would cause stale generated code (schema updated but target not rebuilt).

### Study notes
- Check where `qapi_nonmodule_outputs` is declared to understand exact generated file set.
- Trace `qsd_ss` aggregation to see when these generated files are compiled/linked.

---

## FILE: `sources/virtualization-containers/qemu/storage-daemon/qapi/qapi-schema.json`

### Purpose
Defines the storage-daemon QMP schema primarily as a curated subset of main QEMU QAPI modules, with ordering and documentation behavior controlled via includes.

### Important symbols / configuration
- Includes pragma first:
  - `{ 'include': '../../qapi/pragma.json' }`
- Explicit ordered includes for stable docs/codegen insertion behavior (per comment about first include effect):
  - Core/shared: `common.json`, `sockets.json`, `crypto.json`, `job.json`
  - Block domain: `block-core.json`, `block-export.json`
  - Additional control/interfaces: `char.json`, `authz.json`, `transaction.json`, `control.json`, `introspect.json`, `qom.json`
- Comments document a key constraint:
  - Storage-daemon reuses code from main schema for shared modules.
  - Array type generation may require main schema usage/definition even if only daemon-side needed.

### Dependencies
- Strong dependency on upstream/main QEMU QAPI schema files under `../../qapi/`.
- Depends on QAPI generator behavior regarding include insertion and type/array generation.

### Integration role
Serves as the canonical protocol surface for storage-daemon QMP while avoiding schema duplication. It composes existing QEMU protocol modules into a daemon-specific subset and drives generated API/docs via Meson target above.

### Risks
- Tight coupling to main schema internals: changes in shared modules can silently alter daemon protocol/types.
- Array-type caveat can cause missing generated types if only introduced in daemon schema without corresponding main-schema support.
- Include-order sensitivity affects generated documentation stability and possibly review diffs.

### Study notes
- For protocol deltas, diff included module sets against main QEMU schema entrypoint.
- Verify any new daemon-only type usage against the array-generation caveat before adding commands/events.
- Keep include list intentionally ordered and minimally duplicated to preserve deterministic docs/codegen.

