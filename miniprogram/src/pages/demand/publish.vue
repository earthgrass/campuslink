<script setup lang="ts">
import { ref } from 'vue'
import { createDemand } from '@/services/api'

const loading = ref(false)
const error = ref('')
const success = ref(false)

const form = ref({
  title: '',
  description: '',
  budget_min: '',
  budget_max: '',
  category_id: '',
})

const categories = [
  { value: 'BOOK', label: '📚 教材' },
  { value: 'STUDY_SUPPLY', label: '✏️ 学习用品' },
  { value: 'SMALL_DIGITAL', label: '📱 小型数码' },
  { value: 'SPORTS_ITEM', label: '⚽ 体育用品' },
  { value: 'DORM_ITEM', label: '🏠 宿舍用品' },
]

async function submit() {
  if (!form.value.title.trim()) return uni.showToast({ title: '请输入标题', icon: 'none' })
  if (!form.value.category_id) return uni.showToast({ title: '请选择分类', icon: 'none' })

  loading.value = true
  error.value = ''
  try {
    await createDemand({
      title: form.value.title,
      description: form.value.description || undefined,
      budget_min: form.value.budget_min ? parseFloat(form.value.budget_min) : undefined,
      budget_max: form.value.budget_max ? parseFloat(form.value.budget_max) : undefined,
      category_id: form.value.category_id,
    })
    success.value = true
    uni.showToast({ title: '求购发布成功!', icon: 'success' })
    setTimeout(() => uni.switchTab({ url: '/pages/demand/list' }), 1000)
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '发布失败'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <view class="page">
    <view class="hero">
      <text class="hero-title">发布求购</text>
      <text class="hero-sub">告诉同学们你需要什么</text>
    </view>

    <view class="card" v-if="!success">
      <view v-if="error" class="error-box">{{ error }}</view>

      <view class="form-group">
        <text class="label">求购标题 *</text>
        <input class="input" v-model="form.title" placeholder="例如：求购线性代数教材" maxlength="100" />
      </view>

      <view class="form-group">
        <text class="label">分类 *</text>
        <view class="chip-row">
          <view
            v-for="cat in categories" :key="cat.value"
            :class="['chip', form.category_id === cat.value && 'chip-active']"
            @click="form.category_id = cat.value"
          >
            <text>{{ cat.label }}</text>
          </view>
        </view>
      </view>

      <view class="row">
        <view class="form-group flex-1">
          <text class="label">最低预算</text>
          <input class="input" v-model="form.budget_min" type="digit" placeholder="¥ 最低" />
        </view>
        <view class="form-group flex-1">
          <text class="label">最高预算</text>
          <input class="input" v-model="form.budget_max" type="digit" placeholder="¥ 最高" />
        </view>
      </view>

      <view class="form-group">
        <text class="label">描述</text>
        <textarea class="textarea" v-model="form.description" placeholder="描述你想要的具体款式、要求..." maxlength="500" />
      </view>

      <button class="btn-primary" :loading="loading" @click="submit">发布求购</button>
    </view>

    <view class="card success-card" v-else>
      <text class="success-icon">🎯</text>
      <text class="success-title">求购发布成功!</text>
      <text class="success-sub">卖家们很快就会看到你的需求</text>
    </view>
  </view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; }
.hero {
  background: linear-gradient(135deg, #2563EB, #7C3AED);
  padding: 40rpx 32rpx 48rpx; color: #FFF;
}
.hero-title { font-size: 44rpx; font-weight: 800; }
.hero-sub { font-size: 24rpx; opacity: 0.85; display: block; margin-top: 6rpx; }
.card { margin: 24rpx; background: #FFF; border-radius: 28rpx; padding: 36rpx 28rpx; }
.error-box { background: #FEE2E2; color: #DC2626; padding: 16rpx 20rpx; border-radius: 12rpx; font-size: 24rpx; margin-bottom: 20rpx; }
.form-group { margin-bottom: 28rpx; }
.flex-1 { flex: 1; }
.row { display: flex; gap: 20rpx; }
.label { font-size: 26rpx; font-weight: 600; color: #4A2040; margin-bottom: 10rpx; display: block; }
.input { width: 100%; height: 84rpx; border: 2rpx solid #E0E7FF; border-radius: 16rpx; padding: 0 20rpx; font-size: 28rpx; background: #F5F3FF; box-sizing: border-box; }
.textarea { width: 100%; height: 160rpx; border: 2rpx solid #E0E7FF; border-radius: 16rpx; padding: 20rpx; font-size: 26rpx; background: #F5F3FF; box-sizing: border-box; }
.chip-row { display: flex; flex-wrap: wrap; gap: 16rpx; }
.chip { padding: 14rpx 28rpx; border-radius: 40rpx; border: 2rpx solid #E0E7FF; font-size: 24rpx; color: #3730A3; background: #F5F3FF; }
.chip-active { background: #2563EB; border-color: #2563EB; color: #FFF; }
.btn-primary {
  width: 100%; height: 92rpx; background: linear-gradient(135deg, #2563EB, #7C3AED);
  color: #FFF; font-size: 30rpx; font-weight: 700; border-radius: 20rpx; border: none;
}
.success-card { text-align: center; padding: 80rpx 32rpx; }
.success-icon { font-size: 96rpx; display: block; margin-bottom: 20rpx; }
.success-title { font-size: 40rpx; font-weight: 800; color: #2563EB; }
.success-sub { font-size: 24rpx; color: #4338CA; margin-top: 12rpx; display: block; }
</style>
