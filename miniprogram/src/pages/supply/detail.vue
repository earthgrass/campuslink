<script setup lang="ts">
import { ref, onLoad } from 'vue'
import { fetchSupplyDetail, type SupplyItem } from '@/services/api'

const supply = ref<SupplyItem | null>(null)
const loading = ref(true)
const error = ref('')
const mainImage = ref('')

async function load(id: string) {
  try {
    supply.value = await fetchSupplyDetail(id)
    if (supply.value.images?.length) mainImage.value = supply.value.images[0].image_url
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '加载失败'
  } finally {
    loading.value = false
  }
}

onLoad((opts?: Record<string, string>) => {
  if (opts?.id) load(opts.id)
})

function formatPrice(v: number) { return `¥${v.toFixed(0)}` }
function condLabel(c: string | null) {
  const m: Record<string, string> = { NEW: '全新', ALMOST_NEW: '几乎全新', GOOD: '良好', USED: '使用过' }
  return m[c || ''] || c || '未知'
}
</script>

<template>
  <view class="page" v-if="supply">
    <!-- image -->
    <view class="image-box">
      <image class="hero-img" :src="mainImage || 'https://placehold.co/600x400/E11D48/white?text=No+Image'" mode="aspectFill" />
    </view>

    <!-- info -->
    <view class="info-card">
      <view class="price-row">
        <text class="price">{{ formatPrice(supply.price) }}</text>
        <text class="condition">{{ condLabel(supply.condition) }}</text>
      </view>
      <text class="title">{{ supply.title }}</text>

      <view class="meta-row">
        <text class="meta" v-if="supply.brand">{{ supply.brand }} {{ supply.model || '' }}</text>
        <text class="meta" v-if="supply.original_price">原价 ¥{{ supply.original_price }}</text>
        <text class="meta">库存 {{ supply.quantity }}</text>
      </view>

      <view class="desc-box" v-if="supply.description">
        <text class="section-title">商品描述</text>
        <text class="desc">{{ supply.description }}</text>
      </view>

      <!-- supplier hint -->
      <view class="supplier-hint">
        <text>🕐 发布于 {{ supply.published_at ? supply.published_at.slice(0, 10) : '未知' }}</text>
      </view>
    </view>

    <!-- action -->
    <view class="action-bar">
      <button class="btn-outline">联系卖家</button>
      <button class="btn-primary">立即购买</button>
    </view>
  </view>
  <view class="page center" v-else-if="loading">
    <text class="loading-text">加载中...</text>
  </view>
  <view class="page center" v-else>
    <text class="error-text">{{ error || '商品不存在' }}</text>
  </view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; padding-bottom: 140rpx; }
.center { display: flex; align-items: center; justify-content: center; }
.loading-text, .error-text { font-size: 28rpx; color: #9D174D; }
.image-box { width: 100%; height: 600rpx; background: #FECDD3; }
.hero-img { width: 100%; height: 100%; }
.info-card {
  margin: -32rpx 24rpx 0; background: #FFF; border-radius: 32rpx 32rpx 0 0;
  padding: 40rpx 32rpx; position: relative; z-index: 2;
}
.price-row { display: flex; align-items: center; gap: 16rpx; margin-bottom: 12rpx; }
.price { font-size: 52rpx; font-weight: 800; color: #E11D48; }
.condition { font-size: 22rpx; color: #FFF; background: #2563EB; padding: 6rpx 16rpx; border-radius: 8rpx; }
.title { font-size: 34rpx; font-weight: 700; color: #2D1B2E; line-height: 1.4; }
.meta-row { display: flex; gap: 24rpx; margin-top: 16rpx; flex-wrap: wrap; }
.meta { font-size: 24rpx; color: #8E6B8E; background: #FFF5F5; padding: 6rpx 16rpx; border-radius: 8rpx; }
.desc-box { margin-top: 32rpx; }
.section-title { font-size: 28rpx; font-weight: 700; color: #4A2040; margin-bottom: 12rpx; display: block; }
.desc { font-size: 26rpx; color: #5A3E50; line-height: 1.7; }
.supplier-hint { margin-top: 24rpx; padding-top: 20rpx; border-top: 1rpx solid #FEE4E2; }
.supplier-hint text { font-size: 22rpx; color: #B8A0B8; }
.action-bar {
  position: fixed; bottom: 0; left: 0; right: 0; background: #FFF;
  padding: 20rpx 32rpx; padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  display: flex; gap: 20rpx; box-shadow: 0 -4rpx 20rpx rgba(0,0,0,0.06);
}
.btn-outline {
  flex: 1; height: 88rpx; border: 2rpx solid #E11D48; border-radius: 20rpx;
  color: #E11D48; background: #FFF; font-size: 28rpx; font-weight: 600;
}
.btn-primary {
  flex: 1; height: 88rpx; background: linear-gradient(135deg, #E11D48, #FB7185);
  color: #FFF; border-radius: 20rpx; font-size: 28rpx; font-weight: 700; border: none;
}
</style>
