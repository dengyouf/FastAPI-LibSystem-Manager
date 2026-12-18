import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token')|| '')
  const role = ref(localStorage.getItem('role')|| '')
  const userId = ref(localStorage.getItem('userId')|| '')
  const username = ref(localStorage.getItem('userName')|| '')
  const realName = ref(localStorage.getItem('realName')|| '')

    /** 设置登录信息 */
  function setLogin(data) {
    token.value = data.token
    role.value = data.role
    userId.value = data.userId
    username.value = data.username
    realName.value = data.real_name || data.username
    localStorage.setItem('token', data.token)
    localStorage.setItem('role', data.role)
    localStorage.setItem('userId', data.user_id)
    localStorage.setItem('userName', data.username)
    localStorage.setItem('realName', data.real_name || data.username)
  }

  /** 退出登录 */
  function logout() {
    token.value = ''
    role.value = ''
    userId.value = ''
    username.value = ''
    realName.value = ''
    localStorage.clear()
  }

  /** 是否已登录 */
  const isLoggedIn = () => Boolean(token.value)

  /** 是否管理员 */
  const isAdmin = () => role.value === 'admin'


  return { token, role, userId, username, realName, setLogin, logout, isLoggedIn, isAdmin }
})
