<!--
  Full-bleed image slide (IMAGESLIDE_*).

  ---
  layout: image
  image: /my-photo.jpg   # optional, defaults to the key visual
  variant: dark          # dark (gradient + text left) | bright (dark text, no layer)
  ---
-->
<script setup lang="ts">
import { photoStyle } from '../layoutHelper'

const props = withDefaults(defineProps<{
  image?: string
  variant?: 'dark' | 'bright'
  hideFooter?: boolean
}>(), {
  variant: 'dark',
})
</script>

<template>
  <div class="slidev-layout rx rx-image" :class="`rx-image-${props.variant}`">
    <div class="rx-photo" :style="photoStyle(props.image)" />
    <div class="rx-content">
      <slot />
    </div>
    <RxFooter
      v-if="!props.hideFooter"
      :tone="props.variant === 'dark' ? 'dark' : 'light'"
      :logo="props.variant === 'dark' ? 'image' : 'light'"
    />
  </div>
</template>
