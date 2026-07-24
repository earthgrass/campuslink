<script setup lang="ts">
import { ref, onLoad } from 'vue'
import {
  fetchDemandDetail, fetchDemandResponses, createResponse, selectResponse,
  type DemandItem, type ResponseItem,
} from '@/services/api'

const demand = ref<DemandItem | null>(null)
const responses = ref<ResponseItem[]>([])
const loading = ref(true)
const error = ref('')
const showResponseForm = ref(false)
const responseForm = ref({ quoted_price: '', description: '' })

async function load(id: string) {
  try {
    demand.value = await fetchDemandDetail(id)
    const res = await fetchDemandResponses(id)
    responses.value = res.items
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '加载失败'
  } finally {
    loading.value = false
  }
}

onLoad((opts?: Record<string, string>) => {
  if (opts?.id) load(opts.id)
})

async function doResponse() {
  if (!demand.value) return
  try {
    await createResponse(demand.value.id, {
      quoted_price: parseFloat(responseForm.value.quoted_price) || undefined,
      description: responseForm.value.description,
    })
    uni.showToast({ title: '响应成功', icon: 'success' })
    showResponseForm.value = false
    if (demand.value) load(demand.value.id)
  } catch (e: unknown) {
    uni.showToast({ title: e instanceof Error ? e.message : '失败', icon: 'none' })
  }
}

async function doSelect(responseId: string) {
  try {
    await selectResponse(responseId)
    uni.showToast({ title: '已选择,订单已创建', icon: 'success' })
    if (demand.value) load(demand.value.id)
  } catch (e: unknown) {
    uni.showToast({ title: e instanceof Error ? e.message : '失败', icon: 'none' })
  }
}

function formatBudget(d: DemandItem) {
  const p = [d.budget_min, d.budget_max].filter(Boolean)
  return p.length ? `¥${p.join(' - ')}` : '待议'
}

const statusLabels: Record<string, string> = {
  OPEN: '进行中', RESPONDED: '有响应', SELECTED: '已选择',
  COMPLETED: '已完成', CANCELLED: '已取消',
}
</script>

<template>
  <view class="page" v-if="demand">
    <view class="info-card">
      <view class="status-row">
        <text :class="['status', 'status-' + demand.status.toLowerCase()]">
          {{ statusLabels[demand.status] || demand.status }}
        </text>
      </view>
      <text class="title">{{ demand.title }}</text>
      <text class="budget">预算: {{ formatBudget(demand) }}</text>
      <text class="desc" v-if="demand.description">{{ demand.description }}</text>
      <text class="date">发布于 {{ demand.created_at.slice(0, 10) }}</text>
    </view>

    <!-- responses -->
    <view class="section">
      <text class="section-title">响应列表 ({{ responses.length }})</text>
      <view v-if="responses.length === 0" class="empty">暂无响应</view>
      <view class="response-card" v-for="r in responses" :key="r.id">
        <view class="r-head">
          <text class="r-price" v-if="r.quoted_price">¥{{ r.quoted_price }}</text>
          <text :class="['r-status', 'r-' + r.status.toLowerCase()]">{{ r.status }}</text>
        </view>
        <text class="r-desc" v-if="r.description">{{ r.description }}</text>
        <button
          v-if="r.status === 'PENDING' && demand.requester_id !== r.responder_id"
          class="btn-select" @click="doSelect(r.id)"
        >选择此响应</button>
      </view>
    </view>

    <!-- respond button -->
    <view class="action-bar" v-if="demand.status === 'OPEN' || demand.status === 'RESPONDED'">
      <button class="btn-primary" @click="showResponseForm = !showResponseForm">
        {{ showResponseForm ? '取消' : '我要响应' }}
      </button>
    </view>

    <!-- response form -->
    <view class="form-overlay" v-if="showResponseForm">
      <view class="form-card">
        <text class="form-title">响应求购</text>
        <view class="form-group">
          <text class="label">报价 (元)</text>
          <input class="input" v-model="responseForm.quoted_price" type="digit" placeholder="报价" />
        </view>
        <view class="form-group">
          <text class="label">描述</text>
          <textarea class="textarea" v-model="responseForm.description" placeholder="描述你的商品或方案..." />
        </view>
        <button class="btn-submit" @click="doResponse">提交响应</button>
      </view>
    </view>
  </view>

  <view class="page center" v-else-if="loading"><text>加载中...</text></view>
  <view class="page center" v-else><text class="error">{{ error }}</text></view>
</template>

<style scoped>
.page { min-height: 100vh; background: #FFF1F2; padding-bottom: 140rpx; }
.center { display: flex; align-items: center; justify-content: center; padding-top: 100rpx; }
.error { color: #DC2626; font-size: 26rpx; }
.info-card {
  background: #FFF; margin: 24rpx; border-radius: 24rpx; padding: 32rpx;
  box-shadow: 0 4rpx 16rpx rgba(0,0,0,0.04);
}
.status { font-size: 22rpx; padding: 6rpx 16rpx; border-radius: 20rpx; display: inline-block; }
.status-open { background: #DBEAFE; color: #1E40AF; }
.status-responded { background: #FEF3C7; color: #92400E; }
.status-selected { background: #E0E7FF; color: #3730A3; }
.title { font-size: 34rpx; font-weight: 700; color: #2D1B2E; display: block; margin-top: 16rpx; }
.budget { font-size: 32rpx; font-weight: 700; color: #E11D48; display: block; margin-top: 12rpx; }
.desc { font-size: 26rpx; color: #5A3E50; margin-top: 16rpx; line-height: 1.6; }
.date { font-size: 22rpx; color: #B8A0B8; margin-top: 16rpx; display: block; }
.section { margin: 24rpx; }
.section-title { font-size: 28rpx; font-weight: 700; color: #4A2040; }
.empty { text-align: center; padding: 60rpx; color: #B8A0B8; font-size: 26rpx; }
.response-card {
  background: #FFF; border-radius: 20rpx; padding: 24rpx; margin-top: 16rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.03);
}
.r-head { display: flex; justify-content: space-between; align-items: center; }
.r-price { font-size: 30rpx; font-weight: 700; color: #E11D48; }
.r-status { font-size: 22rpx; padding: 4rpx 14rpx; border-radius: 16rpx; }
.r-pending { background: #DBEAFE; color: #1E40AF; }
.r-selected { background: #D1FAE5; color: #065F46; }
.r-desc { font-size: 24rpx; color: #5A3E50; margin-top: 10rpx; }
.btn-select {
  margin-top: 16rpx; height: 64rpx; background: linear-gradient(135deg, #2563EB, #7C3AED);
  color: #FFF; border-radius: 16rpx; font-size: 24rpx; border: none;
}
.action-bar {
  position: fixed; bottom: 0; left: 0; right: 0; background: #FFF;
  padding: 20rpx 32rpx; padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  box-shadow: 0 -4rpx 20rpx rgba(0,0,0,0.06);
}
.btn-primary {
  width: 100%; height: 88rpx; background: linear-gradient(135deg, #2563EB, #7C3AED);
  color: #FFF; font-size: 30rpx; font-weight: 700; border-radius: 20rpx; border: none;
}
.form-overlay {
  position: fixed; inset: 0; background: rgba(0,0,0,0.5);
  display: flex; align-items: flex-end; z-index: 100;
}
.form-card {
  width: 100%; background: #FFF; border-radius: 32rpx 32rpx 0 0;
  padding: 40rpx 32rpx; padding-bottom: calc(40rpx + env(safe-area-inset-bottom));
}
.form-title { font-size: 32rpx; font-weight: 700; color: #881337; margin-bottom: 24rpx; display: block; }
.form-group { margin-bottom: 20rpx; }
.label { font-size: 24rpx; font-weight: 600; color: #4A2040; margin-bottom: 8rpx; display: block; }
.input { width: 100%; height: 80rpx; border: 2rpx solid #FECDD3; border-radius: 14rpx; padding: 0 20rpx; font-size: 26rpx; background: #FFF5F5; box-sizing: border-box; }
.textarea { width: 100%; height: 140rpx; border: 2rpx solid #FECDD3; border-radius: 14rpx; padding: 16rpx; font-size: 26rpx; background: #FFF5F5; box-sizing: border-box; }
.btn-submit {
  width: 100%; height: 84rpx; background: linear-gradient(135deg, #2563EB, #7C3AED);
  color: #FFF; font-size: 28rpx; font-weight: 700; border-radius: 18rpx; border: none; margin-top: 16rpx;
}
</style>
