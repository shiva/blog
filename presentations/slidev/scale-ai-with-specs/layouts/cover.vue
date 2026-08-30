<!-- Title slide. Headline comes from markdown; the rest from frontmatter. -->
<script setup lang="ts">
defineProps<{ kicker?: string; subtitle?: string; byline?: string }>()
</script>

<template>
  <div class="slidev-layout cover">
    <div v-if="kicker" class="kicker">{{ kicker }}</div>
    <slot />
    <p v-if="subtitle" class="subtitle">{{ subtitle }}</p>
    <div v-if="byline" class="byline">{{ byline }}</div>
  </div>
</template>
