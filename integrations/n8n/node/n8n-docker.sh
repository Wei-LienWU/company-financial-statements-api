#!/bin/sh
# Runs the official Docker image of n8n like the command `n8n`: from version 3, n8n is not on npm.
# N8N_HOME_DIR is the home folder of the container. Without arguments it starts the server.
exec docker run --rm --network host -u "$(id -u):$(id -g)" \
  -e HOME=/home/node -e N8N_DIAGNOSTICS_ENABLED=false -e N8N_VERSION_NOTIFICATIONS_ENABLED=false \
  -e N8N_UNVERIFIED_PACKAGES_ENABLED=true \
  -v "$N8N_HOME_DIR:/home/node" -v /tmp:/tmp "${N8N_IMAGE:-docker.n8n.io/n8nio/n8n:stable}" "$@"
