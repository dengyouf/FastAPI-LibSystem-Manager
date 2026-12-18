<template>
  <div class="login-page">
    <div class="login-bg">
      <div class="bg-circle c1"></div>
      <div class="bg-circle c2"></div>
      <div class="bg-circle c3"></div>
    </div>
    <div class="login-card">
      <div class="login-header">
        <el-icon :size="48" color="#409eff"><Reading /></el-icon>
        <h1>图书馆管理系统</h1>
        <p>Library Management System</p>
      </div>
      <el-form ref="formRef" :model="form" :rules="rules" size="large" @keyup.enter="handleLogin">
        <el-form-item prop="role">
          <el-radio-group v-model="form.role" class="role-group">
            <el-radio-button value="admin">管理员</el-radio-button>
            <el-radio-button value="reader">读者</el-radio-button>
          </el-radio-group>
        </el-form-item>
        <el-form-item prop="username">
          <el-input v-model="form.username" placeholder="请输入用户名" prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="form.password" type="password" placeholder="请输入密码" prefix-icon="Lock" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" class="login-btn" :loading="loading" @click="handleLogin">
            登 录
          </el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { useUserStore } from '@/stores/user';
import { login } from '@/api';


const router = useRouter()
const userStore = useUserStore()
const formRef = ref(null)
const loading = ref(false)

const form = reactive({
  username: 'admin',
  password: 'admin123',
  role: 'admin',
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }],
  role: [{ required: true, message: '请选择角色', trigger: 'change' }],
}

async function handleLogin() {
    await formRef.value.validate()
    loading.value = true
    try {
        const res = await login(form)
        console.log(res)
        userStore.setLogin(res)
        ElMessage.success('登录成功')
        router.push(form.role === 'admin' ? '/admin/dashboard' : '/reader/books')
    }catch (e) {
    // 错误已在拦截器处理
    } finally {
        loading.value = false
    }
}

</script>

<style scoped>
.login-page {
  width: 100%;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
}
.login-bg { position: absolute; inset: 0; overflow: hidden; }
.bg-circle {
  position: absolute;
  border-radius: 50%;
  opacity: 0.15;
  background: #fff;
}
.c1 { width: 400px; height: 400px; top: -100px; left: -100px; animation: float 8s ease-in-out infinite; }
.c2 { width: 300px; height: 300px; bottom: -80px; right: -60px; animation: float 6s ease-in-out infinite reverse; }
.c3 { width: 200px; height: 200px; top: 50%; left: 60%; animation: float 10s ease-in-out infinite; }
@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-30px); }
}
.login-card {
  width: 420px;
  padding: 40px 36px;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 20px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
  backdrop-filter: blur(10px);
  position: relative;
  z-index: 1;
}

.login-header { text-align: center; margin-bottom: 30px; }
.login-header h1 { font-size: 22px; color: #303133; margin: 12px 0 4px; }
.login-header p { font-size: 13px; color: #909399; letter-spacing: 1px; }
.role-group { width: 100%; display: flex; }
.role-group :deep(.el-radio-button) { flex: 1; }
.role-group :deep(.el-radio-button__inner) { width: 100%; }
.login-btn { width: 100%; height: 44px; font-size: 16px; border-radius: 8px; }
.login-tip { text-align: center; margin-top: 16px; color: #909399; font-size: 12px; line-height: 1.8; }

</style>