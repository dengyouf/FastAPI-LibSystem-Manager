import axios from "axios";

import { ElMessage } from "element-plus";
import router from "@/router";

const request = axios.create({
    baseURL: '/api',
    timeout: 30000
})


// 请求拦截器 - 注入 Token
request.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem('token')
        if (token) {
            config.headers.Authorization = `Bearer ${token}`
        }
        return config
    },
    (error) => Promise.reject(error)
)

// 响应拦截器 - 统一处理返回结果
request.interceptors.response.use(
    (response) => {
        const res = response.data
        if (res.code === 200) {
            console.log("响应拦截器: ", res)
            return res.data
        }
        if (res.code === 401) {
            localStorage.clear()
            router.push("/login")
            ElMessage.error(res.msg || '登录已过期')
            return Promise.reject(new Error(res.msg))
        }
        ElMessage.error(res.msg || '请求失败')
        return Promise.reject(new Error(res.msg))
    },
    (error) => {
        ElMessage.error(error.message || '网络错误')
        return Promise.reject(error)
    }
)

export default request