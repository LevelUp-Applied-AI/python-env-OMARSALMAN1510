# Docker Notes — Day 9

## Docker Version

Client:
 Version:           28.3.3
 API version:       1.51
 Go version:        go1.24.5
 Git commit:        980b856
 Built:             Fri Jul 25 11:36:03 2025
 OS/Arch:           windows/amd64
 Context:           desktop-linux

Server: Docker Desktop 4.45.0 (203075)
 Engine:
  Version:          28.3.3
  API version:      1.51 (minimum version 1.24)
  Go version:       go1.24.5
  Git commit:       bea959c
  Built:            Fri Jul 25 11:34:00 2025
  OS/Arch:          linux/amd64
  Experimental:     false

## Hello World Test

Hello from Docker!
This message shows that your installation appears to be working correctly.

## Postgres Container

Command used:
docker run -d --name pg-prework -e POSTGRES_PASSWORD=prework -p 5432:5432 postgres:15-alpine

Container ID:
6b03f6417e09a3fc625c883c99d311f9b95a4413f7ac66350985040082528dd5

Running containers (docker ps):

CONTAINER ID   IMAGE              COMMAND                  STATUS
6b03f6417e09   postgres:15-alpine "docker-entrypoint.s…"   Up

## Postgres Startup Logs

database system is ready to accept connections

## Stop and Restart

docker stop pg-prework
pg-prework

docker restart pg-prework
pg-prework

Logs after restart:

database system is ready to accept connections

## Issues Encountered

At first Docker daemon was not reachable.  
After restarting Docker Desktop everything worked normally.