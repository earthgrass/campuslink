<script setup lang="ts">
import { ref } from 'vue'
import { devLogin } from '@/services/api'

const externalId = ref('student-001')
const nickname = ref('测试同学')
const loading = ref(false)
const error = ref('')

async function doLogin() {
  loading.value = true
  error.value = ''
  try {
    const result = await devLogin(externalId.value, nickname.value)
    uni.setStorageSync('campuslink_user', JSON.stringify(result.user))
    uni.showToast({ title: `欢迎, ${result.user.nickname}`, icon: 'success' })
    setTimeout(() => uni.switchTab({ url: '/pages/index/index' }), 800)
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '登录失败'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <view class="page">
    <view class="hero">
      <text class="brand-icon">🎓</text>
      <text class="brand-name">CampusLink</text>
      <text class="brand-slogan">校园二手 · 青春交易</text>
    </view>

    <view class="card">
      <text class="card-title">开发环境登录</text>
      <text class="card-desc">Demo 阶段使用模拟登录，无需微信授权</text>

      <view v-if="error" class="error-box">{{ error }}</view>

      <view class="form-group">
        <text class="label">用户标识</text>
        <input class="input" v-model="externalId" placeholder="例如: student-001" maxlength="64" />
      </view>

      <view class="form-group">
        <text class="label">昵称</text>
        <input class="input" v-model="nickname" placeholder="输入昵称" maxlength="40" />
      </view>

      <button class="btn-primary" :loading="loading" @click="doLogin">
        登录 CampusLink
      </button>

      <view class="demo-hint">
        <text>💡 Demo 账号：小明(卖家): seller-001 / 小红(买家): buyer-001</text>
      </view>
    </view>
  </view>
</template>

<style scoped>
.page {
  min-height: 100vh;
  background: linear-gradient(135deg, #E11D48 0%, #FB7185 50%, #FDA4AF 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80rpx 32rpx;
}
.hero {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 56rpx;
}
.brand-icon { font-size: 96rpx; margin-bottom: 16rpx; }
.brand-name { font-size: 56rpx; font-weight: 800; color: #FFF; letter-spacing: 4rpx; }
.brand-slogan { font-size: 26rpx; color: rgba(255,255,255,0.8); margin-top: 8rpx; }
.card {
  width: 100%;
  background: #FFF;
  border-radius: 32rpx;
  padding: 48rpx 36rpx;
  box-shadow: 0 16rpx 48rpx rgba(225,29,72,0.25);
}
.card-title { font-size: 36rpx; font-weight: 700; color: #881337; }
.card-desc { font-size: 24rpx; color: #9D174D; margin-top: 8rpx; margin-bottom: 32rpx; }
.error-box {
  background: #FEE2E2; color: #DC2626; padding: 20rpx 24rpx;
  border-radius: 16rpx; font-size: 24rpx; margin-bottom: 24rpx;
}
.form-group { margin-bottom: 28rpx; }
.label { font-size: 26rpx; font-weight: 600; color: #4A2040; margin-bottom: 10rpx; display: block; }
.input {
  width: 100%; height: 88rpx; border: 2rpx solid #FECDD3;
  border-radius: 16rpx; padding: 0 24rpx; font-size: 28rpx;
  background: #FFF5F5; box-sizing: border-box;
}
.btn-primary {
  width: 100%; height: 96rpx; background: linear-gradient(135deg, #E11D48, #FB7185);
  color: #FFF; font-size: 32rpx; font-weight: 700; border-radius: 20rpx;
  border: none; display: flex; align-items: center; justify-content: center;
  margin-top: 16rpx;
}
.btn-primary[loading] { opacity: 0.7; }
.demo-hint {
  margin-top: 32rpx; padding: 20rpx; background: #FFF1F2;
  border-radius: 16rpx; text-align: center;
}
.demo-hint text { font-size: 22rpx; color: #9D174D; }
</style>
