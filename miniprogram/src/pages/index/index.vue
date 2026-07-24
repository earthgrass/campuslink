<script setup lang="ts">
import { ref, computed, onShow } from 'vue'
import { onPullDownRefresh } from '@dcloudio/uni-app'
import { fetchSupplies, type SupplyItem } from '@/services/api'

const supplies = ref<SupplyItem[]>([])
const loading = ref(true)
const error = ref('')

async function load() {
  loading.value = true
  error.value = ''
  try {
    const res = await fetchSupplies({ page_size: 50 })
    supplies.value = res.items
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '无法连接后端'
  } finally {
    loading.value = false
  }
}

onShow(load)
onPullDownRefresh(async () => {
  await load()
  uni.stopPullDownRefresh()
})

function goDetail(id: string) {
  uni.navigateTo({ url: `/pages/supply/detail?id=${id}` })
}
function goPublish() {
  uni.navigateTo({ url: '/pages/supply/publish' })
}
function goDemandPublish() {
  uni.navigateTo({ url: '/pages/demand/publish' })
}

const categories = [
  { label: '教材', icon: '📚', code: 'BOOK' },
  { label: '学习', icon: '✏️', code: 'STUDY_SUPPLY' },
  { label: '数码', icon: '📱', code: 'SMALL_DIGITAL' },
  { label: '体育', icon: '⚽', code: 'SPORTS_ITEM' },
  { label: '宿舍', icon: '🏠', code: 'DORM_ITEM' },
]

function formatPrice(v: number) { return `¥${v.toFixed(0)}` }
</script>

<template>
  <view class="page">
    <!-- hero banner -->
    <view class="hero">
      <view class="hero-top">
        <text class="brand">CampusLink</text>
        <text class="slogan">校园二手 · 发现好物</text>
      </view>
      <!-- quick actions -->
      <view class="quick-actions">
        <view class="quick-btn sell-btn" @click="goPublish">
          <text class="qb-icon">📦</text>
          <text class="qb-label">我要卖</text>
        </view>
        <view class="quick-btn buy-btn" @click="goDemandPublish">
          <text class="qb-icon">🔍</text>
          <text class="qb-label">我要买</text>
        </view>
      </view>
    </view>

    <!-- categories -->
    <view class="cat-row">
      <view
        v-for="cat in categories" :key="cat.code"
        class="cat-chip"
      >
        <text class="cat-icon">{{ cat.icon }}</text>
        <text class="cat-label">{{ cat.label }}</text>
      </view>
    </view>

    <!-- section title -->
    <view class="section-head">
      <text class="section-title">🔥 最新发布</text>
      <text class="section-count" v-if="!loading">{{ supplies.length }} 件商品</text>
    </view>

    <!-- error -->
    <view class="error-box" v-if="error">
      <text>{{ error }}</text>
      <button class="retry-btn" @click="load">重试</button>
    </view>

    <!-- supply cards -->
    <view class="grid" v-if="!loading && !error">
      <view class="card" v-for="item in supplies" :key="item.id" @click="goDetail(item.id)">
        <image
          class="card-img"
          :src="item.images?.[0]?.image_url || 'https://placehold.co/400x300/E11D48/white?text=No+Image'"
          mode="aspectFill"
        />
        <view class="card-body">
          <text class="card-title">{{ item.title }}</text>
          <text class="card-desc" v-if="item.description">{{ item.description }}</text>
          <view class="card-foot">
            <text class="card-price">{{ formatPrice(item.price) }}</text>
            <text class="card-meta" v-if="item.condition">
              {{ { NEW:'全新', ALMOST_NEW:'几乎全新', GOOD:'良好', USED:'使用过' }[item.condition] || item.condition }}
            </text>
          </view>
        </view>
      </view>

      <view class="empty" v-if="supplies.length === 0">
        <text class="empty-icon">📦</text>
        <text>还没有商品，快去发布吧！</text>
      </view>
    </view>

    <!-- loading -->
    <view class="loading-box" v-if="loading">
      <text>加载中...</text>
    </view>
  </view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; padding-bottom: env(safe-area-inset-bottom); }

/* hero */
.hero {
  background: linear-gradient(135deg, #E11D48 0%, #FB7185 40%, #FDA4AF 100%);
  padding: 48rpx 32rpx 40rpx;
}
.brand { font-size: 48rpx; font-weight: 800; color: #FFF; letter-spacing: 4rpx; }
.slogan { font-size: 24rpx; color: rgba(255,255,255,0.8); display: block; margin-top: 4rpx; }

/* quick actions */
.quick-actions { display: flex; gap: 20rpx; margin-top: 32rpx; }
.quick-btn {
  flex: 1; height: 128rpx; border-radius: 24rpx;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  backdrop-filter: blur(10px);
}
.sell-btn { background: rgba(255,255,255,0.25); border: 2rpx solid rgba(255,255,255,0.4); }
.buy-btn { background: rgba(255,255,255,0.25); border: 2rpx solid rgba(255,255,255,0.4); }
.qb-icon { font-size: 44rpx; }
.qb-label { font-size: 24rpx; color: #FFF; font-weight: 700; margin-top: 4rpx; }

/* categories */
.cat-row {
  display: flex; gap: 12rpx; padding: 24rpx 28rpx; background: #FFF;
  margin: -16rpx 20rpx 0; border-radius: 24rpx; position: relative; z-index: 2;
  box-shadow: 0 8rpx 24rpx rgba(225,29,72,0.1); overflow-x: auto;
}
.cat-chip {
  display: flex; flex-direction: column; align-items: center;
  padding: 16rpx 20rpx; flex-shrink: 0;
}
.cat-icon { font-size: 40rpx; }
.cat-label { font-size: 20rpx; color: #881337; margin-top: 4rpx; font-weight: 600; }

/* section */
.section-head { display: flex; justify-content: space-between; align-items: center; padding: 32rpx 28rpx 8rpx; }
.section-title { font-size: 32rpx; font-weight: 800; color: #881337; }
.section-count { font-size: 22rpx; color: #B8A0B8; }

/* grid */
.grid { padding: 0 20rpx 40rpx; }
.card {
  background: #FFF; border-radius: 24rpx; overflow: hidden;
  margin-bottom: 20rpx; box-shadow: 0 4rpx 20rpx rgba(225,29,72,0.06);
}
.card-img { width: 100%; height: 380rpx; background: #FECDD3; }
.card-body { padding: 24rpx 24rpx 20rpx; }
.card-title { font-size: 30rpx; font-weight: 700; color: #2D1B2E; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card-desc { font-size: 24rpx; color: #8E6B8E; margin-top: 8rpx; display: -webkit-box; -webkit-line-clamp: 1; -webkit-box-orient: vertical; overflow: hidden; }
.card-foot { display: flex; justify-content: space-between; align-items: center; margin-top: 16rpx; }
.card-price { font-size: 36rpx; font-weight: 800; color: #E11D48; }
.card-meta { font-size: 22rpx; color: #2563EB; background: #DBEAFE; padding: 4rpx 14rpx; border-radius: 8rpx; }

/* states */
.error-box { margin: 48rpx 28rpx; padding: 36rpx; background: #FFF; border-radius: 24rpx; text-align: center; font-size: 26rpx; color: #DC2626; }
.retry-btn { margin-top: 20rpx; height: 72rpx; background: #E11D48; color: #FFF; border-radius: 16rpx; font-size: 26rpx; border: none; }
.loading-box { padding: 100rpx 0; text-align: center; color: #B8A0B8; font-size: 26rpx; }
.empty { display: flex; flex-direction: column; align-items: center; padding: 80rpx 0; color: #B8A0B8; }
.empty-icon { font-size: 72rpx; margin-bottom: 16rpx; }
</style>
