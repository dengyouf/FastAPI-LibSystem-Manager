<template>
    <div class="page-container">
        <div class="search-bar">
            <el-input v-model="keyword" placeholder="搜索读者/图书/借书证号" clearable style="width:260px" @clear="loadData" />
            <el-select v-model="status" placeholder="借阅状态" clearable style="width:140px" @change="loadData">
                <el-option label="借出" :value="1" />
                <el-option label="已还" :value="2" />
                <el-option label="超期" :value="3" />
            </el-select>
             <el-button type="primary" @click="loadData"><el-icon><Search /></el-icon>搜索</el-button>
        </div>
        <div class="table-card">
            <el-table :data="tableData" stripe border style="width:100%">
                <el-table-column prop="id" label="ID" min-width="60" />
                <el-table-column prop="reader_name" label="读者" min-width="100" />
                <el-table-column prop="card_no" label="借书证号" min-width="130" />
                <el-table-column prop="book_title" label="图书" min-width="180" show-overflow-tooltip />
                <el-table-column prop="borrow_time" label="借阅时间" min-width="170" />
                <el-table-column prop="due_time" label="应还时间" min-width="170" />
                <el-table-column prop="return_time" label="归还时间" min-width="170" />
                <el-table-column prop="renew_count" label="续借" min-width="70" />
                <el-table-column prop="fine" label="罚款(元)" min-width="90" />
                <el-table-column prop="status_text" label="状态" min-width="80">
                <template #default="{ row }">
                    <el-tag :type="statusType(row.status)" size="small">{{ row.status_text }}</el-tag>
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
/** 借阅记录查询页面 */
import {ref, onMounted} from "vue";
import { getBorrowList } from "@/api";


const keyword = ref("")
const status = ref(null)
const page= ref(1)
const pageSize = ref(10)
const total = ref(0)
const tableData = ref([])

const statusType = (s) => {
    return { 1: 'warning', 2: 'success', 3: 'danger' }[s] || 'info'
}

const  loadData = async() =>{
  const res = await getBorrowList({ page: page.value, page_size: pageSize.value, keyword: keyword.value, status: status.value || 0 })
  tableData.value = res.list
  total.value = res.total
}

onMounted(loadData)
</script>