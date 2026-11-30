<script setup lang="ts">
import { computed } from 'vue'
import { photoStyle } from '../layoutHelper'
import type { Tone } from '../layoutHelper'

/** Text box + image slides (1/3, 1/2 and 2/3 TEXT BOX + IMAGE). Used by image-left / image-right. */
const props = withDefaults(defineProps<{
  /** Side the image is on */
  side: 'left' | 'right'
  image?: string
  /** Text box colour */
  variant?: 'white' | 'black' | 'purple'
  /** Width of the text box */
  split?: '1/3' | '1/2' | '2/3'
  hideFooter?: boolean
}>(), {
  variant: 'white',
  split: '1/2',
})

const DISCLAIMER_X = 498
const width = computed(() => ({ '1/3': 294, '1/2': 480, '2/3': 640 })[props.split] ?? 480)
const panelTone = computed<Tone>(() => props.variant === 'white' ? 'light' : 'dark')

const footer = computed(() => {
  const panelLeft = props.side === 'right'
  const noteOnPanel = panelLeft ? width.value > DISCLAIMER_X : 960 - width.value <= DISCLAIMER_X
  return {
    tone: panelLeft ? panelTone.value : 'dark' as Tone,
    noteTone: noteOnPanel ? panelTone.value : 'dark' as Tone,
    logo: panelLeft ? 'image' as const : panelTone.value,
  }
})
</script>

<template>
  <div
    class="slidev-layout rx rx-split"
    :class="[`rx-split-${props.side}`, props.variant !== 'white' && `rx-bg-${props.variant}`]"
    :style="{ '--rx-panel': `${width}px` }"
  >
    <div class="rx-photo rx-split-image" :style="photoStyle(props.image)" />
    <div class="rx-split-panel">
      <slot />
    </div>
    <RxFooter v-if="!props.hideFooter" v-bind="footer" />
  </div>
</template>
