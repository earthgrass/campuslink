<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { fetchOrders, confirmOrder, completeOrder, cancelOrder, type OrderItem } from '@/api/campuslink'

const items = ref<OrderItem[]>([])
const loading = ref(false)
const total = ref(0)
const tab = ref<'all'|'active'|'done'>('all')

async function load() {
  loading.value = true
  try {
    const res = await fetchOrders({ page: '1', page_size: '50' })
    items.value = res.items; total.value = res.total
  } catch { /* */ }
  finally { loading.value = false }
}

onMounted(load)

const filtered = () => {
  if (tab.value === 'all') return items.value
  if (tab.value === 'active') return items.value.filter(o => ['PENDING_CONFIRMATION','CONFIRMED'].includes(o.status))
  return items.value.filter(o => ['COMPLETED','CANCELLED_BY_BUYER','CANCELLED_BY_SELLER'].includes(o.status))
}

async function doConfirm(id: string) { try { await confirmOrder(id); load() } catch {} }
async function doComplete(id: string) { try { await completeOrder(id); load() } catch {} }
async function doCancel(id: string) { try { await cancelOrder(id); load() } catch {} }

const statusLabels: Record<string, string> = {
  PENDING_CONFIRMATION: '待确认', CONFIRMED: '已确认', COMPLETED: '已完成',
  CANCELLED_BY_BUYER: '买家取消', CANCELLED_BY_SELLER: '卖家取消',
}
</script>

<template>
  <div class="page">
    <h1>📋 我的订单</h1>
    <p class="sub">共 {{ total }} 笔</p>

    <div class="tabs">
      <button v-for="t in [{k:'all',l:'全部'},{k:'active',l:'进行中'},{k:'done',l:'已完成'}]" :key="t.k"
        :class="['tab', tab === t.k && 'tab-active']" @click="tab = t.k as 'all'"
      >{{ t.l }}</button>
    </div>

    <div class="list" v-loading="loading">
      <div class="card" v-for="o in filtered()" :key="o.id">
        <div class="card-top">
          <span class="order-no">#{{ o.order_number }}</span>
          <span :class="['status', 's-'+o.status.toLowerCase().replace(/_/g,'-')]">
            {{ statusLabels[o.status] || o.status }}
          </span>
        </div>
        <div class="card-mid">
          <span class="amount">¥{{ o.amount }}</span>
          <span class="type">{{ o.order_type === 'GOODS_TRADE' ? '商品交易' : '求购交易' }}</span>
        </div>
        <div class="card-date">{{ o.created_at.slice(0, 10) }}</div>
        <div class="actions" v-if="['PENDING_CONFIRMATION','CONFIRMED'].includes(o.status)">
          <button v-if="o.status === 'PENDING_CONFIRMATION'" class="act-btn act-confirm" @click="doConfirm(o.id)">确认</button>
          <button v-if="o.status === 'CONFIRMED'" class="act-btn act-done" @click="doComplete(o.id)">完成</button>
          <button class="act-btn act-cancel" @click="doCancel(o.id)">取消</button>
        </div>
      </div>
      <div v-if="filtered().length === 0 && !loading" class="empty">暂无订单</div>
    </div>
  </div>
</template>

<style scoped>
.page { padding: 32px 40px; max-width: 800px; }
h1 { font-size: 28px; font-weight: 800; color: #2D1B2E; margin: 0; }
.sub { font-size: 14px; color: #8E6B8E; margin: 4px 0 20px; }

.tabs { display: flex; gap: 8px; margin-bottom: 24px; }
.tab { padding: 10px 24px; border-radius: 16px; border: none; font-size: 14px; font-weight: 600; cursor: pointer; background: #FFF; color: #8E6B8E; }
.tab-active { background: #E11D48; color: #FFF; }

.list { display: flex; flex-direction: column; gap: 12px; }
.card { background: #FFF; border-radius: 18px; padding: 20px 24px; box-shadow: 0 2px 12px rgba(0,0,0,0.04); }
.card-top { display: flex; justify-content: space-between; align-items: center; }
.order-no { font-size: 13px; color: #B8A0B8; font-family: monospace; }
.status { font-size: 12px; padding: 4px 12px; border-radius: 12px; font-weight: 600; }
.s-pending-confirmation { background: #FEF3C7; color: #92400E; }
.s-confirmed { background: #DBEAFE; color: #1E40AF; }
.s-completed { background: #D1FAE5; color: #065F46; }
.s-cancelled-by-buyer, .s-cancelled-by-seller { background: #FEE2E2; color: #991B1B; }
.card-mid { margin: 12px 0; display: flex; gap: 16px; align-items: center; }
.amount { font-size: 28px; font-weight: 800; color: #E11D48; }
.type { font-size: 13px; color: #8E6B8E; background: #FFF5F5; padding: 4px 12px; border-radius: 8px; }
.card-date { font-size: 12px; color: #B8A0B8; }

.actions { display: flex; gap: 10px; margin-top: 14px; }
.act-btn { padding: 8px 20px; border-radius: 12px; border: none; font-size: 13px; font-weight: 600; cursor: pointer; }
.act-confirm { background: #DBEAFE; color: #1E40AF; }
.act-done { background: #D1FAE5; color: #065F46; }
.act-cancel { background: #FEE2E2; color: #991B1B; }

.empty { text-align: center; padding: 80px 0; color: #B8A0B8; }
</style>
