import { defineShikiSetup } from '@slidev/types'

// Dark code panels on light slides for readable Python and Gherkin snippets.
export default defineShikiSetup(() => ({
  themes: {
    dark: 'github-dark',
    light: 'github-dark',
  },
}))
