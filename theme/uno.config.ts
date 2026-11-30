import { defineConfig } from 'unocss'

// Rosenxt Group colour scheme (taken from the PowerPoint master theme)
export default defineConfig({
  theme: {
    colors: {
      rx: {
        purple: '#32005A',
        turquoise: '#50DCE1',
        black: '#1D211C',
        grey: '#5C6062',
        light: '#D2D2D2',
        silver: '#BDBDBD',
        yellow: '#FFD800',
        orange: '#E15A00',
      },
    },
    fontFamily: {
      heading: '"Arial Black","Archivo Black",Arial,sans-serif',
    },
  },
  shortcuts: {
    'rx-number': 'text-rx-turquoise font-sans',
  },
})
