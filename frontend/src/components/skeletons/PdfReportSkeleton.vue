<template>
  <div class="pdf-skeleton">
    <div class="pdf-skeleton__page">
      <div class="pdf-skeleton__header">
        <SkeletonBase width="120px" height="24px" radius="4px" />
        <SkeletonBase width="80px" height="18px" radius="4px" />
      </div>
      <SkeletonBase width="100%" height="2px" radius="1px" class="my-4" />
      <SkeletonBase width="60%" height="20px" radius="4px" class="mb-3" />
      <SkeletonBase width="40%" height="16px" radius="4px" class="mb-6" />

      <div class="pdf-skeleton__images">
        <SkeletonBase width="48%" height="160px" radius="8px" />
        <SkeletonBase width="48%" height="160px" radius="8px" />
      </div>

      <SkeletonBase width="100%" height="2px" radius="1px" class="my-6" />
      <div class="pdf-skeleton__table">
        <SkeletonBase width="100%" height="18px" radius="4px" class="mb-2" />
        <SkeletonBase width="100%" height="18px" radius="4px" class="mb-2" />
        <SkeletonBase width="100%" height="18px" radius="4px" class="mb-2" />
        <SkeletonBase width="80%" height="18px" radius="4px" />
      </div>
    </div>
  </div>
</template>

<script setup>
import SkeletonBase from './SkeletonBase.vue'
</script>

<style scoped>
.pdf-skeleton {
  padding: var(--space-6);
  display: flex;
  justify-content: center;
}

.pdf-skeleton__page {
  width: 100%;
  max-width: 480px;
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  padding: var(--space-8);
  box-shadow: var(--shadow-lg);
}

.pdf-skeleton__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pdf-skeleton__images {
  display: flex;
  justify-content: space-between;
  margin: var(--space-4) 0;
}

.pdf-skeleton__table {
  margin-top: var(--space-4);
}

.my-4 { margin: var(--space-4) 0; }
.my-6 { margin: var(--space-6) 0; }
.mb-2 { margin-bottom: var(--space-2); }
.mb-3 { margin-bottom: var(--space-3); }
.mb-6 { margin-bottom: var(--space-6); }
</style>
