<script setup lang="ts">
import { ref } from 'vue'
import { createSupply, publishSupply } from '@/services/api'

const loading = ref(false)
const error = ref('')
const success = ref(false)

const form = ref({
  title: '',
  description: '',
  price: '',
  condition: 'GOOD',
  category_id: '',
  quantity: 1,
})

const conditions = [
  { value: 'NEW', label: '全新' },
  { value: 'ALMOST_NEW', label: '几乎全新' },
  { value: 'GOOD', label: '良好' },
  { value: 'USED', label: '使用过' },
]

const categories = [
  { value: 'BOOK', label: '📚 教材' },
  { value: 'STUDY_SUPPLY', label: '✏️ 学习用品' },
  { value: 'SMALL_DIGITAL', label: '📱 小型数码' },
  { value: 'SPORTS_ITEM', label: '⚽ 体育用品' },
  { value: 'DORM_ITEM', label: '🏠 宿舍用品' },
]

async function submit() {
  if (!form.value.title.trim()) return uni.showToast({ title: '请输入标题', icon: 'none' })
  if (!form.value.price || parseFloat(form.value.price) <= 0) return uni.showToast({ title: '请输入有效价格', icon: 'none' })
  if (!form.value.category_id) return uni.showToast({ title: '请选择分类', icon: 'none' })

  loading.value = true
  error.value = ''
  try {
    const cat = categories.find(c => c.value === form.value.category_id)
    // get category UUID from API or use demo mapping
    const supply = await createSupply({
      title: form.value.title,
      description: form.value.description || undefined,
      price: parseFloat(form.value.price),
      condition: form.value.condition,
      category_id: form.value.category_id,
      quantity: form.value.quantity,
    })
    await publishSupply(supply.id)
    success.value = true
    uni.showToast({ title: '发布成功!', icon: 'success' })
    setTimeout(() => uni.switchTab({ url: '/pages/index/index' }), 1000)
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '发布失败'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <view class="page">
    <view class="card" v-if="!success">
      <text class="card-title">发布商品</text>

      <view v-if="error" class="error-box">{{ error }}</view>

      <view class="form-group">
        <text class="label">商品标题 *</text>
        <input class="input" v-model="form.title" placeholder="例如：高等数学第七版" maxlength="100" />
      </view>

      <view class="form-group">
        <text class="label">价格 (元) *</text>
        <input class="input" v-model="form.price" type="digit" placeholder="例如：35" />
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

      <view class="form-group">
        <text class="label">成色</text>
        <view class="chip-row">
          <view
            v-for="c in conditions" :key="c.value"
            :class="['chip', form.condition === c.value && 'chip-active']"
            @click="form.condition = c.value"
          >
            <text>{{ c.label }}</text>
          </view>
        </view>
      </view>

      <view class="form-group">
        <text class="label">描述</text>
        <textarea class="textarea" v-model="form.description" placeholder="描述商品成色、使用情况..." maxlength="500" />
      </view>

      <button class="btn-primary" :loading="loading" @click="submit">立即发布</button>
    </view>

    <view class="card success-card" v-else>
      <text class="success-icon">🎉</text>
      <text class="success-title">发布成功!</text>
      <text class="success-sub">商品已上架，即将跳转到首页</text>
    </view>
  </view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; padding: 24rpx; }
.card {
  background: #FFF; border-radius: 28rpx; padding: 40rpx 32rpx;
  box-shadow: 0 8rpx 32rpx rgba(225,29,72,0.08);
}
.card-title { font-size: 36rpx; font-weight: 700; color: #881337; margin-bottom: 32rpx; display: block; }
.error-box { background: #FEE2E2; color: #DC2626; padding: 16rpx 20rpx; border-radius: 12rpx; font-size: 24rpx; margin-bottom: 20rpx; }
.form-group { margin-bottom: 32rpx; }
.label { font-size: 26rpx; font-weight: 600; color: #4A2040; margin-bottom: 12rpx; display: block; }
.input { width: 100%; height: 84rpx; border: 2rpx solid #FECDD3; border-radius: 16rpx; padding: 0 20rpx; font-size: 28rpx; background: #FFF5F5; box-sizing: border-box; }
.textarea { width: 100%; height: 180rpx; border: 2rpx solid #FECDD3; border-radius: 16rpx; padding: 20rpx; font-size: 26rpx; background: #FFF5F5; box-sizing: border-box; }
.chip-row { display: flex; flex-wrap: wrap; gap: 16rpx; }
.chip {
  padding: 14rpx 28rpx; border-radius: 40rpx; border: 2rpx solid #FECDD3;
  font-size: 24rpx; color: #881337; background: #FFF5F5;
}
.chip-active { background: #E11D48; border-color: #E11D48; color: #FFF; }
.btn-primary {
  width: 100%; height: 92rpx; background: linear-gradient(135deg, #E11D48, #FB7185);
  color: #FFF; font-size: 30rpx; font-weight: 700; border-radius: 20rpx; border: none;
}
.success-card { text-align: center; padding: 80rpx 32rpx; }
.success-icon { font-size: 96rpx; display: block; margin-bottom: 20rpx; }
.success-title { font-size: 40rpx; font-weight: 800; color: #E11D48; }
.success-sub { font-size: 24rpx; color: #9D174D; margin-top: 12rpx; display: block; }
</style>
