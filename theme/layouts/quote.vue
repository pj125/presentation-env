<!--
  Quote slide (QUOTE SLIDE BLACK / PURPLE).

  ---
  layout: quote
  variant: black   # black | purple
  ---

  # "Quote goes here."

  Author, Position
-->
<script setup lang="ts">
import markBlack from '../assets/quote-mark-black.svg'
import markPurple from '../assets/quote-mark-purple.svg'

const props = withDefaults(defineProps<{
  variant?: 'black' | 'purple'
  hideFooter?: boolean
}>(), {
  variant: 'black',
})
</script>

<template>
  <div class="slidev-layout rx rx-quote" :class="`rx-bg-${props.variant}`">
    <img class="rx-quote-mark" :src="props.variant === 'purple' ? markPurple : markBlack" alt="" draggable="false">
    <div class="rx-quote-body">
      <slot />
    </div>
    <RxFooter v-if="!props.hideFooter" tone="dark" logo="dark" />
  </div>
</template>
