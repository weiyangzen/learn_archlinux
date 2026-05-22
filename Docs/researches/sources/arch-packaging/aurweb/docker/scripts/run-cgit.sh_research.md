# Research: `sources/arch-packaging/aurweb/docker/scripts/run-cgit.sh`

## Purpose
Runs cgit CGI through uWSGI on a caller-supplied TCP socket port.

## Important symbols and config
- `exec uwsgi --socket 0.0.0.0:${1}`: binds all interfaces using first CLI arg as port.
- `--plugins cgi`: enables CGI plugin.
- `--cgi /usr/share/webapps/cgit-aurweb/cgit.cgi`: target CGI entrypoint for aurweb cgit packaging.

## Dependencies
- External command: `uwsgi`.
- uWSGI CGI plugin availability.
- Installed cgit script at `/usr/share/webapps/cgit-aurweb/cgit.cgi`.
- Port argument (`$1`) provided by orchestration.

## Integration role
- Exposes cgit service endpoint consumed by reverse proxy (nginx) in the containerized stack.
- Dedicated service launcher, separate from main FastAPI app and smartgit backend.

## Risks
- No argument validation for missing/invalid port.
- Binds to `0.0.0.0`; access control must be enforced upstream by network policy/reverse proxy.

## Study notes
- This script intentionally isolates cgit process model from other web workloads.
