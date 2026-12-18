<template>
    <div class="page-container">
        <div class="search-bar">
            <el-input v-model="keyword" placeholder="搜索分类名称" clearable  style="width:240px"  @clear="loadTableData" />
            <el-button  @click="loadTableData" type="primary"><el-icon><Search /></el-icon>搜索</el-button>
            <el-button @click="openDialog(row)" type="success"><el-icon><Plus /></el-icon>新增分类</el-button>
        </div>
        <div class="table-card">
            <el-table  :data="tableData" stripe border style="width:100%">
                <el-table-column prop="id" label="ID" min-width="80" />
                <el-table-column prop="name" label="分类名称" min-width="160" />
                <el-table-column prop="sort" label="排序" min-width="100" />
                <el-table-column prop="remark" label="备注" min-width="200" show-overflow-tooltip />
                <el-table-column  label="操作" min-width="160" fixed="right">
                    <template #default="{ row }">
                        <el-button type="primary" link @click="openDialog(row)">编辑</el-button>
                        <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
                    </template>
                </el-table-column>
            </el-table>
            <div class="pagination-wrap">
                <el-pagination :page-sizes="[10, 20, 30, 40, 50]"  v-model:current-page="page" v-model:page-size="pageSize" :total="total"
                layout="total, sizes, prev, pager, next" @change="loadTableData" />
            </div>
        </div>
        <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑分类' : '新增分类'" width="480px" destroy-on-close>
        <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
            <el-form-item label="名称" prop="name"><el-input v-model="form.name" /></el-form-item>
            <el-form-item label="排序" prop="sort"><el-input-number v-model="form.sort" :min="0" /></el-form-item>
            <el-form-item label="备注"><el-input v-model="form.remark" type="textarea" /></el-form-item>
        </el-form>
        <template #footer>
            <el-button @click="dialogVisible = false">取消</el-button>
            <el-button type="primary" @click="handleSubmit">确定</el-button>
        </template>
        </el-dialog>
    </div>
</template>


<script setup>
import { addCategory, getCategoryList, updateCategory, deleteCategory } from '@/api';
import { ElMessage, ElMessageBox } from 'element-plus';
import { onMounted, reactive, ref } from 'vue';


const keyword = ref('')
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const tableData = ref([])

const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const formRef = ref(null)
const form = reactive({
    name: '', 
    sort: 0, 
    remark: '' 
})

const rules = { 
    name: [{ required: true, message: '请输入分类名称', trigger: 'blur' }] 
}





const loadTableData = async() => {
    const res = await getCategoryList({ page: page.value, page_size: pageSize.value, keyword: keyword.value})
    tableData.value = res.list
    total.value = res.total

}
onMounted(loadTableData)

const openDialog = async(row) => {
    console.log(row, "------")
    isEdit.value = !!row
    editId.value = row?.id || null
    form.name = row?.name || ''
    form.sort = row?.sort || 0
    form.remark = row?.remark || ''
    dialogVisible.value = true  
}

const handleSubmit = async() => {
    await formRef.value.validate()
    try {
       if (isEdit.value) {
        await updateCategory(editId.value, form)
        ElMessage.success('修改成功')
       } else {
        await addCategory(form)
        ElMessage.success('新增成功')
       }
    }catch (e) {
    // 错误已在拦截器处理
    } finally {
        dialogVisible.value = false
       loadTableData()
    }
}

const handleDelete = async(row) => {
    await ElMessageBox.confirm(`确定删除分类「${row.name}」吗？`, '提示', { type: 'warning' })
    await deleteCategory(row.id)
    ElMessage.success('删除成功')
    loadTableData()
}
</script>