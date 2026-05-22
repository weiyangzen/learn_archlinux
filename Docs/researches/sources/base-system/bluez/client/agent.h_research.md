# agent.h research

## Purpose
Declares public agent-control functions and completion status check.

## Important symbols and config
- `agent_register`, `agent_unregister`, `agent_default`.
- `dbus_bool_t agent_completion(void)` to indicate active pending agent interaction.

## Dependencies
- Caller must provide DBus connection and manager proxy context.

## Integration role
Used by shell command layer to manage Agent1 lifecycle and default-agent requests.

## Risks and caveats
- Completion API is global-state based, not scoped by manager/session.

## Study notes
- Minimal surface; all behavior is centralized in `agent.c`.
