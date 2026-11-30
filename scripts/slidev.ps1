<#
.SYNOPSIS
  Run Slidev in the dev container with Podman, without VS Code.
.EXAMPLE
  .\scripts\slidev.ps1            # dev server on http://localhost:3030
  .\scripts\slidev.ps1 export     # slides-export.pdf
  .\scripts\slidev.ps1 shell      # interactive shell in the container
.NOTES
  Set $env:SLIDEV_REMOTE_PASSWORD to share the dev server on the LAN.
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
$lan = $Task -eq 'dev' -and $env:SLIDEV_REMOTE_PASSWORD
$run = switch ($Task) {
    'dev'   { if ($lan) { "npm run dev:lan -- --port $Port" } else { "npm run dev -- --remote --port $Port" } }
    'shell' { 'bash' }
    'build' { 'npm run build' }
    default { "npx playwright install chromium && npm run $Task" }
}
$devArgs = @()
if ($lan) { $devArgs = '-p', "${Port}:${Port}", '-e', 'SLIDEV_REMOTE_PASSWORD' }
elseif ($Task -eq 'dev') { $devArgs = '-p', "127.0.0.1:${Port}:${Port}" }

podman run --rm -it `
    '--userns=keep-id:uid=1000,gid=1000' --security-opt label=disable --user node `
    $devArgs `
    -e SLIDEV_WATCH_POLLING=true `
    -v "${root}:/workspace" `
    -v "$name-node_modules:/workspace/node_modules" `
    -v "$name-playwright:/home/node/.cache/ms-playwright" `
    -w /workspace `
    $image bash -lc "$setup && $run"
exit $LASTEXITCODE
