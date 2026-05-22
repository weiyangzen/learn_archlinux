# Research: sources/base-system/bluez/doc/bluetoothctl-hci.rst

- Purpose: Documents direct HCI submenu commands in `bluetoothctl` for raw controller interaction.
- Important symbols/config: `open`, `cmd`, `send`, `register`, `unregister`, `close`; explicit note that this bypasses BlueZ D-Bus API via HCI socket.
- Dependencies: Controller/channel availability (raw/user), correct opcode/event/data framing knowledge.
- Integration role: Low-level diagnostics/prototyping interface for command/event testing below normal BlueZ abstractions.
- Risks: Easy to desynchronize controller state, especially on user/raw channels; malformed commands/data can cause hard-to-debug behavior.
- Study notes: Treat as expert/debug mode and pair with btmon tracing when validating custom opcodes.
