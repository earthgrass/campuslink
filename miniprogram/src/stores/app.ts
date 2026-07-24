import { defineStore } from 'pinia'
import { fetchHealth, type HealthData } from '@/services/api'

export const useAppStore = defineStore('app', {
  state: () => ({
    health: null as HealthData | null,
    loading: false,
    error: '',
  }),
  actions: {
    async checkHealth() {
      this.loading = true
      this.error = ''
      try {
        this.health = await fetchHealth()
      } catch (reason) {
        this.error = reason instanceof Error ? reason.message : '无法连接后端'
      } finally {
        this.loading = false
      }
    },
  },
})

