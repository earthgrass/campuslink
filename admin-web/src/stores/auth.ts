import { defineStore } from 'pinia'
import { devLogin, getCurrentUser, type UserSummary } from '@/api/campuslink'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null as UserSummary | null,
    loading: false,
  }),
  actions: {
    async login(externalId: string, nickname: string) {
      this.loading = true
      try {
        const tokens = await devLogin(externalId, nickname)
        localStorage.setItem('campuslink_access_token', tokens.access_token)
        localStorage.setItem('campuslink_refresh_token', tokens.refresh_token)
        this.user = tokens.user
      } finally {
        this.loading = false
      }
    },
    async loadCurrentUser() {
      this.user = await getCurrentUser()
    },
    logout() {
      localStorage.removeItem('campuslink_access_token')
      localStorage.removeItem('campuslink_refresh_token')
      this.user = null
    },
  },
})

