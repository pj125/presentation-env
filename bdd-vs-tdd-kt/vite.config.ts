import { mergeConfig } from 'vite'
import base from '../vite.config.ts'

// Reuse the repo's Vite settings (file-watch polling for Podman bind mounts).
// demo/ holds the Python demo incl. .venv; watching it stalls dev server and export.
export default mergeConfig(base, {
  server: {
    watch: {
      ignored: ['**/demo/**'],
    },
  },
})
