<#
.SYNOPSIS
  Run Slidev in the dev container with Podman, without VS Code.
.EXAMPLE
  .\scripts\slidev.ps1            # dev server on http://localhost:3030
  .\scripts\slidev.ps1 export     # slides-export.pdf
  .\scripts\slidev.ps1 shell      # interactive shell in the container
#>
param(
    [ValidateSet('dev', 'build', 'export', 'export:pptx', 'shell')]
    [string]$Task = 'dev',
    [int]$Port = 3030
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$name = Split-Path -Leaf $root
$image = "localhost/$name-slidev"

podman build -t $image -f "$root\.devcontainer\Dockerfile" "$root\.devcontainer"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$setup = 'sudo chown node:node node_modules ~/.cache/ms-playwright' +
    ' && { [ node_modules/.package-lock.json -nt package-lock.json ] || npm ci; }'
$run = switch ($Task) {
    'dev'   { "npm run dev -- --remote --port $Port" }
    'shell' { 'bash' }
    'build' { 'npm run build' }
    default { "npx playwright install chromium && npm run $Task" }
}

podman run --rm -it `
    --userns=keep-id --security-opt label=disable --user node `
    -p "${Port}:${Port}" `
    -e SLIDEV_WATCH_POLLING=true `
    -v "${root}:/workspace" `
    -v "$name-node_modules:/workspace/node_modules" `
    -v "$name-playwright:/home/node/.cache/ms-playwright" `
    -w /workspace `
    $image bash -lc "$setup && $run"
exit $LASTEXITCODE
