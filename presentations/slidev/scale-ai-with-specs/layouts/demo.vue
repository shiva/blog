<!--
  Live-demo break slide: amber left rule, headline, then a numbered run sheet.
  Body is just `# headline` followed by an ordered list — the "WHAT TO SHOW"
  label is drawn by CSS, so it stays out of the markdown.
-->
<script setup lang="ts">
defineProps<{ kicker?: string }>()
</script>

<template>
  <div class="slidev-layout demo">
    <div class="inner">
      <div v-if="kicker" class="kicker">{{ kicker }}</div>
      <slot />
    </div>
  </div>
</template>
