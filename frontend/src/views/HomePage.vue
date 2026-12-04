<template>
  <div class="home">
    <!-- Hero -->
    <section class="hero">
      <div class="container">
        <div class="hero__content">
          <p class="hero__badge">Image Processing &amp; Learning Studio</p>
          <h1 class="hero__title">
            Explore the Science<br />
            Behind Every <span class="text-accent">Pixel</span>.
          </h1>
          <p class="hero__description">
            A premium educational platform where you learn, visualize, and experiment
            with real image-processing algorithms — from color theory to edge detection.
          </p>
          <div class="hero__actions">
            <router-link to="/explore" class="btn btn--primary btn--lg">
              Explore Tasks
            </router-link>
            <router-link to="/studio" class="btn btn--secondary btn--lg">
              Try Studio
            </router-link>
          </div>
        </div>
      </div>
    </section>

    <!-- What Is Image Processing -->
    <section class="section what-is">
      <div class="container container--narrow text-center">
        <h2>What Is Image Processing?</h2>
        <p class="what-is__text">
          Image processing is the science of analyzing and transforming digital images
          using mathematical operations. Every photo you see is a grid of numbers —
          pixel values — and by manipulating those numbers with precise algorithms,
          we can enhance contrast, detect edges, reduce noise, and reveal hidden
          information in the data.
        </p>
      </div>
    </section>

    <!-- Explore Tasks -->
    <section class="section explore-tasks">
      <div class="container">
        <div class="section__header text-center">
          <h2>Explore the Tasks</h2>
          <p>Nine fundamental image-processing operations, each with its own theory and hands-on Studio experience.</p>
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
          </router-link>
        </div>
      </div>
    </section>

    <!-- Technologies -->
    <section class="section technologies-preview">
      <div class="container">
        <div class="section__header text-center">
          <h2>Technologies Used</h2>
          <p>Built with a modern stack — every tool chosen for a specific role.</p>
        </div>
        <div class="tech-grid">
          <div v-for="tech in technologies" :key="tech.name" class="tech-card">
            <span class="tech-card__icon">{{ tech.icon }}</span>
            <h4 class="tech-card__name">{{ tech.name }}</h4>
            <p class="tech-card__role">{{ tech.role }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Final CTA -->
    <section class="section cta-section">
      <div class="container container--narrow text-center">
        <h2>Ready to Process Your Images?</h2>
        <p>Upload any image and apply real algorithms — no sign-up, no limits, all in your browser.</p>
        <div class="cta-section__actions">
          <router-link to="/studio" class="btn btn--primary btn--lg">
            Open Studio
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { tasks, technologies } from '../data/tasks.js'
</script>

<style scoped>
/* ── Hero ──────────────────────────────────────────────── */
.hero {
  padding: var(--space-24) 0 var(--space-20);
  background: var(--gradient-hero);
}

.hero__content {
  max-width: 720px;
}

.hero__badge {
  display: inline-block;
  padding: var(--space-1) var(--space-4);
  font-size: var(--fs-sm);
  font-weight: var(--fw-medium);
  color: var(--accent);
  background: var(--accent-muted);
  border-radius: var(--radius-full);
  margin-bottom: var(--space-6);
  letter-spacing: var(--ls-wide);
}

.hero__title {
  font-size: var(--fs-hero);
  font-weight: var(--fw-extrabold);
  line-height: var(--lh-tight);
  letter-spacing: -0.03em;
  margin-bottom: var(--space-6);
}

.hero__description {
  font-size: var(--fs-lg);
  line-height: var(--lh-relaxed);
  color: var(--text-secondary);
  margin-bottom: var(--space-8);
  max-width: 560px;
}

.hero__actions {
  display: flex;
  gap: var(--space-4);
  flex-wrap: wrap;
}

/* ── Buttons ──────────────────────────────────────────── */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: var(--space-3) var(--space-6);
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  border-radius: var(--radius-full);
  text-decoration: none;
  transition: all var(--transition-fast);
  cursor: pointer;
  border: none;
}

.btn--lg {
  padding: var(--space-4) var(--space-8);
  font-size: var(--fs-base);
}

.btn--primary {
  color: var(--text-inverse);
  background: var(--accent);
}

.btn--primary:hover {
  background: var(--accent-hover);
  transform: translateY(-1px);
  box-shadow: 0 4px 14px var(--accent-glow);
  color: var(--text-inverse);
}

.btn--secondary {
  color: var(--text-primary);
  background: var(--surface);
  border: 1px solid var(--border-primary);
}

.btn--secondary:hover {
  background: var(--surface-hover);
  border-color: var(--border-secondary);
  transform: translateY(-1px);
  color: var(--text-primary);
}

/* ── What Is ──────────────────────────────────────────── */
.what-is__text {
  font-size: var(--fs-md);
  line-height: var(--lh-relaxed);
  max-width: 640px;
  margin: var(--space-6) auto 0;
}

/* ── Task Grid ────────────────────────────────────────── */
.section__header {
  margin-bottom: var(--space-12);
}

.section__header p {
  margin-top: var(--space-3);
  font-size: var(--fs-md);
  max-width: 560px;
  margin-left: auto;
  margin-right: auto;
}

.task-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--space-6);
}

.task-card {
  position: relative;
  padding: var(--space-8) var(--space-6);
  background: var(--gradient-card);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
  text-decoration: none;
  transition: transform var(--transition-fast),
              box-shadow var(--transition-fast),
              border-color var(--transition-fast);
  box-shadow: var(--shadow-card);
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
  display: block;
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
}

/* ── Tech Grid ────────────────────────────────────────── */
.tech-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-4);
}

.tech-card {
  padding: var(--space-6);
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-md);
  text-align: center;
  transition: box-shadow var(--transition-fast),
              border-color var(--transition-fast);
}

.tech-card:hover {
  box-shadow: var(--shadow-md);
  border-color: var(--border-secondary);
}

.tech-card__icon {
  font-size: var(--fs-2xl);
  display: block;
  margin-bottom: var(--space-3);
}

.tech-card__name {
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  color: var(--text-primary);
  margin-bottom: var(--space-1);
}

.tech-card__role {
  font-size: var(--fs-xs);
  color: var(--text-tertiary);
}

/* ── CTA Section ──────────────────────────────────────── */
.cta-section {
  background: var(--bg-secondary);
  border-top: 1px solid var(--border-primary);
}

.cta-section h2 {
  margin-bottom: var(--space-3);
}

.cta-section p {
  font-size: var(--fs-md);
  margin-bottom: var(--space-8);
  max-width: 500px;
  margin-left: auto;
  margin-right: auto;
}

.cta-section__actions {
  display: flex;
  justify-content: center;
}

/* ── Responsive ───────────────────────────────────────── */
@media (max-width: 1024px) {
  .task-grid,
  .tech-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .hero {
    padding: var(--space-16) 0 var(--space-12);
  }

  .hero__title {
    font-size: var(--fs-3xl);
  }

  .hero__description {
    font-size: var(--fs-base);
  }
}

@media (max-width: 480px) {
  .task-grid {
    grid-template-columns: 1fr;
  }

  .tech-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .hero__title {
    font-size: var(--fs-2xl);
  }

  .hero__actions {
    flex-direction: column;
  }
}
</style>
