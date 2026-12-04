<template>
  <footer class="footer">
    <div class="container">
      <div class="footer__inner">
        <div class="footer__brand">
          <div class="footer__logo">
            <div class="pixel-grid" aria-hidden="true">
              <span /><span /><span /><span />
              <span /><span class="active" /><span class="active" /><span />
              <span /><span class="active" /><span class="active" /><span />
              <span /><span /><span /><span />
            </div>
            <span class="footer__name">Pixel Lab</span>
          </div>
          <p class="footer__tagline">Image Processing & Learning Studio</p>
        </div>

        <div class="footer__links">
          <div class="footer__group">
            <h4 class="footer__heading">Product</h4>
            <router-link to="/explore">Explore Tasks</router-link>
            <router-link to="/studio">Studio</router-link>
            <router-link to="/learn">Learn</router-link>
          </div>
          <div class="footer__group">
            <h4 class="footer__heading">Resources</h4>
            <router-link to="/technologies">Technologies</router-link>
            <router-link to="/about">About</router-link>
          </div>
        </div>
      </div>

      <div class="footer__bottom">
        <p>© {{ year }} Pixel Lab. Built for learning.</p>
      </div>
    </div>
  </footer>
</template>

<script setup>
const year = new Date().getFullYear()
</script>

<style scoped>
.footer {
  margin-top: auto;
  padding: var(--space-16) 0 var(--space-8);
  border-top: 1px solid var(--border-primary);
  background: var(--bg-secondary);
}

.footer__inner {
  display: flex;
  justify-content: space-between;
  gap: var(--space-12);
  margin-bottom: var(--space-12);
}

.footer__brand {
  max-width: 300px;
}

.footer__logo {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  margin-bottom: var(--space-3);
}

.pixel-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 2px;
  width: 24px;
  height: 24px;
}

.pixel-grid span {
  border-radius: 2px;
  background: var(--border-primary);
}

.pixel-grid span.active {
  background: var(--accent);
}

.footer__name {
  font-size: var(--fs-lg);
  font-weight: var(--fw-bold);
  color: var(--text-primary);
}

.footer__tagline {
  font-size: var(--fs-sm);
  color: var(--text-tertiary);
}

.footer__links {
  display: flex;
  gap: var(--space-16);
}

.footer__group {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.footer__heading {
  font-size: var(--fs-xs);
  font-weight: var(--fw-semibold);
  text-transform: uppercase;
  letter-spacing: var(--ls-wider);
  color: var(--text-tertiary);
  margin-bottom: var(--space-1);
}

.footer__group a {
  font-size: var(--fs-sm);
  color: var(--text-secondary);
  text-decoration: none;
  transition: color var(--transition-fast);
}

.footer__group a:hover {
  color: var(--accent);
}

.footer__bottom {
  padding-top: var(--space-8);
  border-top: 1px solid var(--border-primary);
}

.footer__bottom p {
  font-size: var(--fs-sm);
  color: var(--text-tertiary);
}

@media (max-width: 640px) {
  .footer__inner {
    flex-direction: column;
    gap: var(--space-8);
  }

  .footer__links {
    gap: var(--space-8);
  }
}
</style>
