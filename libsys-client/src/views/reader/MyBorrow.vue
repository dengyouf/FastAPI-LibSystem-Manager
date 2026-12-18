<template>
  <div class="page-container">
    <div class="search-bar">
      <el-select v-model="status" placeholder="借阅状态" clearable style="width:140px" @change="loadData">
        <el-option label="借出" :value="1" />
        <el-option label="已还" :value="2" />
        <el-option label="超期" :value="3" />
      </el-select>
      <el-button type="primary" @click="loadData"><el-icon><Search /></el-icon>查询</el-button>
    </div>
    <div class="table-card">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="book_title" label="图书" min-width="180" show-overflow-tooltip />
        <el-table-column prop="borrow_time" label="借阅时间" min-width="170" />
        <el-table-column prop="due_time" label="应还时间" min-width="170" />
        <el-table-column prop="return_time" label="归还时间" min-width="170" />
        <el-table-column prop="renew_count" label="续借次数" min-width="90" />
        <el-table-column prop="fine" label="罚款(元)" min-width="90">
          <template #default="{ row }">
            <span :style="{ color: row.fine > 0 ? '#f56c6c' : '#606266' }">{{ row.fine || 0 }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="status_text" label="状态" min-width="80">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ row.status_text }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" min-width="160" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.status === 1" type="success" link @click="handleReturn(row)">还书</el-button>
            <el-button v-if="row.status === 1" type="primary" link @click="handleRenew(row)">续借</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          layout="total, sizes, prev, pager, next" @change="loadData" />
      </div>
    </div>
  </div>
</template>

<script setup>
/** 读者我的借阅页面 */
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getMyBorrows, returnBook, renewBook } from '@/api'

const status = ref(null)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const tableData = ref([])

function statusType(s) {
  return { 1: 'warning', 2: 'success', 3: 'danger' }[s] || 'info'
}

async function loadData() {
  const res = await getMyBorrows({ page: page.value, page_size: pageSize.value, status: status.value || 0 })
  tableData.value = res.list
  total.value = res.total
}

async function handleReturn(row) {
  await ElMessageBox.confirm(`确定归还「${row.book_title}」吗？`, '还书确认', { type: 'info' })
  const res = await returnBook(row.id)
  ElMessage.success(res.msg)
  loadData()
}

async function handleRenew(row) {
  await ElMessageBox.confirm(`确定续借「${row.book_title}」吗？`, '续借确认', { type: 'info' })
  await renewBook(row.id)
  ElMessage.success('续借成功')
  loadData()
}

onMounted(loadData)
</script>
