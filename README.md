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

Other decks live next to `slides.md` (e.g. [tdd-vs-bdd.md](tdd-vs-bdd.md)).
Pass the file to Slidev inside the container:

```sh
npm run dev -- tdd-vs-bdd.md
npm run export -- tdd-vs-bdd.md
```

A deck that has its own styles or demo code gets its own folder, for example
[bdd-vs-tdd-kt/](bdd-vs-tdd-kt/README.md):
`npm run dev -- bdd-vs-tdd-kt/slides.md`.

The dev server is only reachable from this machine. To share it on the LAN,
set a password first; it is required to open the presenter view:

```powershell
$env:SLIDEV_REMOTE_PASSWORD = 'choose-a-password'; .\scripts\slidev.ps1
```

```sh
SLIDEV_REMOTE_PASSWORD='choose-a-password' ./scripts/slidev.sh
```

## Rosenxt theme

Slides use the local Slidev theme in [theme/](theme), recreated from the
*Rosenxt Group* PowerPoint master (`theme: ./theme` in the headmatter). The
canvas is 960 x 540, so sizes match the master in points: headlines in
Arial Black (falls back to Archivo Black), body text in Arial (falls back to
Arimo).

Footer texts are set once in the headmatter:

```yaml
themeConfig:
  footer: Title of presentation, Presenter
  date: 11/30/2026          # optional, defaults to today
  company: Rosenxt Linegy   # optional, named in the disclaimer
  disclaimer: false         # optional, hide or replace the disclaimer
```

| Layout        | Master slide                  | Frontmatter options |
| ------------- | ----------------------------- | ------------------- |
| `cover`       | Title slide                   | `variant: image\|black\|turquoise`, `image` |
| `agenda`      | Agenda (4 / 8 listings)       | ordered list; more than 4 items use two columns |
| `section`     | Chapter                       | `number`, `variant: image\|black\|turquoise\|purple`, `image` |
| `default`     | Text slide                    | `variant: white\|black` |
| `center`      | Centered text                 | `variant: white\|black` |
| `two-cols`    | 2 text columns                | slots `::left::`, `::right::` (default slot is the header) |
| `three-cols`  | 3 text columns                | slots `::left::`, `::middle::`, `::right::` |
| `image-right` | Text box + image right        | `image`, `variant: white\|black\|purple`, `split: 1/3\|1/2\|2/3` |
| `image-left`  | Image left + text box         | same as `image-right` |
| `image`       | Full image                    | `image`, `variant: dark\|bright` |
| `quote`       | Quote slide                   | `variant: black\|purple` |
| `contact`     | Contact slide                 | `image`, `name`, `position`, `phone`, `email`, `website` |
| `end`         | Logo / icon logo slide        | `variant: image\|black\|turquoise`, `icon: true` |

Every layout except `cover` and `end` accepts `hideFooter: true`. Brand
colours are available as UnoCSS classes, e.g. `text-rx-turquoise`,
`bg-rx-purple` (`purple`, `turquoise`, `black`, `grey`, `light`, `silver`,
`yellow`, `orange`). Images in `image:` are paths in `public/` (`/photo.jpg`)
or URLs; without one the Rosenxt key visual is used.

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
