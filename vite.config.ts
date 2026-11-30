import { defineConfig } from 'vite'

export default defineConfig({
  server: {
    watch: {
      usePolling: process.env.SLIDEV_WATCH_POLLING === 'true',
      interval: 300,
    },
  },
})
