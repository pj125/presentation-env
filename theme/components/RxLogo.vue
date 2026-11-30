<script setup lang="ts">
import { computed } from 'vue'
import logoOnLight from '../assets/logo-on-light.svg'
import logoOnDark from '../assets/logo-on-dark.svg'
import logoOnTurquoise from '../assets/logo-on-turquoise.svg'
import iconWhite from '../assets/icon-white.svg'
import iconTurquoise from '../assets/icon-turquoise.svg'
import iconBlack from '../assets/icon-black.svg'

/**
 * Rosenxt logo. `on` is the background the logo is placed on.
 * `icon` renders the "ro" icon instead of the word mark.
 */
const props = withDefaults(defineProps<{
  on?: 'light' | 'dark' | 'turquoise' | 'image'
  icon?: boolean
}>(), {
  on: 'light',
  icon: false,
})

const src = computed(() => {
  if (props.icon)
    return { light: iconBlack, dark: iconTurquoise, turquoise: iconBlack, image: iconWhite }[props.on]
  return { light: logoOnLight, dark: logoOnDark, turquoise: logoOnTurquoise, image: logoOnDark }[props.on]
})
</script>

<template>
  <img :src="src" :alt="icon ? 'Rosenxt icon' : 'Rosenxt Linegy'" class="rx-logo" draggable="false">
</template>

<style scoped>
.rx-logo {
  display: block;
  object-fit: contain;
  object-position: left center;
}
</style>
