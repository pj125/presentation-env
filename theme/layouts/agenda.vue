<!--
  Agenda (AGENDA_4 / AGENDA_8 LISTINGS). Items of the ordered list are numbered
  "01.", "02.", ...; more than four items switch to two columns.

  ---
  layout: agenda
  ---

  # Agenda

  1. Introduction
  2. Results
  3. Next steps
-->
<script setup lang="ts">
const props = defineProps<{
  hideFooter?: boolean
}>()
</script>

<template>
  <div class="slidev-layout rx rx-agenda rx-bg-black">
    <div class="rx-agenda-body">
      <slot />
    </div>
    <RxFooter v-if="!props.hideFooter" tone="dark" logo="dark" />
  </div>
</template>
