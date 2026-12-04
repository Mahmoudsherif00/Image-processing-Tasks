<template>
  <div class="learn-page">
    <section class="section">
      <div class="container">
        <div class="page-header">
          <p class="page-header__badge">Learning Hub</p>
          <h1>Learn Image Processing</h1>
          <p class="page-header__desc">
            Start from the fundamentals and work through nine core techniques.
            Each lesson includes the mathematical theory, visual examples, and hands-on Studio practice.
          </p>
        </div>

        <div class="learn-intro">
          <div class="learn-intro__card">
            <h3>What You'll Learn</h3>
            <p>
              Digital images are grids of numbers. By applying mathematical operations to those numbers,
              we can enhance, transform, analyze, and understand visual information. This curriculum covers
              the essential algorithms — from pixel arithmetic to edge detection — used in photography,
              medical imaging, computer vision, and scientific research.
            </p>
          </div>
        </div>

        <h2 class="curriculum-title">Curriculum</h2>
        <div class="task-grid">
          <router-link
            v-for="task in tasks"
            :key="task.id"
            :to="'/explore/' + task.slug"
            class="task-card"
          >
            <div class="task-card__header">
              <span class="task-card__number">{{ String(task.id).padStart(2, '0') }}</span>
              <span class="task-card__category">{{ task.category }}</span>
            </div>
            <span class="task-card__icon">{{ task.icon }}</span>
            <h3 class="task-card__title">{{ task.title }}</h3>
            <p class="task-card__desc">{{ task.description }}</p>
            <span class="task-card__link">Start Lesson →</span>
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
  letter-spacing: var(--ls-wide);
}

.page-header h1 {
  margin-bottom: var(--space-4);
}

.page-header__desc {
  font-size: var(--fs-md);
  max-width: 600px;
  line-height: var(--lh-relaxed);
}

.learn-intro {
  margin-bottom: var(--space-12);
}

.learn-intro__card {
  padding: var(--space-8);
  background: var(--bg-secondary);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
}

.learn-intro__card h3 {
  margin-bottom: var(--space-3);
}

.learn-intro__card p {
  font-size: var(--fs-base);
  line-height: var(--lh-relaxed);
}

.curriculum-title {
  margin-bottom: var(--space-8);
}

.task-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: var(--space-6);
}

.task-card {
  padding: var(--space-8) var(--space-6);
  background: var(--surface);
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
  transform: translateY(-3px);
  box-shadow: var(--shadow-card-hover);
  border-color: var(--accent);
}

.task-card__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-3);
}

.task-card__number {
  font-size: var(--fs-xs);
  font-weight: var(--fw-semibold);
  color: var(--accent);
  letter-spacing: var(--ls-wider);
}

.task-card__category {
  font-size: var(--fs-xs);
  font-weight: var(--fw-medium);
  color: var(--text-tertiary);
  padding: 2px var(--space-2);
  background: var(--bg-secondary);
  border-radius: var(--radius-sm);
}

.task-card__icon {
  font-size: var(--fs-2xl);
  margin-bottom: var(--space-3);
}

.task-card__title {
  font-size: var(--fs-lg);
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

@media (max-width: 640px) {
  .task-grid {
    grid-template-columns: 1fr;
  }
}
</style>
