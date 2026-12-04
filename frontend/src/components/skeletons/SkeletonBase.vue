<template>
  <div
    class="skeleton-base"
    :style="{
      width: width,
      height: height,
      borderRadius: radius || 'var(--radius-md)'
    }"
  />
</template>

<script setup>
defineProps({
  width: { type: String, default: '100%' },
  height: { type: String, default: '1rem' },
  radius: { type: String, default: '' }
})
</script>

<style scoped>
.skeleton-base {
  background: linear-gradient(
    90deg,
    var(--skeleton-base) 0%,
    var(--skeleton-shimmer) 50%,
    var(--skeleton-base) 100%
  );
  background-size: 800px 100%;
  animation: shimmer 1.8s ease-in-out infinite;
  display: block;
}

@keyframes shimmer {
  0% { background-position: -400px 0; }
  100% { background-position: 400px 0; }
}
</style>
