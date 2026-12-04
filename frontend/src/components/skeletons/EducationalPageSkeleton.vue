<template>
  <div class="edu-skeleton">
    <div class="edu-skeleton__hero">
      <div class="container container--narrow">
        <SkeletonBase width="90px" height="14px" radius="4px" class="mb-4" />
        <SkeletonBase width="60px" height="18px" radius="10px" class="mb-3" />
        <SkeletonBase width="65%" height="36px" radius="6px" class="mb-3" />
        <SkeletonBase width="85%" height="18px" radius="4px" />
      </div>
    </div>
    <div class="container container--narrow py-8">
      <SkeletonBase width="40%" height="24px" radius="4px" class="mb-4" />
      <SkeletonBase width="100%" height="16px" radius="4px" class="mb-2" />
      <SkeletonBase width="95%" height="16px" radius="4px" class="mb-2" />
      <SkeletonBase width="90%" height="16px" radius="4px" class="mb-8" />

      <SkeletonBase width="100%" height="90px" radius="12px" class="mb-8" />

      <SkeletonBase width="100%" height="260px" radius="12px" class="mb-6" />
    </div>
  </div>
</template>

<script setup>
import SkeletonBase from './SkeletonBase.vue'
</script>

<style scoped>
.edu-skeleton__hero {
  padding: var(--space-16) 0 var(--space-12);
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--border-primary);
}

.mb-2 { margin-bottom: var(--space-2); }
.mb-3 { margin-bottom: var(--space-3); }
.mb-4 { margin-bottom: var(--space-4); }
.mb-6 { margin-bottom: var(--space-6); }
.mb-8 { margin-bottom: var(--space-8); }
.py-8 { padding-top: var(--space-8); padding-bottom: var(--space-8); }
</style>
