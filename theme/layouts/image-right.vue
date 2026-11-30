<!--
  Text box left, image right.

  ---
  layout: image-right
  image: /my-photo.jpg   # optional, defaults to the key visual
  variant: white         # white | black | purple (text box colour)
  split: 1/2             # 1/3 | 1/2 | 2/3 (text box width)
  ---
-->
<script setup lang="ts">
defineProps<{
  image?: string
  variant?: 'white' | 'black' | 'purple'
  split?: '1/3' | '1/2' | '2/3'
  hideFooter?: boolean
}>()
</script>

<template>
  <RxImageSplit side="right" v-bind="$props">
    <slot />
  </RxImageSplit>
</template>
