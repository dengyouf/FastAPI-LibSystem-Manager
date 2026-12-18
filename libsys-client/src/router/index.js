import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'


const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import("@/views/Login.vue"),
    meta: { title: '登陆'}
  },
    {
    path: '/admin',
    component: () => import('@/views/layout/AdminLayout.vue'),
    redirect: '/admin/dashboard',
    meta: { requiresAuth: true, role: 'admin' },
    children: [
      { path: 'dashboard', name: 'Dashboard', component: () => import('@/views/admin/Dashboard.vue'), meta: { title: '首页概览' } },
      { path: 'category', name: 'Category', component: () => import('@/views/admin/Category.vue'), meta: { title: '分类管理' } },
      { path: 'book', name: 'Book', component: () => import('@/views/admin/Book.vue'), meta: { title: '图书管理' } },
      { path: 'reader', name: 'Reader', component: () => import('@/views/admin/Reader.vue'), meta: { title: '读者管理' } },
      { path: 'borrow', name: 'Borrow', component: () => import('@/views/admin/Borrow.vue'), meta: { title: '借阅管理' } },
      { path: 'record', name: 'Record', component: () => import('@/views/admin/Record.vue'), meta: { title: '借阅记录' } },
      { path: 'profile', name: 'AdminProfile', component: () => import('@/views/Profile.vue'), meta: { title: '个人信息' } },
    ],
  },
  {
    path: '/',
    redirect: '/login',
  },
  {
    path: '/reader',
    component: () => import('@/views/layout/ReaderLayout.vue'),
    redirect: '/reader/books',
    meta: { requiresAuth: true, role: 'reader' },
    children: [
      { path: 'books', name: 'ReaderBooks', component: () => import('@/views/reader/Books.vue'), meta: { title: '图书浏览' } },
      { path: 'my-borrow', name: 'MyBorrow', component: () => import('@/views/reader/MyBorrow.vue'), meta: { title: '我的借阅' } },
      { path: 'profile', name: 'ReaderProfile', component: () => import('@/views/Profile.vue'), meta: { title: '个人信息' } },
    ],
  },
]
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: routes,
})



// /** 路由守卫 - 登录和权限校验 */
// router.beforeEach((to, from, next) => {
//   document.title = to.meta.title ? `${to.meta.title} - Python图书馆管理系统` : 'Python图书馆管理系统'
//   const userStore = useUserStore()

//   if (to.path === '/login') {
//     next()
//     return
//   }

//   if (to.meta.requiresAuth && !userStore.isLoggedIn()) {
//     next('/login')
//     return
//   }

//   if (to.meta.role && to.meta.role !== userStore.role) {
//     next(userStore.role === 'admin' ? '/admin/dashboard' : '/reader/books')
//     return
//   }

//   next()
// })

/** 路由守卫 - 登录和权限校验 */
router.beforeEach((to) => {
  document.title = to.meta.title
    ? `${to.meta.title} - Python图书馆管理系统`
    : 'Python图书馆管理系统'

  const userStore = useUserStore()

  // 登录页直接放行
  if (to.path === '/login') {
    return
  }

  // 需要登录但未登录 → 跳登录页
  if (to.meta.requiresAuth && !userStore.isLoggedIn()) {
    return '/login'
  }

  // 角色不匹配 → 跳各自首页
  if (to.meta.role && to.meta.role !== userStore.role) {
    return userStore.role === 'admin' ? '/admin/dashboard' : '/reader/books'
  }

  // 兜底：什么都不返回 = 放行（不要写 next()）
})
export default router
