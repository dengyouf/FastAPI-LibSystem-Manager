<template>
    <div class="page-container">
        <el-row :gutter="40">
            <el-col :xs="24" :md="10">
                <div class="table-card profile-card">
                <div class="profile-header">
                    <el-avatar :size="80" :style="{ background: userStore.isAdmin() ? '#409eff' : '#67c23a' }">
                    {{ profile.real_name?.charAt(0) || 'U' }}
                    </el-avatar>
                    <h2>{{ profile.real_name }}</h2>
                    <el-tag>{{ userStore.isAdmin() ? '管理员' : '读者' }}</el-tag>
                </div>
                <el-descriptions :column="1" border style="margin-top:20px">
                    <el-descriptions-item label="用户名">{{ profile.username }}</el-descriptions-item>
                    <el-descriptions-item v-if="profile.card_no" label="借书证号">{{ profile.card_no }}</el-descriptions-item>
                    <el-descriptions-item v-if="profile.phone" label="电话">{{ profile.phone }}</el-descriptions-item>
                    <el-descriptions-item v-if="profile.email" label="邮箱">{{ profile.email }}</el-descriptions-item>
                    <el-descriptions-item v-if="profile.max_borrow" label="借阅上限">{{ profile.max_borrow }} 本</el-descriptions-item>
                </el-descriptions>
                </div>
            </el-col>
            <el-col :xs="24" :md="14">
                <div class="table-card">
                <h3 style="margin-bottom:20px;color:#303133">修改密码</h3>
                <el-form ref="formRef" :model="pwdForm" :rules="pwdRules" label-width="100px" style="max-width:400px">
                    <el-form-item label="原密码" prop="old_password"><el-input v-model="pwdForm.old_password" type="password" show-password /></el-form-item>
                    <el-form-item label="新密码" prop="new_password"><el-input v-model="pwdForm.new_password" type="password" show-password /></el-form-item>
                    <el-form-item label="确认密码" prop="confirm_password"><el-input v-model="pwdForm.confirm_password" type="password" show-password /></el-form-item>
                    <el-form-item><el-button type="primary" @click="handleChangePwd">修改密码</el-button></el-form-item>
                </el-form>
                </div>
            </el-col>
        </el-row>
    </div>
</template>

<script setup>
import { ref,reactive, onMounted } from 'vue';
import { useUserStore } from '@/stores/user';
import { ElMessage } from 'element-plus';
import { getProfile, changePassword } from '@/api';

const userStore = useUserStore()
const profile = ref({})
const formRef = ref(null)
const pwdForm = reactive({ old_password: '', new_password: '', confirm_password: '' })
const pwdRules = {
  old_password: [{ required: true, message: '请输入原密码', trigger: 'blur' }],
  new_password: [{ required: true, message: '请输入新密码', trigger: 'blur' }, { min: 6, message: '密码至少6位', trigger: 'blur' }],
  confirm_password: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    { validator: (r, v, cb) => v === pwdForm.new_password ? cb() : cb(new Error('两次密码不一致')), trigger: 'blur' },
  ],
}

// 获取用户信息
const loadProfile = async() =>{
    const res = await getProfile()
    console.log(res)
    profile.value = res
}
onMounted(loadProfile)

// 修改账号密码
const handleChangePwd = async()=>{
      await formRef.value.validate()
  await changePassword({ old_password: pwdForm.old_password, new_password: pwdForm.new_password })
  ElMessage.success('密码修改成功')
  pwdForm.old_password = ''
  pwdForm.new_password = ''
  pwdForm.confirm_password = ''
}

</script>

<style scoped>
.profile-card { text-align: center; }
.profile-header h2 { margin: 12px 0 8px; color: #303133; }
</style>