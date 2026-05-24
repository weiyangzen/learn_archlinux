# Folder Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 10
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/__init__.py`

- Status: `OK`
- Package marker for `archinstall.default_profiles.servers`. The file is intentionally empty.
- - No imports, classes, constants, or executable logic.

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/cockpit.py`

- Status: `OK`
- Defines a server profile that installs and enables Cockpit web administration.
- - `CockpitProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/docker.py`

- Status: `OK`
- Defines a Docker server profile and provisions user group membership for Docker access.
- - `DockerProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/httpd.py`

- Status: `OK`
- Defines an Apache HTTP server profile.
- - `HttpdProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/lighttpd.py`

- Status: `OK`
- Defines a Lighttpd server profile.
- - `LighttpdProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/mariadb.py`

- Status: `OK`
- Defines a MariaDB server profile and initializes the database data directory after installation.
- - `MariadbProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/nginx.py`

- Status: `OK`
- Defines an Nginx server profile.
- - `NginxProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/postgresql.py`

- Status: `OK`
- Defines a PostgreSQL server profile and initializes its data directory in post-install.
- - `PostgresqlProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/sshd.py`

- Status: `OK`
- Defines an OpenSSH daemon profile for remote access.
- - `SshdProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/servers/tomcat.py`

- Status: `OK`
- Defines a Tomcat application server profile.
- - `TomcatProfile(Profile)`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
