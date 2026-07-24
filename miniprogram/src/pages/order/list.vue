<script setup lang="ts">
import { ref, onShow } from 'vue'
import { fetchMyOrders, confirmOrder, completeOrder, cancelOrder, type OrderItem } from '@/services/api'

const orders = ref<OrderItem[]>([])
const loading = ref(true)
const error = ref('')
const activeTab = ref<'all' | 'active' | 'done'>('all')

async function load() {
  loading.value = true
  error.value = ''
  try {
    const res = await fetchMyOrders({ page_size: 50 })
    orders.value = res.items
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '加载失败'
  } finally {
    loading.value = false
  }
}

onShow(load)

const filtered = () => {
  if (activeTab.value === 'all') return orders.value
  if (activeTab.value === 'active') return orders.value.filter(o =>
    ['PENDING_CONFIRMATION', 'CONFIRMED'].includes(o.status)
  )
  return orders.value.filter(o =>
    ['COMPLETED', 'CANCELLED_BY_BUYER', 'CANCELLED_BY_SELLER'].includes(o.status)
  )
}

async function doConfirm(id: string) {
  try { await confirmOrder(id); uni.showToast({ title: '已确认', icon: 'success' }); load() }
  catch (e: unknown) { uni.showToast({ title: e instanceof Error ? e.message : '失败', icon: 'none' }) }
}
async function doComplete(id: string) {
  try { await completeOrder(id); uni.showToast({ title: '已完成', icon: 'success' }); load() }
  catch (e: unknown) { uni.showToast({ title: e instanceof Error ? e.message : '失败', icon: 'none' }) }
}
async function doCancel(id: string) {
  try { await cancelOrder(id); uni.showToast({ title: '已取消', icon: 'success' }); load() }
  catch (e: unknown) { uni.showToast({ title: e instanceof Error ? e.message : '失败', icon: 'none' }) }
}

const statusLabels: Record<string, string> = {
  PENDING_CONFIRMATION: '待确认', CONFIRMED: '已确认',
  COMPLETED: '已完成', CANCELLED_BY_BUYER: '已取消', CANCELLED_BY_SELLER: '已取消',
}
const statusColors: Record<string, string> = {
  PENDING_CONFIRMATION: 's-warning', CONFIRMED: 's-info',
  COMPLETED: 's-success', CANCELLED_BY_BUYER: 's-danger', CANCELLED_BY_SELLER: 's-danger',
}
</script>

<template>
  <view class="page">
    <view class="hero">
      <text class="hero-title">我的订单</text>
    </view>

    <view class="tabs">
      <view
        v-for="tab in [{k:'all',l:'全部'},{k:'active',l:'进行中'},{k:'done',l:'已完成'}]" :key="tab.k"
        :class="['tab', activeTab === tab.k && 'tab-active']"
        @click="activeTab = tab.k as 'all'"
      >
        <text>{{ tab.l }}</text>
      </view>
    </view>

    <view v-if="loading" class="center"><text>加载中...</text></view>
    <view v-else-if="error" class="center"><text class="error">{{ error }}</text></view>

    <view class="list" v-else>
      <view class="card" v-for="o in filtered()" :key="o.id">
        <view class="card-head">
          <text class="order-no">#{{ o.order_number }}</text>
          <text :class="['status', statusColors[o.status] || 's-default']">
            {{ statusLabels[o.status] || o.status }}
          </text>
        </view>
        <text class="amount">¥{{ o.amount }}</text>
        <text class="date">{{ o.created_at.slice(0, 10) }}</text>

        <view class="actions" v-if="o.status === 'PENDING_CONFIRMATION'">
          <button class="btn-sm btn-confirm" @click="doConfirm(o.id)">确认订单</button>
          <button class="btn-sm btn-cancel" @click="doCancel(o.id)">取消</button>
        </view>
        <view class="actions" v-if="o.status === 'CONFIRMED'">
          <button class="btn-sm btn-complete" @click="doComplete(o.id)">确认完成</button>
          <button class="btn-sm btn-cancel" @click="doCancel(o.id)">取消订单</button>
        </view>
      </view>

      <view class="empty" v-if="filtered().length === 0">
        <text class="empty-icon">📋</text>
        <text>暂无订单</text>
      </view>
    </view>
  </view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; }
.hero {
  background: linear-gradient(135deg, #7C3AED, #4F46E5);
  padding: 36rpx 32rpx 28rpx; color: #FFF;
}
.hero-title { font-size: 40rpx; font-weight: 800; }
.tabs { display: flex; background: #FFF; padding: 8rpx 24rpx; gap: 8rpx; }
.tab { flex: 1; text-align: center; padding: 20rpx 0; font-size: 26rpx; color: #8E6B8E; border-bottom: 4rpx solid transparent; }
.tab-active { color: #E11D48; border-bottom-color: #E11D48; font-weight: 700; }
.list { padding: 24rpx; }
.card { background: #FFF; border-radius: 24rpx; padding: 28rpx; margin-bottom: 20rpx; }
.card-head { display: flex; justify-content: space-between; }
.order-no { font-size: 24rpx; color: #B8A0B8; font-family: monospace; }
.status { font-size: 22rpx; padding: 4rpx 14rpx; border-radius: 16rpx; }
.s-warning { background: #FEF3C7; color: #92400E; }
.s-info { background: #DBEAFE; color: #1E40AF; }
.s-success { background: #D1FAE5; color: #065F46; }
.s-danger { background: #FEE2E2; color: #991B1B; }
.s-default { background: #F3F4F6; color: #6B7280; }
.amount { font-size: 40rpx; font-weight: 800; color: #E11D48; margin-top: 12rpx; }
.date { font-size: 22rpx; color: #B8A0B8; margin-top: 6rpx; }
.actions { display: flex; gap: 16rpx; margin-top: 20rpx; }
.btn-sm { flex: 1; height: 64rpx; border-radius: 16rpx; font-size: 24rpx; font-weight: 600; border: none; }
.btn-confirm { background: #DBEAFE; color: #1E40AF; }
.btn-complete { background: #D1FAE5; color: #065F46; }
.btn-cancel { background: #FEE2E2; color: #991B1B; }
.center { display: flex; align-items: center; justify-content: center; padding-top: 100rpx; }
.error { color: #DC2626; font-size: 26rpx; }
.empty { display: flex; flex-direction: column; align-items: center; padding: 120rpx 0; color: #B8A0B8; }
.empty-icon { font-size: 64rpx; margin-bottom: 16rpx; }
</style>
