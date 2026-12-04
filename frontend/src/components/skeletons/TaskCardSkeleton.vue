<template>
  <div class="task-card-skeleton">
    <div class="skeleton-header">
      <SkeletonBase width="28px" height="14px" radius="4px" />
      <SkeletonBase width="48px" height="18px" radius="4px" />
    </div>
    <SkeletonBase width="36px" height="36px" radius="8px" class="skeleton-icon" />
    <SkeletonBase width="75%" height="20px" radius="4px" class="skeleton-title" />
    <SkeletonBase width="100%" height="14px" radius="4px" class="skeleton-line" />
    <SkeletonBase width="85%" height="14px" radius="4px" class="skeleton-line" />
  </div>
</template>

<script setup>
import SkeletonBase from './SkeletonBase.vue'
</script>

<style scoped>
.task-card-skeleton {
  padding: var(--space-8) var(--space-6);
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  box-shadow: var(--shadow-card);
}

.skeleton-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-2);
}

.skeleton-icon {
  margin: var(--space-2) 0;
}

.skeleton-title {
  margin-bottom: var(--space-1);
}

.skeleton-line {
  margin-top: 2px;
}
</style>
