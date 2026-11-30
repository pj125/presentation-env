#!/usr/bin/env bash
# Run Slidev in the dev container with Podman, without VS Code.
#   ./scripts/slidev.sh [dev|build|export|export:pptx|shell] [port]
# Set SLIDEV_REMOTE_PASSWORD to share the dev server on the LAN.
set -euo pipefail

task="${1:-dev}"
port="${2:-3030}"
root="$(cd "$(dirname "$0")/.." && pwd)"
name="$(basename "$root")"
image="localhost/$name-slidev"

podman build -t "$image" -f "$root/.devcontainer/Dockerfile" "$root/.devcontainer"

setup='sudo chown node:node node_modules ~/.cache/ms-playwright && { [ node_modules/.package-lock.json -nt package-lock.json ] || npm ci; }'
dev_args=()
case "$task" in
  dev)
    if [[ -n "${SLIDEV_REMOTE_PASSWORD:-}" ]]; then
      run="npm run dev:lan -- --port $port"
      dev_args=(-p "$port:$port" -e SLIDEV_REMOTE_PASSWORD)
    else
      run="npm run dev -- --remote --port $port"
      dev_args=(-p "127.0.0.1:$port:$port")
    fi ;;
  shell) run="bash" ;;
  build) run="npm run build" ;;
  export|export:pptx) run="npx playwright install chromium && npm run $task" ;;
  *) echo "Unknown task: $task" >&2; exit 1 ;;
esac

exec podman run --rm -it \
  --userns=keep-id:uid=1000,gid=1000 --security-opt label=disable --user node \
  ${dev_args[@]+"${dev_args[@]}"} \
  -e SLIDEV_WATCH_POLLING=true \
  -v "$root:/workspace" \
  -v "$name-node_modules:/workspace/node_modules" \
  -v "$name-playwright:/home/node/.cache/ms-playwright" \
  -w /workspace \
  "$image" bash -lc "$setup && $run"
