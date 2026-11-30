<!--
  Two text columns (2_TEXTSLIDE). The default slot is the full-width header.

  ---
  layout: two-cols
  ---

  # Title

  ::left::
  Left column

  ::right::
  Right column
-->
<script setup lang="ts">
const props = defineProps<{
  hideFooter?: boolean
}>()
</script>

<template>
  <div class="slidev-layout rx rx-cols">
    <div class="rx-content">
      <div class="rx-header">
        <slot />
      </div>
      <div class="rx-cols-grid" style="grid-template-columns: repeat(2, 1fr)">
        <div class="rx-col">
          <slot name="left" />
        </div>
        <div class="rx-col">
          <slot name="right" />
        </div>
      </div>
    </div>
    <RxFooter v-if="!props.hideFooter" />
  </div>
</template>
