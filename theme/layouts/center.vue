<!--
  Centered content on a white (or black) slide.

  ---
  layout: center
  variant: white   # white | black
  ---
-->
<script setup lang="ts">
const props = withDefaults(defineProps<{
  variant?: 'white' | 'black'
  hideFooter?: boolean
}>(), {
  variant: 'white',
})
</script>

<template>
  <div class="slidev-layout rx rx-center" :class="{ 'rx-bg-black': props.variant === 'black' }">
    <div class="rx-center-body">
      <slot />
    </div>
    <RxFooter
      v-if="!props.hideFooter"
      :tone="props.variant === 'black' ? 'dark' : 'light'"
      :logo="props.variant === 'black' ? 'dark' : 'light'"
    />
  </div>
</template>
