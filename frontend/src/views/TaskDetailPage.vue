<template>
  <div class="task-detail" v-if="task" data-theme="light">
    <!-- Breadcrumb & Top Bar -->
    <div class="breadcrumb-bar">
      <div class="container container--wide">
        <div class="breadcrumb">
          <router-link to="/">Home</router-link>
          <span class="sep">/</span>
          <router-link to="/explore">Tasks</router-link>
          <span class="sep">/</span>
          <span class="current">Task {{ String(task.id).padStart(2, '0') }}</span>
        </div>
      </div>
    </div>

    <!-- Hero Header -->
    <header class="task-hero">
      <div class="container container--narrow">
        <div class="task-hero__badge">
          <span class="badge-num">TASK {{ String(task.id).padStart(2, '0') }}</span>
          <span class="badge-cat">{{ task.category }}</span>
        </div>
        <h1 class="task-hero__title">{{ task.title }}</h1>
        <p class="task-hero__desc">{{ task.description }}</p>
      </div>
    </header>

    <!-- Main Educational Content -->
    <main class="task-body">
      <!-- 1. Introduction -->
      <section class="edu-section">
        <div class="container container--narrow">
          <div class="edu-card">
            <div class="edu-card__header">
              <span class="edu-card__step">01</span>
              <h2>Introduction</h2>
            </div>
            <p class="edu-text">{{ task.introduction }}</p>
          </div>
        </div>
      </section>

      <!-- 2. Why It Matters -->
      <section class="edu-section">
        <div class="container container--narrow">
          <div class="edu-card highlight">
            <div class="edu-card__header">
              <span class="edu-card__step">02</span>
              <h2>Why It Matters</h2>
            </div>
            <p class="edu-text">{{ task.whyItMatters }}</p>
          </div>
        </div>
      </section>

      <!-- 3. Mathematical Formula -->
      <section class="edu-section">
        <div class="container container--narrow">
          <div class="edu-card">
            <div class="edu-card__header">
              <span class="edu-card__step">03</span>
              <h2>Mathematical Formulation</h2>
            </div>

            <div class="formula-box">
              <div class="formula-label">Approved Mathematical Rule</div>
              <div class="formula-math">{{ task.formula }}</div>
            </div>

            <!-- 4. Formula Explanation -->
            <h3 class="formula-subheading">Mathematical Analysis &amp; Variables</h3>
            <p class="edu-text">{{ task.formulaExplanation }}</p>
          </div>
        </div>
      </section>

      <!-- 5. Before & After Real Demonstration -->
      <section class="edu-section">
        <div class="container container--narrow">
          <div class="edu-card">
            <div class="edu-card__header">
              <span class="edu-card__step">04</span>
              <h2>Real Before / After Demonstration</h2>
            </div>
            <p class="edu-text mb-4">
              Computed directly by the Python implementation using authentic numerical transformations:
            </p>

            <div class="comparison-grid">
              <div class="comparison-item">
                <div class="comparison-label">
                  <span class="dot source" />
                  <span>Before (Input)</span>
                </div>
                <div class="comparison-img-wrap">
                  <img
                    :src="`/demos/task_${String(task.id).padStart(2, '0')}_before.png`"
                    :alt="`${task.title} before`"
                  />
                </div>
              </div>

              <div class="comparison-item">
                <div class="comparison-label">
                  <span class="dot target" />
                  <span>After (Processed Output)</span>
                </div>
                <div class="comparison-img-wrap">
                  <img
                    :src="`/demos/task_${String(task.id).padStart(2, '0')}_after.png`"
                    :alt="`${task.title} after`"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 6. Try in Studio CTA -->
      <section class="edu-section cta-edu">
        <div class="container container--narrow text-center">
          <h2>Experiment with {{ task.shortTitle }}</h2>
          <p class="cta-desc">
            Load your own custom photo, adjust parameters, and verify measured results in the Studio.
          </p>
          <router-link :to="`/studio?task=${task.id}`" class="btn btn--primary btn--lg">
            Try in Studio
          </router-link>
        </div>
      </section>

      <!-- Task Pagination -->
      <nav class="task-nav">
        <div class="container container--narrow">
          <div class="task-nav__inner">
            <router-link
              v-if="prevTask"
              :to="`/explore/${prevTask.slug}`"
              class="nav-link prev"
            >
              <span class="nav-dir">← Previous Task</span>
              <span class="nav-title">{{ String(prevTask.id).padStart(2, '0') }}. {{ prevTask.shortTitle }}</span>
            </router-link>
            <div v-else />

            <router-link
              v-if="nextTask"
              :to="`/explore/${nextTask.slug}`"
              class="nav-link next"
            >
              <span class="nav-dir">Next Task →</span>
              <span class="nav-title">{{ String(nextTask.id).padStart(2, '0') }}. {{ nextTask.shortTitle }}</span>
            </router-link>
          </div>
        </div>
      </nav>
    </main>
  </div>

  <!-- Fallback if task not found -->
  <div v-else class="not-found container text-center section">
    <h2>Task Not Found</h2>
    <p>The requested educational page could not be located.</p>
    <router-link to="/explore" class="btn btn--primary">Return to Tasks</router-link>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { tasks, getTaskBySlug } from '../data/tasks.js'

const route = useRoute()
const task = computed(() => getTaskBySlug(route.params.taskId))

const prevTask = computed(() => {
  if (!task.value) return null
  const idx = tasks.findIndex(t => t.id === task.value.id)
  return idx > 0 ? tasks[idx - 1] : null
})

const nextTask = computed(() => {
  if (!task.value) return null
  const idx = tasks.findIndex(t => t.id === task.value.id)
  return idx < tasks.length - 1 ? tasks[idx + 1] : null
})
</script>

<style scoped>
.task-detail {
  background-color: var(--bg-primary);
  color: var(--text-primary);
}

/* ── Breadcrumb ───────────────────────────────────────── */
.breadcrumb-bar {
  padding: var(--space-4) 0;
  border-bottom: 1px solid var(--border-primary);
  background: var(--bg-secondary);
}

.breadcrumb {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-size: var(--fs-xs);
  color: var(--text-tertiary);
}

.breadcrumb a {
  color: var(--text-secondary);
  text-decoration: none;
}

.breadcrumb a:hover {
  color: var(--accent);
}

.breadcrumb .sep {
  opacity: 0.5;
}

.breadcrumb .current {
  color: var(--text-primary);
  font-weight: var(--fw-semibold);
}

/* ── Hero ─────────────────────────────────────────────── */
.task-hero {
  padding: var(--space-16) 0 var(--space-12);
  background: var(--gradient-hero);
  border-bottom: 1px solid var(--border-primary);
}

.task-hero__badge {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  margin-bottom: var(--space-4);
}

.badge-num {
  font-size: var(--fs-xs);
  font-family: var(--font-mono);
  font-weight: var(--fw-bold);
  color: var(--accent);
  letter-spacing: var(--ls-wider);
}

.badge-cat {
  font-size: var(--fs-xs);
  padding: 2px var(--space-2);
  background: var(--accent-muted);
  color: var(--accent);
  border-radius: var(--radius-sm);
  font-weight: var(--fw-medium);
}

.task-hero__title {
  font-size: var(--fs-3xl);
  font-weight: var(--fw-extrabold);
  margin-bottom: var(--space-3);
  letter-spacing: var(--ls-tight);
}

.task-hero__desc {
  font-size: var(--fs-lg);
  color: var(--text-secondary);
  line-height: var(--lh-relaxed);
}

/* ── Body ─────────────────────────────────────────────── */
.task-body {
  padding: var(--space-12) 0;
}

.edu-section {
  margin-bottom: var(--space-8);
}

.edu-card {
  padding: var(--space-8);
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-card);
}

.edu-card.highlight {
  background: linear-gradient(180deg, var(--surface) 0%, var(--bg-secondary) 100%);
  border-left: 4px solid var(--accent);
}

.edu-card__header {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  margin-bottom: var(--space-4);
}

.edu-card__step {
  font-size: var(--fs-xs);
  font-family: var(--font-mono);
  font-weight: var(--fw-bold);
  color: var(--accent);
  background: var(--accent-muted);
  padding: 2px var(--space-2);
  border-radius: var(--radius-sm);
}

.edu-card__header h2 {
  font-size: var(--fs-xl);
  font-weight: var(--fw-bold);
  margin: 0;
}

.edu-text {
  font-size: var(--fs-base);
  color: var(--text-secondary);
  line-height: var(--lh-relaxed);
}

/* ── Formula Box ──────────────────────────────────────── */
.formula-box {
  margin: var(--space-6) 0;
  padding: var(--space-6) var(--space-8);
  background: var(--bg-secondary);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  text-align: center;
}

.formula-label {
  font-size: var(--fs-xs);
  text-transform: uppercase;
  letter-spacing: var(--ls-wider);
  color: var(--text-tertiary);
  margin-bottom: var(--space-2);
  font-weight: var(--fw-semibold);
}

.formula-math {
  font-size: var(--fs-xl);
  font-family: var(--font-mono);
  font-weight: var(--fw-bold);
  color: var(--accent);
}

.formula-subheading {
  font-size: var(--fs-md);
  margin-top: var(--space-6);
  margin-bottom: var(--space-2);
}

/* ── Comparison Grid ──────────────────────────────────── */
.comparison-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-6);
  margin-top: var(--space-4);
}

.comparison-item {
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  overflow: hidden;
  background: var(--bg-secondary);
}

.comparison-label {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-3) var(--space-4);
  font-size: var(--fs-xs);
  font-weight: var(--fw-semibold);
  border-bottom: 1px solid var(--border-primary);
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: var(--radius-full);
}
.dot.source { background: #38BDF8; }
.dot.target { background: #10B981; }

.comparison-img-wrap {
  padding: var(--space-4);
  display: flex;
  align-items: center;
  justify-content: center;
}

.comparison-img-wrap img {
  border-radius: var(--radius-sm);
  max-width: 100%;
  box-shadow: var(--shadow-sm);
}

/* ── CTA ──────────────────────────────────────────────── */
.cta-edu {
  padding: var(--space-12) 0;
  background: var(--bg-secondary);
  border-radius: var(--radius-xl);
}

.cta-desc {
  max-width: 480px;
  margin: var(--space-3) auto var(--space-6);
  font-size: var(--fs-md);
}

/* ── Pagination ───────────────────────────────────────── */
.task-nav {
  margin-top: var(--space-12);
  padding-top: var(--space-8);
  border-top: 1px solid var(--border-primary);
}

.task-nav__inner {
  display: flex;
  justify-content: space-between;
  gap: var(--space-6);
}

.nav-link {
  display: flex;
  flex-direction: column;
  gap: 2px;
  text-decoration: none;
  padding: var(--space-3) var(--space-4);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-md);
  transition: all var(--transition-fast);
  max-width: 240px;
}

.nav-link.next {
  margin-left: auto;
  text-align: right;
}

.nav-link:hover {
  border-color: var(--accent);
  background: var(--surface-hover);
}

.nav-dir {
  font-size: var(--fs-xs);
  color: var(--text-tertiary);
}

.nav-title {
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  color: var(--text-primary);
}

@media (max-width: 640px) {
  .comparison-grid {
    grid-template-columns: 1fr;
  }

  .task-nav__inner {
    flex-direction: column;
  }
}
</style>
