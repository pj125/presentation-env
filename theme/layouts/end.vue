<!--
  Closing logo slide (IMAGE & LOGO, LOGO BLACK/TURQUOISE, ICON LOGO *).

  ---
  layout: end
  variant: image   # image | black | turquoise
  icon: false      # true = "ro" icon instead of the word mark
  image: /my-photo.jpg
  ---
-->
<script setup lang="ts">
import { photoStyle } from '../layoutHelper'

const props = withDefaults(defineProps<{
  variant?: 'image' | 'black' | 'turquoise'
  icon?: boolean
  image?: string
}>(), {
  variant: 'image',
  icon: false,
})
</script>

<template>
  <div class="slidev-layout rx rx-end" :class="`rx-bg-${props.variant}`">
    <div v-if="props.variant === 'image'" class="rx-photo rx-layer" :style="photoStyle(props.image)" />
    <div class="rx-end-body">
      <RxLogo
        class="rx-end-logo"
        :class="{ 'rx-end-icon': props.icon }"
        :icon="props.icon"
        :on="props.variant === 'black' ? 'dark' : props.variant"
      />
      <div class="rx-end-text">
        <slot />
      </div>
    </div>
  </div>
</template>
