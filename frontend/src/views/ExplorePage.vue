<template>
  <div class="explore-page">
    <section class="section">
      <div class="container">
        <div class="page-header text-center">
          <p class="page-header__badge">All Tasks</p>
          <h1>Explore the Tasks</h1>
          <p class="page-header__desc">
            Nine image-processing operations. Each one teaches you the theory, shows the math,
            and lets you experiment in the Studio.
          </p>
        </div>

        <div class="task-grid">
          <router-link
            v-for="task in tasks"
            :key="task.id"
            :to="'/explore/' + task.slug"
            class="task-card"
          >
            <span class="task-card__number">{{ String(task.id).padStart(2, '0') }}</span>
            <span class="task-card__icon">{{ task.icon }}</span>
            <h3 class="task-card__title">{{ task.title }}</h3>
            <p class="task-card__desc">{{ task.description }}</p>
            <span class="task-card__link">Learn More →</span>
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { tasks } from '../data/tasks.js'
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
  max-width: 560px;
  margin: var(--space-3) auto 0;
  line-height: var(--lh-relaxed);
}

.task-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--space-6);
}

.task-card {
  padding: var(--space-8) var(--space-6);
  background: var(--gradient-card);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  text-decoration: none;
  transition: transform var(--transition-fast),
              box-shadow var(--transition-fast),
              border-color var(--transition-fast);
  box-shadow: var(--shadow-card);
  display: flex;
  flex-direction: column;
}

.task-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-card-hover);
  border-color: var(--accent);
}

.task-card__number {
  font-size: var(--fs-xs);
  font-weight: var(--fw-semibold);
  color: var(--accent);
  letter-spacing: var(--ls-wider);
}

.task-card__icon {
  font-size: var(--fs-2xl);
  margin: var(--space-3) 0;
}

.task-card__title {
  font-size: var(--fs-base);
  font-weight: var(--fw-semibold);
  color: var(--text-primary);
  margin-bottom: var(--space-2);
}

.task-card__desc {
  font-size: var(--fs-sm);
  color: var(--text-secondary);
  line-height: var(--lh-normal);
  flex: 1;
}

.task-card__link {
  margin-top: var(--space-4);
  font-size: var(--fs-sm);
  font-weight: var(--fw-medium);
  color: var(--accent);
}

@media (max-width: 1024px) {
  .task-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 480px) {
  .task-grid {
    grid-template-columns: 1fr;
  }
}
</style>
