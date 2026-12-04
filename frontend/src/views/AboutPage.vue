<template>
  <div class="about-page">
    <section class="section">
      <div class="container container--narrow">
        <div class="page-header">
          <p class="page-header__badge">About</p>
          <h1>About Pixel Lab</h1>
        </div>

        <div class="about-content">
          <div class="about-card">
            <h3>The Story</h3>
            <p>
              Pixel Lab was born from nine university image-processing modules.
              Rather than letting the algorithms sit in Jupyter notebooks, we built a
              premium, interactive platform where anyone can learn the theory, see the
              math, and experiment with real processing — all in the browser.
            </p>
          </div>

          <div class="about-card">
            <h3>The Philosophy</h3>
            <p>
              Every algorithm in the Studio runs the exact same Python code from the
              original assignments. Nothing has been simplified, approximated, or
              rewritten in JavaScript. When you click Apply, the actual NumPy, OpenCV,
              and scikit-image functions execute on the backend and return real results.
            </p>
          </div>

          <div class="about-card">
            <h3>Our Guarantees</h3>
            <ul class="guarantee-list">
              <li>
                <span class="guarantee-icon">✓</span>
                <span>Every result comes from the actual Python algorithm — never fabricated</span>
              </li>
              <li>
                <span class="guarantee-icon">✓</span>
                <span>Processing always starts from the original image — no hidden chaining</span>
              </li>
              <li>
                <span class="guarantee-icon">✓</span>
                <span>All measurements are real — dimensions, pixel values, timing, SNR</span>
              </li>
              <li>
                <span class="guarantee-icon">✓</span>
                <span>No fake loading bars or artificial delays — skeletons show only during real work</span>
              </li>
              <li>
                <span class="guarantee-icon">✓</span>
                <span>The approved grayscale formula (0.299R + 0.587G + 0.114B) is preserved exactly</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="about-cta text-center">
          <router-link to="/studio" class="btn btn--primary btn--lg">
            Try the Studio
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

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

.about-content {
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  margin-bottom: var(--space-12);
}

.about-card {
  padding: var(--space-8);
  background: var(--surface);
  border: 1px solid var(--border-primary);
  border-radius: var(--radius-lg);
}

.about-card h3 {
  font-size: var(--fs-xl);
  margin-bottom: var(--space-4);
}

.about-card p {
  font-size: var(--fs-base);
  line-height: var(--lh-relaxed);
}

.guarantee-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
  margin-top: var(--space-2);
}

.guarantee-list li {
  display: flex;
  align-items: flex-start;
  gap: var(--space-3);
  font-size: var(--fs-base);
  line-height: var(--lh-normal);
  color: var(--text-secondary);
}

.guarantee-icon {
  color: var(--accent);
  font-weight: var(--fw-bold);
  flex-shrink: 0;
  margin-top: 2px;
}

.about-cta {
  padding-top: var(--space-4);
}

.btn {
  display: inline-flex;
  align-items: center;
  padding: var(--space-3) var(--space-6);
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  border-radius: var(--radius-full);
  text-decoration: none;
  transition: all var(--transition-fast);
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
</style>
