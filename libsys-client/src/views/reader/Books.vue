<template>
  <div class="page-container">
    <div class="search-bar">
      <el-input v-model="keyword" placeholder="搜索书名/作者" clearable style="width:240px" @clear="loadData" />
      <el-select v-model="categoryId" placeholder="选择分类" clearable style="width:160px" @change="loadData">
        <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
      </el-select>
      <el-button type="primary" @click="loadData"><el-icon><Search /></el-icon>搜索</el-button>
    </div>

    <el-row :gutter="16">
      <el-col :xs="24" :sm="12" :md="8" :lg="6" v-for="book in tableData" :key="book.id">
        <div class="book-card">
          <div class="book-cover">
            <el-image v-if="book.cover" :src="book.cover" fit="cover" class="cover-image" />
            <div v-else class="no-cover"><el-icon :size="48"><Notebook /></el-icon></div>
          </div>
          <div class="book-info">
            <h3 class="book-title">{{ book.title }}</h3>
            <p class="book-meta">作者: {{ book.author || '未知' }}</p>
            <p class="book-meta">分类: {{ book.category_name || '未分类' }}</p>
            <div class="book-footer">
              <el-tag :type="book.stock_count > 0 ? 'success' : 'info'" size="small">
                {{ book.stock_count > 0 ? `可借 ${book.stock_count} 本` : '暂无库存' }}
              </el-tag>
              <el-button type="primary" size="small" :disabled="book.stock_count <= 0" @click="handleBorrow(book)">
                借阅
              </el-button>
            </div>
          </div>
        </div>
      </el-col>
    </el-row>

    <div class="pagination-wrap" style="margin-top:20px">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
        layout="total, prev, pager, next" @change="loadData" />
    </div>
  </div>
</template>

<script setup>
/** 读者图书浏览与在线借阅页面 */
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBookList, getAllCategories, readerBorrow } from '@/api'

const keyword = ref('')
const categoryId = ref(null)
const page = ref(1)
const pageSize = ref(12)
const total = ref(0)
const tableData = ref([])
const categories = ref([])

async function loadData() {
  const res = await getBookList({ page: page.value, page_size: pageSize.value, keyword: keyword.value, category_id: categoryId.value || 0 })
  tableData.value = res.list
  total.value = res.total
}

async function loadCategories() {
  const res = await getAllCategories()
  categories.value = res
}

async function handleBorrow(book) {
  await ElMessageBox.confirm(`确定借阅「${book.title}」吗？`, '借阅确认', { type: 'info' })
  await readerBorrow({ book_id: book.id })
  ElMessage.success('借阅成功')
  loadData()
}

onMounted(() => { loadCategories(); loadData() })
</script>

<style scoped>
.book-card {
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  margin-bottom: 16px;
  transition: transform 0.3s, box-shadow 0.3s;
}
.book-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0,0,0,0.12);
}
.book-cover {
  background: #f5f7fa;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 16px 16px 0;
}
.cover-image {
  width: 130px;
  height: 182px;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
.no-cover {
  width: 130px;
  height: 182px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  color: #c0c4cc;
  background: linear-gradient(135deg, #f5f7fa, #e4e7ed);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}
.book-info { padding: 16px; }
.book-title {
  font-size: 15px; font-weight: 600; color: #303133;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap; margin-bottom: 8px;
}
.book-meta { font-size: 13px; color: #909399; margin-bottom: 4px; }
.book-footer { display: flex; justify-content: space-between; align-items: center; margin-top: 12px; }
</style>
