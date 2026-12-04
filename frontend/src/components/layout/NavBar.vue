<template>
  <header class="navbar" :class="{ scrolled: isScrolled, open: menuOpen }">
    <div class="navbar__inner container--wide">
      <router-link to="/" class="navbar__logo" @click="menuOpen = false">
        <div class="pixel-grid" aria-hidden="true">
          <span /><span /><span /><span />
          <span /><span class="active" /><span class="active" /><span />
          <span /><span class="active" /><span class="active" /><span />
          <span /><span /><span /><span />
        </div>
        <span class="navbar__brand">Pixel Lab</span>
      </router-link>

      <nav class="navbar__links" :class="{ show: menuOpen }">
        <router-link
          v-for="link in links"
          :key="link.to"
          :to="link.to"
          class="navbar__link"
          :class="{ active: $route.path === link.to || ($route.path.startsWith(link.to) && link.to !== '/') }"
          @click="menuOpen = false"
        >
          {{ link.label }}
        </router-link>
      </nav>

      <router-link to="/studio" class="navbar__cta" @click="menuOpen = false">
        Try Studio
      </router-link>

      <button
        class="navbar__hamburger"
        :class="{ open: menuOpen }"
        @click="menuOpen = !menuOpen"
        aria-label="Toggle menu"
      >
        <span /><span /><span />
      </button>
    </div>
  </header>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

const isScrolled = ref(false)
const menuOpen = ref(false)

const links = [
  { to: '/learn', label: 'Learn' },
  { to: '/explore', label: 'Explore' },
  { to: '/studio', label: 'Studio' },
  { to: '/technologies', label: 'Technologies' },
  { to: '/about', label: 'About' },
]

function handleScroll() {
  isScrolled.value = window.scrollY > 20
}

onMounted(() => window.addEventListener('scroll', handleScroll))
onUnmounted(() => window.removeEventListener('scroll', handleScroll))
</script>

<style scoped>
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  height: var(--nav-height);
  display: flex;
  align-items: center;
  background: var(--nav-bg);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-bottom: 1px solid transparent;
  transition: border-color var(--transition-base),
              box-shadow var(--transition-base);
}

.navbar.scrolled {
  border-bottom-color: var(--nav-border);
  box-shadow: var(--shadow-sm);
}

.navbar__inner {
  display: flex;
  align-items: center;
  width: 100%;
  max-width: var(--max-width-wide);
  margin: 0 auto;
  padding: 0 var(--space-6);
  gap: var(--space-8);
}

/* ── Logo ─────────────────────────────────────────────── */
.navbar__logo {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  text-decoration: none;
  color: var(--text-primary);
  flex-shrink: 0;
}

.pixel-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 2px;
  width: 28px;
  height: 28px;
}

.pixel-grid span {
  border-radius: 2px;
  background: var(--border-primary);
  transition: background var(--transition-fast);
}

.pixel-grid span.active {
  background: var(--accent);
}

.navbar__logo:hover .pixel-grid span.active {
  background: var(--accent-hover);
}

.navbar__brand {
  font-size: var(--fs-lg);
  font-weight: var(--fw-bold);
  letter-spacing: var(--ls-tight);
}

/* ── Links ────────────────────────────────────────────── */
.navbar__links {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  flex: 1;
}

.navbar__link {
  position: relative;
  padding: var(--space-2) var(--space-3);
  font-size: var(--fs-sm);
  font-weight: var(--fw-medium);
  color: var(--text-secondary);
  text-decoration: none;
  border-radius: var(--radius-sm);
  transition: color var(--transition-fast),
              background var(--transition-fast);
}

.navbar__link:hover {
  color: var(--text-primary);
  background: var(--surface-hover);
}

.navbar__link.active {
  color: var(--accent);
}

.navbar__link.active::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: var(--space-3);
  right: var(--space-3);
  height: 2px;
  background: var(--accent);
  border-radius: var(--radius-full);
}

/* ── CTA ──────────────────────────────────────────────── */
.navbar__cta {
  flex-shrink: 0;
  padding: var(--space-2) var(--space-5);
  font-size: var(--fs-sm);
  font-weight: var(--fw-semibold);
  color: var(--text-inverse);
  background: var(--accent);
  border-radius: var(--radius-full);
  text-decoration: none;
  transition: background var(--transition-fast),
              transform var(--transition-fast),
              box-shadow var(--transition-fast);
}

.navbar__cta:hover {
  background: var(--accent-hover);
  transform: translateY(-1px);
  box-shadow: 0 4px 14px var(--accent-glow);
  color: var(--text-inverse);
}

.navbar__cta:active {
  transform: translateY(0);
}

/* ── Hamburger ────────────────────────────────────────── */
.navbar__hamburger {
  display: none;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 5px;
  width: 40px;
  height: 40px;
  padding: 0;
  background: none;
  border: none;
  cursor: pointer;
}

.navbar__hamburger span {
  display: block;
  width: 20px;
  height: 2px;
  background: var(--text-primary);
  border-radius: var(--radius-full);
  transition: transform var(--transition-base), opacity var(--transition-fast);
}

.navbar__hamburger.open span:nth-child(1) {
  transform: translateY(7px) rotate(45deg);
}

.navbar__hamburger.open span:nth-child(2) {
  opacity: 0;
}

.navbar__hamburger.open span:nth-child(3) {
  transform: translateY(-7px) rotate(-45deg);
}

/* ── Responsive ───────────────────────────────────────── */
@media (max-width: 900px) {
  .navbar__hamburger {
    display: flex;
  }

  .navbar__cta {
    display: none;
  }

  .navbar__links {
    display: none;
    position: fixed;
    top: var(--nav-height);
    left: 0;
    right: 0;
    bottom: 0;
    flex-direction: column;
    padding: var(--space-6);
    gap: var(--space-2);
    background: var(--bg-primary);
    border-top: 1px solid var(--border-primary);
    overflow-y: auto;
  }

  .navbar__links.show {
    display: flex;
  }

  .navbar__link {
    font-size: var(--fs-md);
    padding: var(--space-3) var(--space-4);
    width: 100%;
  }

  .navbar__link.active::after {
    display: none;
  }
}
</style>
