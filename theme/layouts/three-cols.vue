<!--
  Three text columns (3_TEXTSLIDE). The default slot is the full-width header.

  ---
  layout: three-cols
  ---

  # Title

  ::left::
  First column

  ::middle::
  Second column

  ::right::
  Third column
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
      <div class="rx-cols-grid" style="grid-template-columns: repeat(3, 1fr)">
        <div class="rx-col">
          <slot name="left" />
        </div>
        <div class="rx-col">
          <slot name="middle" />
        </div>
        <div class="rx-col">
          <slot name="right" />
        </div>
      </div>
    </div>
    <RxFooter v-if="!props.hideFooter" />
  </div>
</template>
