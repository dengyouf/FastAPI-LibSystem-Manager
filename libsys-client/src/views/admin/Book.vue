<template>
    <div class="page-container">
        <div class="search-bar">
            <el-input v-model="keyword" placeholder="搜索书名/作者/ISBN" clearable style="width:240px" @clear="loadData" />
            <el-select  v-model="categoryId"  placeholder="选择分类" clearable style="width:160px" @change="loadData">
                <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id"  />
            </el-select>
            <el-button type="primary" @click="loadData"><el-icon><Search /></el-icon>搜索</el-button>
            <el-button type="success" @click="openDialog()"><el-icon><Plus /></el-icon>新增图书</el-button>
        </div>
   <div class="table-card">
    <el-table :data="tableData"  stripe border style="width:100%">
        <el-table-column prop="id" label="ID" min-width="60" />
         <el-table-column label="封面" min-width="80">
          <template #default="{ row }">
            <el-image v-if="row.cover" :src="row.cover" style="width:50px;height:65px;border-radius:4px" fit="cover" />
            <span v-else style="color:#ccc">暂无照片</span>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="书名" min-width="180" show-overflow-tooltip />
        <el-table-column prop="author" label="作者" min-width="120" />
        <el-table-column prop="category_name" label="分类" min-width="100" />
        <el-table-column prop="isbn" label="ISBN" min-width="140" />
        <el-table-column prop="price" label="定价" min-width="80" />
        <el-table-column prop="stock_count" label="库存" min-width="70">
          <template #default="{ row }">
            <el-tag :type="row.stock_count > 0 ? 'success' : 'danger'" size="small">{{ row.stock_count }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="location" label="馆藏位置" min-width="120" />
        <el-table-column prop="create_time" label="入库时间" min-width="170" />
        <el-table-column label="操作" min-width="160" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog(row)">编辑</el-button>
            <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
    </el-table>
      <div class="pagination-wrap">
        <el-pagination  v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          layout="total, sizes, prev, pager, next" @change="loadData" />
      </div>
   </div>
   <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑图书' : '新增图书'" width="640px" destroy-on-close>
    <el-form ref="formRef" :model="form" :rules="rules" label-width="90px">
        <el-row :gutter="16">
            <el-col :span="12"><el-form-item label="书名" prop="title"><el-input v-model="form.title" /></el-form-item></el-col>
            <el-col :span="12"><el-form-item label="作者"><el-input v-model="form.author" /></el-form-item></el-col>
            <el-col :span="12"><el-form-item label="ISBN"><el-input v-model="form.isbn" /></el-form-item></el-col>
            <el-col :span="12"><el-form-item label="出版社"><el-input v-model="form.publisher" /></el-form-item></el-col>
            <el-col :span="12">
            <el-form-item label="分类">
              <el-select v-model="form.category_id" placeholder="选择分类" clearable style="width:100%">
                <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12"><el-form-item label="定价"><el-input-number v-model="form.price" :min="0" :precision="2" style="width:100%" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="总量" prop="total_count"><el-input-number v-model="form.total_count" :min="1" style="width:100%" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="库存"><el-input-number v-model="form.stock_count" :min="0" style="width:100%" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="馆藏位置"><el-input v-model="form.location" /></el-form-item></el-col>
          <el-col :span="12">
                <el-form-item label="封面">
                <el-upload :show-file-list="false" :http-request="handleUpload" accept="image/*">
                    <el-image v-if="form.cover" :src="form.cover" style="width:80px;height:100px;border-radius:4px" fit="cover" />
                    <el-button v-else size="small" type="primary">上传封面</el-button>
                </el-upload>
                </el-form-item>
            </el-col>
            <el-col :span="24"><el-form-item label="简介"><el-input v-model="form.description" type="textarea" :rows="3" /></el-form-item></el-col>
            </el-row>
        </el-form>
        <template #footer>
            <el-button @click="dialogVisible = false">取消</el-button>
            <el-button type="primary" @click="handleSubmit">确定</el-button>
        </template>
   </el-dialog>
   </div>
</template>

<script setup>
import { getBookList, getAllCategories, updateBook, addBook, deleteBook, uploadFile } from '@/api';
import { ElMessage, ElMessageBox } from 'element-plus';
import { onMounted, reactive, ref } from 'vue';


const keyword = ref('')
const categoryId = ref(null)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const tableData = ref([])
const categories = ref([])

const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const formRef = ref(null)
const form = reactive({ 
  title: '', 
  author: '', 
  isbn: '', 
  publisher: '', 
  category_id: null, 
  price: 0, 
  total_count: 1, 
  stock_count: 1, 
  location: '', 
  cover: '', description: '' 
})

const rules = { 
  title: [{ required: true, message: '请输入书名', trigger: 'blur' }], 
  total_count: [{ required: true, message: '请输入总量', trigger: 'blur' }] 
}

const loadData = async() =>{
    const res = await getBookList({ page: page.value, page_size: pageSize.value, keyword: keyword.value, category_id: categoryId.value || 0 })
    tableData.value = res.list
    console.log(tableData.value)
    total.value = res.total
}

const loadCategories = async ()=> {
    const res = await getAllCategories()
    categories.value = res
}
onMounted(() => { 
    loadCategories(); 
    loadData() 
})


const openDialog = (row) => {
    isEdit.value = !!row
    editId.value = row?.id || null
    Object.assign(form, {
        title: row?.title|| '',
        author: row?.author || '', 
        isbn: row?.isbn || '',
        publisher: row?.publisher || '', 
        category_id: row?.category_id || null,
        price: row?.price || 0, 
        total_count: row?.total_count || 1,
        stock_count: row?.stock_count ?? 1, 
        location: row?.location || '',
        cover: row?.cover || '', 
        description: row?.description || '',
    })
    dialogVisible.value = true
}

const handleUpload = async({ file }) => {
    const res = await uploadFile(file)
    form.cover = res.url 
    ElMessage.success("上传成功")
}

const handleSubmit =  async() => {
    await formRef.value.validate()
    try {
        if (isEdit.value) {
          await updateBook(editId.value, form)
          ElMessage.success("修改成功")
        }else{
          await addBook(form)
          ElMessage.success("添加成功")
        }
    }catch (e) {
    // 错误已在拦截器处理
    } finally {
      dialogVisible.value = false
      loadData()
    }
}

const handleDelete = async(row) => {
  await ElMessageBox.confirm(`确定删除图书「${row.title}」吗？`, '提示', { type: 'warning' })
  await deleteBook(row.id)
  ElMessage.success('删除成功')
  loadData()
}
</script>