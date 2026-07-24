<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const form = reactive({ externalId: 'seller-001', nickname: '小明' })
const error = ref('')

async function submit() {
  error.value = ''
  try {
    await auth.login(form.externalId, form.nickname)
    router.push('/')
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '登录失败'
  }
}
</script>

<template>
  <div class="page">
    <div class="login-card">
      <div class="logo">🎓</div>
      <h1>登录 CampusLink</h1>
      <p>Demo 阶段使用模拟登录</p>

      <div v-if="error" class="error">{{ error }}</div>

      <div class="field">
        <label>用户标识</label>
        <input v-model="form.externalId" placeholder="seller-001" />
      </div>
      <div class="field">
        <label>昵称</label>
        <input v-model="form.nickname" placeholder="小明" />
      </div>

      <button class="btn-login" :disabled="auth.loading" @click="submit">
        {{ auth.loading ? '登录中...' : '登录' }}
      </button>

      <div class="hint">
        <p>💡 Demo 账号</p>
        <p>卖家: seller-001 / 买家: buyer-001</p>
      </div>

      <div v-if="auth.user" class="user-info">
        <p>已登录: {{ auth.user.nickname }} ({{ auth.user.role }})</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.page { display: flex; align-items: center; justify-content: center; min-height: 100vh; padding: 40px; }
.login-card {
  background: #FFF; border-radius: 32px; padding: 48px 40px; width: 400px;
  box-shadow: 0 8px 40px rgba(225,29,72,0.12); text-align: center;
}
.logo { font-size: 64px; margin-bottom: 12px; }
h1 { font-size: 26px; font-weight: 800; color: #2D1B2E; margin: 0; }
p { font-size: 14px; color: #8E6B8E; margin: 6px 0 28px; }

.error { background: #FEE2E2; color: #DC2626; padding: 12px 16px; border-radius: 12px; font-size: 13px; margin-bottom: 20px; }

.field { text-align: left; margin-bottom: 18px; }
label { display: block; font-size: 14px; font-weight: 700; color: #4A2040; margin-bottom: 6px; }
input {
  width: 100%; padding: 12px 16px; border: 2px solid #FECDD3; border-radius: 12px;
  font-size: 14px; background: #FFF5F5; outline: none; box-sizing: border-box;
}
input:focus { border-color: #E11D48; }

.btn-login {
  width: 100%; padding: 14px; background: linear-gradient(135deg, #E11D48, #FB7185);
  color: #FFF; border: none; border-radius: 16px; font-size: 16px; font-weight: 700;
  cursor: pointer; margin-top: 8px;
}
.btn-login:disabled { opacity: 0.6; }

.hint { margin-top: 24px; padding: 16px; background: #FFF5F5; border-radius: 14px; }
.hint p { margin: 4px 0; font-size: 13px; color: #9D174D; }

.user-info { margin-top: 20px; padding: 12px; background: #D1FAE5; border-radius: 12px; }
.user-info p { margin: 0; font-size: 14px; color: #065F46; font-weight: 600; }
</style>
