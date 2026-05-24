# Research: sources/base-system/dbus/test/data/valid-config-files-system/system.d/test.conf

Source group: `group-001453-76544e3aba33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/data/valid-config-files-system/system.d/test.conf`

### Purpose
A **valid D-Bus system bus config test fixture** demonstrating “default deny + explicit allow” policy hole-punching:
- one privileged user can own/send for a service
- other clients can only receive specific broadcasts from that service owner

### Important Symbols / Configuration
- `<!DOCTYPE busconfig ... busconfig.dtd>`: declares D-Bus config schema.
- `<policy user="root">`
  - `<allow own="org.foo.FooService"/>`: permits `root` to own this bus name.
  - `<allow send_interface="org.foo.FooBroadcastInterface"/>`: permits sending on that interface.
- `<policy context="default">`
  - `<allow receive_interface="org.foo.FooBroadcastInterface" receive_sender="org.foo.FooService"/>`:
    allows receive only for that interface and only when sender is the `FooService` owner.

### Dependencies
- D-Bus daemon config parser and policy engine.
- D-Bus config DTD (`busconfig.dtd`) reference.
- Test harness under `dbus/test/data/valid-config-files-system/...` that treats this as a valid input.

### Integration Role
Used by config-validation/system-policy tests to verify:
- parser accepts this structure as valid
- policy attributes (`own`, `send_interface`, `receive_interface`, `receive_sender`) are accepted together in expected contexts

### Risks / Edge Considerations
- Security intent depends on surrounding baseline policy (comment assumes deny-all baseline).
- Restriction is interface/name-based; incorrect name ownership assumptions could weaken intent.
- As test data with placeholder names, it should not be copied to production unchanged.

### Study Notes
- Good minimal example of split policy scopes:
  - identity-scoped rule (`user="root"`)
  - global/default receive rule (`context="default"`)
- Shows D-Bus policy model pattern: constrain ownership/sending first, then narrowly permit receivers.

