# Research: sources/arch-packaging/aurweb/conf/fcgiwrap.socket.proto

## Purpose
Systemd socket unit prototype for `fcgiwrap`, defining the FastCGI Unix socket endpoint and permissions.

## Important Symbols and Config
- `[Socket]`:
  - `ListenStream=/run/fcgiwrap.sock`
  - `SocketUser=http`
  - `SocketGroup=http`
  - `SocketMode=0700`
- `[Install]`:
  - `WantedBy=sockets.target`

## Dependencies
- Systemd socket activation.
- Web server/runtime processes able to operate as `http:http`.
- Matching `fcgiwrap.service` for on-demand service startup.

## Integration Role
Entry point for CGI request handoff from web server to `fcgiwrap`; controls who can open the socket and where it is mounted in runtime filesystem.

## Risks
- `0700` makes socket access exclusive to `http` user/group; misaligned service identities will fail hard.
- `/run` path is ephemeral; startup ordering and service dependencies must ensure consistent recreation.

## Study Notes
- Permission model is strict by design; verify user mapping in nginx/lighttpd/apache configs.
- Review together with service unit to validate socket-activation flow.
