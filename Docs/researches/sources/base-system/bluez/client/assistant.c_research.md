# assistant.c research

## Purpose
Implements `assistant` submenu around `org.bluez.MediaAssistant1` objects, enabling listing/showing assistants and pushing metadata/device/Broadcast Code QoS information.

## Important symbols and config
- Interface constant: `MEDIA_ASSISTANT_INTERFACE`.
- Core model: `assistant_config` with proxy/state/device/metadata/QoS.
- Proxy lifecycle handlers: `proxy_added`, `proxy_removed`, `property_changed`.
- Push flow:
  - `cmd_push_assistant` chooses metadata or device prompt path.
  - Optional Broadcast Code prompt when encrypted stream requires it.
  - Final DBus method: `Push` with dict (`Metadata`, `Device`, optional `QoS/BCode`).

## Dependencies
- `gdbus/gdbus.h`, GLib lists/memory.
- Shared helpers: `util_memdup`, shell prompt APIs, `print_iter/print_property`.
- Bluetooth headers for QoS/UUID context.

## Integration role
Command bridge for Bluetooth media-assistant interactions; tracks discovered assistant proxies and submits stream-context parameters to peers.

## Risks and caveats
- `assistant_get_qos` loop condition appears incorrect (`while arg_type != DBUS_TYPE_DICT_ENTRY`), likely skipping intended dictionary parsing.
- `push_reply` frees `cfg` and `cfg->meta` but not `cfg->device`, causing leak.
- `str2bytearray` mutates input string (`strsep`) after casting from const prompt input.
- Similar single-client global pattern as other submenus; not multi-session safe.

## Study notes
- `State == local` triggers device-path prompt; otherwise metadata prompt.
- Broadcast Code auto mode uses all-zero 16-byte code.
- Good example of staged shell prompts feeding one async DBus action.
