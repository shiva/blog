<!--
  Workhorse layout. Everything structural comes from frontmatter so the slide
  body stays plain markdown:

    kicker  - small amber label above the headline
    cols    - turns a top-level markdown list into an N-column card grid
    pull    - amber italic line under the body
    proof   - text of the PROOF bar
    data    - text of the DATA NEEDED box (omit when the number is filled in)

  An optional `::aside::` block renders as the right-hand box.
-->
<script setup lang="ts">
defineProps<{
  kicker?: string
  cols?: number | string
  pull?: string
  proof?: string
  data?: string
}>()
</script>

<template>
  <div class="slidev-layout claim" :style="{ '--cols': cols ?? 1 }">
    <div v-if="kicker" class="kicker">{{ kicker }}</div>

    <div class="body" :class="{ 'with-aside': !!$slots.aside }">
      <slot />
      <aside v-if="$slots.aside">
        <slot name="aside" />
      </aside>
    </div>

    <div v-if="pull" class="pull">{{ pull }}</div>

    <div v-if="proof || data" class="proof">
      <div v-if="proof">
        <div class="proof-label">PROOF</div>
        <div class="proof-text">{{ proof }}</div>
      </div>
      <div v-if="data" class="data-box">
        <div class="data-label">DATA NEEDED</div>
        <div class="data-text">{{ data }}</div>
      </div>
    </div>
  </div>
</template>
