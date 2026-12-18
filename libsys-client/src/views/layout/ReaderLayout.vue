<template>
  <el-container class="layout-container">
    <!-- 侧边栏 -->
    <el-aside :width="isCollapse ? '64px' : '220px'" class="layout-aside reader-aside">
      <div class="logo-area">
        <el-icon :size="28"><Reading /></el-icon>
        <span v-show="!isCollapse" class="logo-text">读者中心</span>
      </div>
      <el-menu
        :default-active="route.path"
        :collapse="isCollapse"
        router
        background-color="#2c3e50"
        text-color="#bdc3c7"
        active-text-color="#67c23a"
        class="side-menu"
      >
        <el-menu-item v-for="item in menuList" :key="item.path" :index="item.path">
          <el-icon><component :is="item.icon" /></el-icon>
          <template #title>{{ item.title }}</template>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header class="layout-header">
        <div class="header-left">
          <el-icon class="collapse-btn" @click="isCollapse = !isCollapse">
            <Fold v-if="!isCollapse" /><Expand v-else />
          </el-icon>
          <el-breadcrumb separator="/">
            <el-breadcrumb-item>读者</el-breadcrumb-item>
            <el-breadcrumb-item>{{ route.meta.title }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="header-right">
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-avatar :size="32" style="background: #67c23a">{{ userStore.realName?.charAt(0) }}</el-avatar>
              <span class="user-name">{{ userStore.realName }}</span>
              <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人信息</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <el-main class="layout-main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
/**
 * 读者布局组件
 */
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessageBox } from 'element-plus'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const isCollapse = ref(false)

const menuList = [
  { path: '/reader/books', title: '图书浏览', icon: 'Search' },
  { path: '/reader/my-borrow', title: '我的借阅', icon: 'Collection' },
  { path: '/reader/profile', title: '个人信息', icon: 'Setting' },
]

function handleCommand(cmd) {
  if (cmd === 'profile') {
    router.push('/reader/profile')
  } else if (cmd === 'logout') {
    ElMessageBox.confirm('确定退出登录吗？', '提示', { type: 'warning' }).then(() => {
      userStore.logout()
      router.push('/login')
    }).catch(() => {})
  }
}
</script>

<style scoped>
.layout-container { height: 100vh; }
.layout-aside { transition: width 0.3s; overflow: hidden; }
.reader-aside { background: #2c3e50; }
.logo-area {
  height: 60px; display: flex; align-items: center; justify-content: center;
  gap: 10px; color: #fff; font-size: 18px; font-weight: 700;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}
.logo-text { white-space: nowrap; }
.side-menu { border-right: none; }
.layout-header {
  background: #fff; display: flex; align-items: center; justify-content: space-between;
  box-shadow: 0 1px 4px rgba(0,0,0,0.08); padding: 0 20px; height: 60px;
}
.header-left { display: flex; align-items: center; gap: 16px; }
.collapse-btn { font-size: 20px; cursor: pointer; color: #606266; }
.user-info { display: flex; align-items: center; gap: 8px; cursor: pointer; color: #303133; }
.user-name { font-size: 14px; }
.layout-main { background: #f0f2f5; padding: 0; overflow-y: auto; }
</style>
