<!--
  Text slide (TEXTSLIDE / BLANK_BLACK).

  ---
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
  <div class="slidev-layout rx rx-default" :class="{ 'rx-bg-black': props.variant === 'black' }">
    <div class="rx-content">
      <slot />
    </div>
    <RxFooter
      v-if="!props.hideFooter"
      :tone="props.variant === 'black' ? 'dark' : 'light'"
      :logo="props.variant === 'black' ? 'dark' : 'light'"
    />
  </div>
</template>
