<!--
  Chapter slide (CHAPTER_*). Omit `number` for the "without number" variant.

  ---
  layout: section
  number: 1            # rendered as "01."
  variant: image       # image | black | turquoise | purple
  image: /my-photo.jpg # optional, for variant: image
  ---

  # This is a chapter headline
-->
<script setup lang="ts">
import { computed } from 'vue'
import { photoStyle } from '../layoutHelper'

const props = withDefaults(defineProps<{
  variant?: 'image' | 'black' | 'turquoise' | 'purple'
  number?: number | string
  image?: string
  hideFooter?: boolean
}>(), {
  variant: 'image',
})

const label = computed(() => {
  if (props.number === undefined || props.number === null || props.number === '')
    return ''
  const n = String(props.number).replace(/\.$/, '')
  return `${/^\d$/.test(n) ? `0${n}` : n}.`
})
</script>

<template>
  <div class="slidev-layout rx rx-section" :class="`rx-bg-${props.variant}`">
    <div v-if="props.variant === 'image'" class="rx-photo rx-layer" :style="photoStyle(props.image)" />
    <div class="rx-section-body" :class="{ 'rx-has-number': label }">
      <div v-if="label" class="rx-section-number">
        {{ label }}
      </div>
      <slot />
    </div>
    <RxFooter
      v-if="!props.hideFooter"
      tone="dark"
      :logo="props.variant === 'turquoise' ? 'turquoise' : 'dark'"
    />
  </div>
</template>
