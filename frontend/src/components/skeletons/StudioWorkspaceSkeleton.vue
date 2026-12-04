<template>
  <div class="workspace-skeleton">
    <div class="workspace-skeleton__panels">
      <div class="panel-skeleton">
        <div class="panel-skeleton__header">
          <SkeletonBase width="70px" height="16px" radius="4px" />
          <SkeletonBase width="50px" height="18px" radius="6px" />
        </div>
        <div class="panel-skeleton__body">
          <SkeletonBase width="100%" height="280px" radius="8px" />
        </div>
      </div>
      <div class="panel-skeleton">
        <div class="panel-skeleton__header">
          <SkeletonBase width="80px" height="16px" radius="4px" />
          <SkeletonBase width="60px" height="18px" radius="6px" />
        </div>
        <div class="panel-skeleton__body">
          <SkeletonBase width="100%" height="280px" radius="8px" />
        </div>
      </div>
    </div>
    <div class="settings-skeleton">
      <SkeletonBase width="40%" height="20px" radius="4px" class="mb-3" />
      <SkeletonBase width="70%" height="14px" radius="4px" class="mb-4" />
      <SkeletonBase width="100%" height="40px" radius="8px" class="mb-3" />
      <SkeletonBase width="100%" height="42px" radius="999px" />
    </div>
  </div>
</template>

<script setup>
import SkeletonBase from './SkeletonBase.vue'
</script>

<style scoped>
.workspace-skeleton {
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  width: 100%;
}

.workspace-skeleton__panels {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-6);
}

.panel-skeleton {
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  overflow: hidden;
}

.panel-skeleton__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--space-3) var(--space-4);
  border-bottom: 1px solid var(--border-primary);
}

.panel-skeleton__body {
  padding: var(--space-4);
}

.settings-skeleton {
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
}

.mb-3 { margin-bottom: var(--space-3); }
.mb-4 { margin-bottom: var(--space-4); }

@media (max-width: 900px) {
  .workspace-skeleton__panels {
    grid-template-columns: 1fr;
  }
}
</style>
