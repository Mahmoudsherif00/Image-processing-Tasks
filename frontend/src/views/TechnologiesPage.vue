<template>
  <div class="technologies-page">
    <section class="section">
      <div class="container">
        <div class="page-header text-center">
          <p class="page-header__badge">Tech Stack</p>
          <h1>Technologies</h1>
          <p class="page-header__desc">
            Every technology used in Pixel Lab has a specific role.
            Nothing is included for decoration.
          </p>
        </div>

        <div class="tech-list">
          <div v-for="tech in technologies" :key="tech.name" class="tech-item">
            <div class="tech-item__icon">{{ tech.icon }}</div>
            <div class="tech-item__content">
              <div class="tech-item__header">
                <h3>{{ tech.name }}</h3>
                <span class="tech-item__role">{{ tech.role }}</span>
              </div>
              <p>{{ tech.description }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { technologies } from '../data/tasks.js'
</script>

<style scoped>
.page-header {
  margin-bottom: var(--space-12);
}

.page-header__badge {
  display: inline-block;
  padding: var(--space-1) var(--space-4);
  font-size: var(--fs-sm);
  font-weight: var(--fw-medium);
  color: var(--accent);
  background: var(--accent-muted);
  border-radius: var(--radius-full);
  margin-bottom: var(--space-4);
}

.page-header__desc {
  font-size: var(--fs-md);
  max-width: 500px;
  margin: var(--space-3) auto 0;
  line-height: var(--lh-relaxed);
}

.tech-list {
  max-width: 800px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.tech-item {
  display: flex;
  gap: var(--space-6);
  padding: var(--space-6) var(--space-8);
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  transition: box-shadow var(--transition-fast),
              border-color var(--transition-fast);
}

.tech-item:hover {
  box-shadow: var(--shadow-md);
  border-color: var(--border-secondary);
}

.tech-item__icon {
  font-size: var(--fs-3xl);
  flex-shrink: 0;
}

.tech-item__header {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  margin-bottom: var(--space-2);
  flex-wrap: wrap;
}

.tech-item__header h3 {
  font-size: var(--fs-lg);
}

.tech-item__role {
  font-size: var(--fs-xs);
  font-weight: var(--fw-medium);
  color: var(--accent);
  padding: 2px var(--space-2);
  background: var(--accent-muted);
  border-radius: var(--radius-sm);
}

.tech-item__content p {
  font-size: var(--fs-sm);
  line-height: var(--lh-relaxed);
}

@media (max-width: 640px) {
  .tech-item {
    flex-direction: column;
    gap: var(--space-3);
    padding: var(--space-6);
  }
}
</style>
