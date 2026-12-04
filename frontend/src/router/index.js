import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/HomePage.vue'),
    meta: { theme: 'light', title: 'Pixel Lab — Image Processing & Learning Studio' }
  },
  {
    path: '/learn',
    name: 'Learn',
    component: () => import('../views/LearnPage.vue'),
    meta: { theme: 'light', title: 'Learn — Pixel Lab' }
  },
  {
    path: '/explore',
    name: 'Explore',
    component: () => import('../views/ExplorePage.vue'),
    meta: { theme: 'light', title: 'Explore Tasks — Pixel Lab' }
  },
  {
    path: '/explore/:taskId',
    name: 'TaskDetail',
    component: () => import('../views/TaskDetailPage.vue'),
    meta: { theme: 'light', title: 'Task — Pixel Lab' }
  },
  {
    path: '/studio',
    name: 'Studio',
    component: () => import('../views/StudioPage.vue'),
    meta: { theme: 'dark', title: 'Studio — Pixel Lab' }
  },
  {
    path: '/technologies',
    name: 'Technologies',
    component: () => import('../views/TechnologiesPage.vue'),
    meta: { theme: 'light', title: 'Technologies — Pixel Lab' }
  },
  {
    path: '/about',
    name: 'About',
    component: () => import('../views/AboutPage.vue'),
    meta: { theme: 'light', title: 'About — Pixel Lab' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    return { top: 0, behavior: 'smooth' }
  }
})

// Set page title and theme on each navigation
router.beforeEach((to, from, next) => {
  document.title = to.meta.title || 'Pixel Lab'
  document.documentElement.setAttribute('data-theme', to.meta.theme || 'light')
  next()
})

export default router
