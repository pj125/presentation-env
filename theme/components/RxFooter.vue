<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import RxLogo from './RxLogo.vue'

/**
 * Master slide footer: page number | date | presentation title, the legal
 * disclaimer and the logo in the bottom-right corner.
 *
 * Texts come from `themeConfig` in the deck headmatter:
 *   footer      - presentation title, presenter (defaults to the deck title)
 *   date        - date shown in the footer (defaults to today)
 *   company     - company named in the disclaimer (default: Rosenxt Linegy)
 *   disclaimer  - custom disclaimer text, or false to hide it
 */
const props = withDefaults(defineProps<{
  /** Text colour of number/date/title: light = grey on white, dark = white */
  tone?: 'light' | 'dark'
  /** Text colour of the disclaimer (defaults to `tone`) */
  noteTone?: 'light' | 'dark'
  /** Background behind the logo, or 'none' to hide it */
  logo?: 'light' | 'dark' | 'turquoise' | 'image' | 'none'
}>(), {
  tone: 'light',
  logo: 'light',
})

const { $page, $slidev } = useSlideContext()

const config = computed<Record<string, any>>(() => $slidev.configs.themeConfig ?? {})
const footer = computed(() => config.value.footer ?? $slidev.configs.title ?? '')
const date = computed(() => config.value.date ?? new Date().toLocaleDateString('en-US'))
const disclaimer = computed(() => {
  const value = config.value.disclaimer
  if (value === false)
    return ''
  if (typeof value === 'string')
    return value
  const company = config.value.company ?? 'Rosenxt Linegy'
  return `This document is the property of ${company} who will safeguard its rights according to the civil and penal provisions of law. No part of this document may be reproduced or disclosed to any other party without the prior permission of ${company}`
})
</script>

<template>
  <div class="rx-footer" :class="[`rx-tone-${props.tone}`, `rx-note-${props.noteTone ?? props.tone}`]">
    <span class="rx-footer-page">{{ $page }}</span>
    <span class="rx-footer-divider" style="left: 37px" />
    <span class="rx-footer-date">{{ date }}</span>
    <span class="rx-footer-divider" style="left: 111px" />
    <span class="rx-footer-title">{{ footer }}</span>
    <span v-if="disclaimer" class="rx-footer-disclaimer">{{ disclaimer }}</span>
    <RxLogo v-if="props.logo !== 'none'" class="rx-footer-logo" :on="props.logo" />
  </div>
</template>

<style scoped>
.rx-footer {
  position: absolute;
  inset: auto 0 0 0;
  height: 43px;
  font-family: var(--rx-font-body);
  pointer-events: none;
}

.rx-footer > * {
  position: absolute;
}

.rx-footer-page,
.rx-footer-date,
.rx-footer-title {
  top: 16px;
  font-size: 10px;
  line-height: 12px;
  white-space: nowrap;
}

.rx-footer-page {
  left: 8px;
  width: 20px;
  text-align: center;
}

.rx-footer-date {
  left: 46px;
}

.rx-footer-title {
  left: 119px;
  max-width: 369px;
  overflow: hidden;
  text-overflow: ellipsis;
}

.rx-footer-divider {
  top: 17px;
  height: 10px;
  border-left: 1px solid var(--rx-turquoise);
}

.rx-footer-disclaimer {
  left: 498px;
  top: 16px;
  width: 293px;
  font-size: 5px;
  line-height: 6px;
}

.rx-footer-logo {
  left: 859px;
  top: 10px;
  width: 85px;
  height: 24px;
}

.rx-tone-light :is(.rx-footer-page, .rx-footer-date, .rx-footer-title) {
  color: var(--rx-grey);
}

.rx-tone-dark :is(.rx-footer-page, .rx-footer-date, .rx-footer-title) {
  color: #fff;
}

.rx-note-light .rx-footer-disclaimer {
  color: var(--rx-grey);
}

.rx-note-dark .rx-footer-disclaimer {
  color: #fff;
}
</style>
