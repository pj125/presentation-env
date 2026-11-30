<!--
  Contact slide.

  ---
  layout: contact
  image: /portrait.jpg   # optional, defaults to the key visual
  name: Jane Doe
  position: Head of Engineering
  phone: +49 123 456789
  email: jane.doe@rosenxt.com
  website: www.rosenxt.com
  ---

  # Get in touch
-->
<script setup lang="ts">
import { photoStyle } from '../layoutHelper'

const props = defineProps<{
  image?: string
  name?: string
  position?: string
  phone?: string
  email?: string
  website?: string
  hideFooter?: boolean
}>()
</script>

<template>
  <div class="slidev-layout rx rx-contact rx-bg-black">
    <div class="rx-photo rx-contact-image" :style="photoStyle(props.image)" />
    <div class="rx-contact-title">
      <slot />
    </div>
    <div class="rx-contact-card">
      <div v-if="props.name" class="rx-contact-name">
        {{ props.name }}
      </div>
      <div v-if="props.position" class="rx-contact-position">
        {{ props.position }}
      </div>
      <div class="rx-contact-lines">
        <div v-if="props.phone" class="rx-contact-line">
          <span class="rx-contact-icon"><span class="i-carbon-phone" /></span>{{ props.phone }}
        </div>
        <div v-if="props.email" class="rx-contact-line">
          <span class="rx-contact-icon"><span class="i-carbon-email" /></span>{{ props.email }}
        </div>
        <div v-if="props.website" class="rx-contact-line">
          <span class="rx-contact-icon"><span class="i-carbon-earth" /></span>{{ props.website }}
        </div>
      </div>
    </div>
    <RxFooter v-if="!props.hideFooter" tone="dark" logo="dark" />
  </div>
</template>
