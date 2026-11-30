import type { CSSProperties } from 'vue'
import defaultPhoto from './assets/background.jpg'

/** Resolve frontmatter URLs against the deck's base URL (same as Slidev's resolveAssetUrl). */
function resolveAssetUrl(url: string) {
  return url.startsWith('/') ? import.meta.env.BASE_URL + url.slice(1) : url
}

/** Background style for a photo from frontmatter, falling back to the Rosenxt key visual. */
export function photoStyle(image?: string): CSSProperties {
  return { backgroundImage: `url("${image ? resolveAssetUrl(image) : defaultPhoto}")` }
}

export type Tone = 'light' | 'dark'
