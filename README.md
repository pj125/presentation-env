# presentation-env
To create presentation with help of AI

Slides are written in Markdown with [Slidev](https://sli.dev) and edited in a
dev container run by **Podman** (Docker is not used). Nothing besides Podman
and VS Code needs to be installed on the host.

## Prerequisites

- [Podman Desktop](https://podman-desktop.io/) with a running Podman machine
  (Podman 4.3 or newer)
- VS Code with the **Dev Containers** extension, configured for Podman in your
  *user* settings:

  ```jsonc
  "dev.containers.dockerPath": "podman"
  ```

## Usage

### VS Code (recommended)

1. Open this folder and run **Dev Containers: Reopen in Container**.
2. Start the dev server in the container terminal:

   ```sh
   npm run dev
   ```

3. Port 3030 is forwarded and opens in your browser. Edit
   [slides.md](slides.md); the slides reload automatically.

### Without VS Code

```powershell
.\scripts\slidev.ps1              # dev server on http://localhost:3030
.\scripts\slidev.ps1 export       # slides-export.pdf
.\scripts\slidev.ps1 export:pptx  # slides-export.pptx
.\scripts\slidev.ps1 build        # static site in dist/
.\scripts\slidev.ps1 shell        # shell inside the container
```

`scripts/slidev.sh` does the same on Linux/macOS.

The dev server is only reachable from this machine. To share it on the LAN,
set a password first; it is required to open the presenter view:

```powershell
$env:SLIDEV_REMOTE_PASSWORD = 'choose-a-password'; .\scripts\slidev.ps1
```

```sh
SLIDEV_REMOTE_PASSWORD='choose-a-password' ./scripts/slidev.sh
```

## npm scripts

| Script                | Description                       |
| --------------------- | --------------------------------- |
| `npm run dev`         | Dev server with live reload       |
| `npm run dev:lan`     | Dev server for the LAN, protected by `SLIDEV_REMOTE_PASSWORD` |
| `npm run build`       | Build a static SPA into `dist/`   |
| `npm run export`      | Export to PDF (headless Chromium) |
| `npm run export:pptx` | Export to PowerPoint              |

## Notes

- `node_modules` lives in a Podman volume (`presentation-env-node_modules`)
  for speed; remove it with `podman volume rm` to force a clean install.
- File watching uses polling (`SLIDEV_WATCH_POLLING=true`, see
  [vite.config.ts](vite.config.ts)) because change events don't reach the
  container through Windows bind mounts.
