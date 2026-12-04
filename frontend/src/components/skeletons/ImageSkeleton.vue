<template>
  <div class="image-skeleton" :style="{ minHeight: height }">
    <div class="image-skeleton__shimmer" />
    <div class="image-skeleton__badge">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <rect x="3" y="3" width="18" height="18" rx="2" ry="2"/>
        <circle cx="8.5" cy="8.5" r="1.5"/>
        <polyline points="21 15 16 10 5 21"/>
      </svg>
      <span>{{ label }}</span>
    </div>
  </div>
</template>

<script setup>
defineProps({
  height: { type: String, default: '320px' },
  label: { type: String, default: 'Processing image...' }
})
</script>

<style scoped>
.image-skeleton {
  position: relative;
  width: 100%;
  border-radius: var(--radius-md);
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--skeleton-base);
}

.image-skeleton__shimmer {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    90deg,
    var(--skeleton-base) 0%,
    var(--skeleton-shimmer) 50%,
    var(--skeleton-base) 100%
  );
  background-size: 800px 100%;
  animation: shimmer 1.8s ease-in-out infinite;
}

.image-skeleton__badge {
  position: relative;
  z-index: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-2);
  color: var(--text-tertiary);
  font-size: var(--fs-xs);
  font-weight: var(--fw-medium);
}

.image-skeleton__badge svg {
  opacity: 0.6;
}

@keyframes shimmer {
  0% { background-position: -400px 0; }
  100% { background-position: 400px 0; }
}
</style>
