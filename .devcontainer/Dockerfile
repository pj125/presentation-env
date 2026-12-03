# Slidev authoring environment (built with Podman; Docker is not used).
# Keep the base image fully qualified so Podman does not prompt for a registry.
FROM mcr.microsoft.com/devcontainers/javascript-node:24-bookworm

# System libraries Chromium needs for `slidev export` (PDF/PNG/PPTX).
# The browser binary itself is installed per-project in postCreate so it
# always matches the playwright-chromium version in package-lock.json.
# python3-venv/python3-tk: Python demos next to the decks (e.g. bdd-vs-tdd-kt/demo).
RUN npx -y playwright@1 install-deps chromium \
    && apt-get install -y --no-install-recommends fonts-noto-color-emoji fonts-noto-cjk \
       python3-venv python3-tk \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* /root/.npm
