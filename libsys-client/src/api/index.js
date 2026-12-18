import request from '@/utils/request'


// ========== 认证 ==========
export const login = (data) => request.post('/auth/login', data)
export const changePassword = (data) => request.post('/auth/change-password', data)
export const getProfile = () => request.get('/auth/profile')

// ========== 分类 ==========
export const getCategoryList = (params) => request.get('/category/list', { params })
export const addCategory = (data) => request.post('/category/add', data)
export const updateCategory = (id, data) => request.put(`/category/update/${id}`, data)
export const deleteCategory = (id) => request.delete(`/category/delete/${id}`)
export const getAllCategories = () => request.get('/category/all')

// ========== 图书 ==========
export const getBookList = (params) => request.get('/book/list', { params })
export const getBookDetail = (id) => request.get(`/book/detail/${id}`)
export const addBook = (data) => request.post('/book/add', data)
export const updateBook = (id, data) => request.put(`/book/update/${id}`, data)
export const deleteBook = (id) => request.delete(`/book/delete/${id}`)

// ========== 读者 ==========
export const getReaderList = (params) => request.get('/reader/list', { params })
export const getAllReaders = () => request.get('/reader/all')
export const addReader = (data) => request.post('/reader/add', data)
export const updateReader = (id, data) => request.put(`/reader/update/${id}`, data)
export const deleteReader = (id) => request.delete(`/reader/delete/${id}`)


// ========== 借阅 ==========
export const getBorrowList = (params) => request.get('/borrow/list', { params })
export const getMyBorrows = (params) => request.get('/borrow/my', { params })
export const lendBook = (data) => request.post('/borrow/lend', data)
export const readerBorrow = (data) => request.post('/borrow/reader-borrow', data)
export const returnBook = (id) => request.post(`/borrow/return/${id}`)
export const renewBook = (id) => request.post(`/borrow/renew/${id}`)

// ========== 统计 ==========
export const getDashboardStats = () => request.get('/dashboard/stats')
export const getCategoryChart = () => request.get('/dashboard/category-chart')
export const getBorrowTrend = () => request.get('/dashboard/borrow-trend')
export const getHotBooks = () => request.get('/dashboard/hot-books')


// ========== 上传 ==========
export const uploadFile = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return request.post('/upload/file', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
}
