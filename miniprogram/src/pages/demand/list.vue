<script setup lang="ts">
import { ref, onShow } from 'vue'
import { fetchDemands, type DemandItem } from '@/services/api'

const demands = ref<DemandItem[]>([])
const loading = ref(true)
const error = ref('')

async function load() {
  loading.value = true
  error.value = ''
  try {
    const res = await fetchDemands({ page_size: 50 })
    demands.value = res.items
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '加载失败'
  } finally {
    loading.value = false
  }
}

onShow(load)

function goDetail(id: string) {
  uni.navigateTo({ url: `/pages/demand/detail?id=${id}` })
}
function goPublish() {
  uni.navigateTo({ url: '/pages/demand/publish' })
}

function formatBudget(item: DemandItem) {
  const p = [item.budget_min, item.budget_max].filter(Boolean)
  return p.length ? `¥${p.join(' - ')}` : '待议'
}

const statusLabels: Record<string, string> = {
  OPEN: '进行中', RESPONDED: '有响应', SELECTED: '已选择',
  COMPLETED: '已完成', CANCELLED: '已取消',
}
</script>

<template>
  <view class="page">
    <view class="header">
      <text class="header-title">求购广场</text>
      <text class="header-sub">同学正在找什么？</text>
      <button class="publish-btn" @click="goPublish">+ 发布求购</button>
    </view>

    <view v-if="loading" class="center"><text>加载中...</text></view>
    <view v-else-if="error" class="center"><text class="error">{{ error }}</text></view>

    <view class="list" v-else>
      <view class="card" v-for="item in demands" :key="item.id" @click="goDetail(item.id)">
        <view class="card-head">
          <text class="card-title">{{ item.title }}</text>
          <text :class="['status', 'status-' + item.status.toLowerCase()]">
            {{ statusLabels[item.status] || item.status }}
          </text>
        </view>
        <text class="card-desc" v-if="item.description">{{ item.description }}</text>
        <view class="card-foot">
          <text class="budget">{{ formatBudget(item) }}</text>
          <text class="date">{{ item.created_at.slice(0, 10) }}</text>
        </view>
      </view>

      <view class="empty" v-if="demands.length === 0">
        <text class="empty-icon">🔍</text>
        <text>暂无求购</text>
      </view>
    </view>
  </view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; }
.header {
  background: linear-gradient(135deg, #2563EB, #7C3AED);
  padding: 40rpx 32rpx 48rpx; color: #FFF;
}
.header-title { font-size: 44rpx; font-weight: 800; }
.header-sub { font-size: 24rpx; opacity: 0.85; display: block; margin-top: 6rpx; }
.publish-btn {
  margin-top: 24rpx; width: 200rpx; height: 64rpx; background: rgba(255,255,255,0.2);
  color: #FFF; border-radius: 32rpx; font-size: 24rpx; font-weight: 600;
  border: 2rpx solid rgba(255,255,255,0.4); line-height: 64rpx;
}
.list { padding: 24rpx; }
.card {
  background: #FFF; border-radius: 24rpx; padding: 28rpx 28rpx 24rpx;
  margin-bottom: 20rpx; box-shadow: 0 4rpx 16rpx rgba(0,0,0,0.04);
}
.card-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 16rpx; }
.card-title { font-size: 30rpx; font-weight: 700; color: #2D1B2E; flex: 1; }
.status { font-size: 22rpx; padding: 6rpx 16rpx; border-radius: 20rpx; flex-shrink: 0; }
.status-open { background: #DBEAFE; color: #1E40AF; }
.status-responded { background: #FEF3C7; color: #92400E; }
.status-selected { background: #E0E7FF; color: #3730A3; }
.status-completed { background: #D1FAE5; color: #065F46; }
.status-cancelled { background: #FEE2E2; color: #991B1B; }
.card-desc { font-size: 24rpx; color: #8E6B8E; margin-top: 12rpx; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.card-foot { display: flex; justify-content: space-between; margin-top: 16rpx; padding-top: 16rpx; border-top: 1rpx solid #FEE4E2; }
.budget { font-size: 28rpx; font-weight: 700; color: #E11D48; }
.date { font-size: 22rpx; color: #B8A0B8; }
.center { display: flex; align-items: center; justify-content: center; padding-top: 100rpx; }
.error { color: #DC2626; font-size: 26rpx; }
.empty { display: flex; flex-direction: column; align-items: center; padding: 120rpx 0; color: #B8A0B8; font-size: 26rpx; }
.empty-icon { font-size: 64rpx; margin-bottom: 16rpx; }
</style>
