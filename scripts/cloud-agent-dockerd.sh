#!/usr/bin/env bash
# Bring up a working Docker Engine inside a Cursor Cloud Agent / nested VM.
#
# Cloud Agents run in a nested VM without systemd, so `dockerd` is not started
# automatically and the default `overlayfs` storage driver cannot mount here.
# This script is idempotent and safe to call from both `install` and `start`:
#   1. installs Docker if the base image / snapshot does not already have it;
#   2. pins the `fuse-overlayfs` storage driver (overlayfs fails to mount nested);
#   3. starts `dockerd` in the background if it is not already running;
#   4. disables bridge netfilter so same-bridge containers can talk at L2
#      (with br_netfilter enabled, container->container traffic is dropped);
#   5. makes the socket usable without sudo.
set -euo pipefail

log() { echo "[cloud-agent-dockerd] $*"; }

# 1. Install Docker Engine only when it is missing (snapshots already have it).
if ! command -v docker >/dev/null 2>&1; then
  log "Docker not found — installing Docker Engine..."
  sudo install -m 0755 -d /etc/apt/keyrings
  curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
  sudo chmod a+r /etc/apt/keyrings/docker.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
    | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
  sudo apt-get update -qq
  # -o Dpkg::Options=--force-conf* answers the fuse3 /etc/fuse.conf conffile
  # prompt non-interactively (DEBIAN_FRONTEND alone does not cover dpkg prompts).
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
    -o Dpkg::Options::="--force-confdef" -o Dpkg::Options::="--force-confold" \
    docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin fuse-overlayfs >/dev/null
fi

# 2. Nested-VM daemon config: overlayfs cannot mount, so use fuse-overlayfs.
sudo mkdir -p /etc/docker
if [ ! -f /etc/docker/daemon.json ]; then
  echo '{"features":{"containerd-snapshotter":false},"storage-driver":"fuse-overlayfs"}' \
    | sudo tee /etc/docker/daemon.json >/dev/null
fi

# 3. Start dockerd (background) if the daemon is not already responding.
if ! sudo docker info >/dev/null 2>&1; then
  log "Starting dockerd..."
  sudo nohup dockerd >/tmp/dockerd.log 2>&1 &
  for _ in $(seq 1 30); do
    sudo docker info >/dev/null 2>&1 && break
    sleep 1
  done
fi
sudo docker info >/dev/null 2>&1 || { log "dockerd failed to start; see /tmp/dockerd.log"; tail -n 40 /tmp/dockerd.log || true; exit 1; }

# 4. Nested bridge networking: same-bridge container traffic must bypass iptables.
sudo modprobe br_netfilter 2>/dev/null || true
sudo sysctl -w net.bridge.bridge-nf-call-iptables=0 net.bridge.bridge-nf-call-ip6tables=0 >/dev/null 2>&1 || true

# 5. Allow the agent user to run docker without sudo.
sudo chmod 666 /var/run/docker.sock 2>/dev/null || true

log "Docker is ready ($(docker --version 2>/dev/null || echo 'unknown'))."
