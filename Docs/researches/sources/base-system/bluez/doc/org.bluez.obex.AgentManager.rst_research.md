# File Research: sources/base-system/bluez/doc/org.bluez.obex.AgentManager.rst

## Purpose
Documents `org.bluez.obex.AgentManager1` for registering one OBEX authorization agent.

## Important Symbols / Config
- Methods: `RegisterAgent(agent)`, `UnregisterAgent(agent)`.
- Errors: `AlreadyExists`, `DoesNotExist`.
- Object path must exactly match registration on unregister.

## Dependencies
- Agent must implement `org.bluez.obex.Agent1`.
- Service endpoint is `org.bluez.obex` under `/org/bluez/obex`.

## Integration Role
Bootstraps authorization callbacks for inbound object push operations.

## Risks
- Single-agent expectation can conflict with multi-application environments.
- Agent disappearance drops authorization handling.

## Study Notes
- Registration should happen early in OBEX service startup to avoid unauthorized default behavior.
