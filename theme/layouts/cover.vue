<!--
  Title slide (TITLESLIDE_*).

  ---
  layout: cover
  variant: image       # image | black | turquoise
  image: /my-photo.jpg # optional, replaces the default key visual
  ---

  # Headline with two lines
  ## Subtitle placed here
  Speaker | Location | Date
-->
<script setup lang="ts">
import { photoStyle } from '../layoutHelper'

const props = withDefaults(defineProps<{
  variant?: 'image' | 'black' | 'turquoise'
  image?: string
}>(), {
  variant: 'image',
})
</script>

<template>
  <div class="slidev-layout rx rx-cover" :class="`rx-bg-${props.variant}`">
    <div v-if="props.variant === 'image'" class="rx-photo rx-layer" :style="photoStyle(props.image)" />
    <RxLogo class="rx-cover-logo" :on="props.variant === 'turquoise' ? 'turquoise' : 'dark'" />
    <div class="rx-cover-body">
      <slot />
    </div>
  </div>
</template>
