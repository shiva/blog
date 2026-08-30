<!-- Closing quote slide. Headline from markdown, credits from frontmatter. -->
<script setup lang="ts">
defineProps<{ attribution?: string; footnote?: string }>()
</script>

<template>
  <div class="slidev-layout quote">
    <slot />
    <div v-if="attribution" class="attribution">{{ attribution }}</div>
    <div v-if="footnote" class="footnote">{{ footnote }}</div>
  </div>
</template>
