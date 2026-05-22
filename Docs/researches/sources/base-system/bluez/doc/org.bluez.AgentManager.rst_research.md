# Research: sources/base-system/bluez/doc/org.bluez.AgentManager.rst

## Purpose
Documents `org.bluez.AgentManager1` for registering pairing agents and selecting default agent.

## Important symbols/config
- Methods: `RegisterAgent(agent, capability)`, `UnregisterAgent(agent)`, `RequestDefaultAgent(agent)`.
- Capability values include `DisplayOnly`, `DisplayYesNo`, `KeyboardOnly`, `NoInputNoOutput`, `KeyboardDisplay`.
- One agent per application connection.

## Dependencies and relations
- Registered agent must implement `org.bluez.Agent1`.
- Used directly by `bluetoothctl`.

## Integration role
Global dispatch point deciding which agent handles authentication prompts.

## Risks and edge cases
- Incorrect capability declaration can force unsuitable pairing method.
- Default-agent elevation may require additional system permission.

## Study notes
- For generic apps, defer to default agent unless custom pairing UX is required.
