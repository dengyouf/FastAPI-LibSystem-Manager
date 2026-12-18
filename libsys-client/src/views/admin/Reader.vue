<template>
  <div class="page-container">
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="搜索姓名/用户名/借书证号" clearable style="width:260px" @clear="loadData" />
      <el-button type="primary" @click="loadData"><el-icon><Search /></el-icon>搜索</el-button>
      <el-button type="success" @click="openDialog()"><el-icon><Plus /></el-icon>新增读者</el-button>
    </div>
    <div class="table-card">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="id" label="ID" min-width="60" />
        <el-table-column prop="username" label="用户名" min-width="120" />
        <el-table-column prop="card_no" label="借书证号" min-width="130" />
        <el-table-column prop="real_name" label="姓名" min-width="100" />
        <el-table-column prop="gender" label="性别" min-width="70">
          <template #default="{ row }">{{ row.gender === 1 ? '男' : '女' }}</template>
        </el-table-column>
        <el-table-column prop="phone" label="电话" min-width="130" />
        <el-table-column prop="email" label="邮箱" min-width="180" show-overflow-tooltip />
        <el-table-column prop="max_borrow" label="借阅上限" min-width="90" />
        <el-table-column prop="status" label="状态" min-width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">{{ row.status === 1 ? '正常' : '禁用' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="注册时间" min-width="170" />
        <el-table-column label="操作" min-width="160" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog(row)">编辑</el-button>
            <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          layout="total, sizes, prev, pager, next" @change="loadData" />
      </div>
    </div>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑读者' : '新增读者'" width="520px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="90px">
        <el-form-item v-if="!isEdit" label="用户名" prop="username"><el-input v-model="form.username" /></el-form-item>
        <el-form-item v-if="!isEdit" label="密码"><el-input v-model="form.password" placeholder="默认123456" /></el-form-item>
        <el-form-item label="借书证号" prop="card_no"><el-input v-model="form.card_no" /></el-form-item>
        <el-form-item label="姓名" prop="real_name"><el-input v-model="form.real_name" /></el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="form.gender"><el-radio :value="1">男</el-radio><el-radio :value="2">女</el-radio></el-radio-group>
        </el-form-item>
        <el-form-item label="电话"><el-input v-model="form.phone" /></el-form-item>
        <el-form-item label="邮箱"><el-input v-model="form.email" /></el-form-item>
        <el-form-item label="借阅上限"><el-input-number v-model="form.max_borrow" :min="1" :max="20" /></el-form-item>
        <el-form-item label="状态"><el-switch v-model="form.status" :active-value="1" :inactive-value="0" /></el-form-item>
        <el-form-item v-if="isEdit" label="重置密码"><el-input v-model="form.password" placeholder="留空则不修改" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>



<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getReaderList, addReader, updateReader, deleteReader } from '@/api'


const keyword = ref("")
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const tableData = ref([])

const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const formRef = ref(null)
const form = reactive({ 
    username: '', 
    password: '123456', 
    card_no: '', 
    real_name: '', 
    gender: 1, 
    phone: '', 
    email: '', 
    max_borrow: 5, 
    status: 1 
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  card_no: [{ required: true, message: '请输入借书证号', trigger: 'blur' }],
  real_name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
}

const loadData = async() => {
  const res = await getReaderList({ page: page.value, page_size: pageSize.value, keyword: keyword.value })
  tableData.value = res.list
  total.value = res.total
}

const handleSubmit = async() => {
    console.log("------handleSubmit-----")
  await formRef.value.validate()
  const data = { ...form }
  if (isEdit.value && !data.password) delete data.password
  if (isEdit.value) {
    await updateReader(editId.value, data)
    ElMessage.success('修改成功')
  } else {
    await addReader(data)
    ElMessage.success('添加成功')
  }
  dialogVisible.value = false
  loadData()
}

const  handleDelete = async(row) => {
  await ElMessageBox.confirm(`确定删除读者「${row.real_name}」吗？`, '提示', { type: 'warning' })
  await deleteReader(row.id)
  ElMessage.success('删除成功')
  loadData()
}


const  openDialog = async(row)=> {
  isEdit.value = !!row
  editId.value = row?.id || null
  Object.assign(form, {
    username: row?.username || '', 
    password: row ? '' : '123456',
    card_no: row?.card_no || '', 
    real_name: row?.real_name || '',
    gender: row?.gender || 1, 
    phone: row?.phone || '', 
    email: row?.email || '',
    max_borrow: row?.max_borrow || 5, 
    status: row?.status ?? 1,
  })
  dialogVisible.value = true
}

onMounted(loadData)
</script>