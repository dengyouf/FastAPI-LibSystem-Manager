<template>
    <div class="page-container">
        <div class="search-bar">
            <el-select v-model="form.reader_id" placeholder="选择读者" filterable style="width:220px">
                <el-option v-for="r in readers" :key="r.id" :label="`${r.real_name}`" :value="r.id" ></el-option>
            </el-select>
            <el-select v-model="form.book_id" placeholder="选择图书" filterable style="width:280px"">
                <el-option v-for="b in books" :key="b.id" :label="`${b.title} (库存:${b.stock_count})`" :value="b.id" :disabled="b.stock_count <= 0"></el-option>
            </el-select>
            <el-button type="primary" @click="handleLend"><el-icon><Switch /></el-icon>办理借书</el-button>
        </div>

        <div class="table-card">
             <h3 style="margin-bottom:16px;color:#303133">当前在借图书</h3>
             <el-table :data="borrowingList" stripe border style="width: 100%;">
                <el-table-column prop="reader_name" label="读者" min-width="100" />
                <el-table-column prop="card_no" label="借书证号" min-width="130" />
                <el-table-column prop="book_title" label="图书" min-width="180" show-overflow-tooltip />
                <el-table-column prop="borrow_time" label="借阅时间" min-width="170" />
                <el-table-column prop="due_time" label="应还时间" min-width="170" />
                <el-table-column prop="renew_count" label="续借次数" min-width="90" />
                <el-table-column prop="status_text" label="状态" min-width="80">
                    <template #default="{ row }">
                        <el-tag :type="row.status === 3 ? 'danger' : 'warning'" size="small">{{ row.status_text }} </el-tag>
                    </template>
                </el-table-column>
                <el-table-column prop="fine" label="罚款(元)" min-width="90" />
                <el-table-column label="操作" min-width="180" fixed="right">
                    <template #default="{ row }">
                        <el-button v-if="row.status !== 2" type="success" link @click="handleReturn(row)">还书</el-button>
                        <el-button v-if="row.status === 1" type="primary" link @click="handleRenew(row)">续借</el-button>
                    </template>      
                </el-table-column>
             </el-table>
        </div>
    </div>
</template>


<script setup>
/** 借阅管理页面 - 管理员办理借书/还书/续借 */
import { ElMessage, ElMessageBox } from 'element-plus';
import { ref, reactive, onMounted } from 'vue';
import { getAllReaders, getBookList, getBorrowList, lendBook, renewBook, returnBook } from '@/api';

const readers = ref([])
const books = ref([])
const borrowingList = ref([])
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const form = reactive({
    reader_id: null, 
    book_id: null
})

const loadReaders = async () => {
    const res = await getAllReaders()
    readers.value = res
}
const loadBooks = async() => {
    const res = await getBookList({page:1, page_size: 100})
    books.value = res.list
}

const loadBorrowing = async()=> {
     const res = await getBorrowList({ page: page.value, page_size: pageSize.value, active_only: 1 })
    borrowingList.value = res.list
    total.value = res.total
}

onMounted(() => { loadReaders(); loadBooks(); loadBorrowing() })

const handleLend = async() => {
    if (!form.reader_id || !form.book_id) {
        ElMessage.warning('请选择读者和图书')
        return
    }
    await lendBook(form) 
    ElMessage.success("借书成功")
    form.book_id = null
    loadBooks()
    loadBorrowing()
}

const handleReturn = async(row) => {
    await ElMessageBox.confirm(`确定为「${row.reader_name}」办理还书吗？`, '还书确认', { type: 'info' })
    const res = await returnBook(row.id)
    console.log("sssssss", res)
    ElMessage.success(res.msg)
    loadBooks()
    loadBorrowing()
}

const handleRenew = async(row) => {
    await ElMessageBox.confirm(`确定为「${row.book_title}」办理续借吗？`, '续借确认', { type: 'info' })
    await renewBook(row.id)
    ElMessage.success('续借成功')
    loadBorrowing()
}

</script>