<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchDemands, type DemandItem } from '@/api/campuslink'

const router = useRouter()
const items = ref<DemandItem[]>([])
const loading = ref(false)
const total = ref(0)
const catFilter = ref('')

const categories = [
  { value: '', label: '全部' },
  { value: 'BOOK', label: '📚 教材' },
  { value: 'STUDY_SUPPLY', label: '✏️ 学习' },
  { value: 'SMALL_DIGITAL', label: '📱 数码' },
  { value: 'SPORTS_ITEM', label: '⚽ 体育' },
  { value: 'DORM_ITEM', label: '🏠 宿舍' },
]

async function load() {
  loading.value = true
  try {
    const params: Record<string, string> = { page: '1', page_size: '50' }
    if (catFilter.value) params.category_id = catFilter.value
    const res = await fetchDemands(params)
    items.value = res.items
    total.value = res.total
  } catch { /* */ }
  finally { loading.value = false }
}

onMounted(load)

const statusLabels: Record<string, string> = { OPEN: '进行中', RESPONDED: '有响应', SELECTED: '已选择', COMPLETED: '已完成', CANCELLED: '已取消' }
</script>

<template>
  <div class="page">
    <div class="top-bar">
      <div>
        <h1>🔍 求购广场</h1>
        <p>{{ total }} 条求购</p>
      </div>
      <button class="btn-publish" @click="router.push('/demands')">+ 发布求购</button>
    </div>

    <div class="cat-tabs">
      <button
        v-for="cat in categories" :key="cat.value"
        :class="['cat-tab', catFilter === cat.value && 'cat-tab-active']"
        @click="catFilter = cat.value; load()"
      >{{ cat.label }}</button>
    </div>

    <div class="list" v-loading="loading">
      <div class="card" v-for="d in items" :key="d.id">
        <div class="card-left">
          <span :class="['status', 'status-' + d.status.toLowerCase()]">
            {{ statusLabels[d.status] || d.status }}
          </span>
          <h3>{{ d.title }}</h3>
          <p v-if="d.description">{{ d.description }}</p>
        </div>
        <div class="card-right">
          <span class="budget" v-if="d.budget_max">¥{{ d.budget_max }}</span>
          <span class="budget" v-else>待议</span>
          <span class="date">{{ d.created_at.slice(0, 10) }}</span>
        </div>
      </div>
      <div v-if="items.length === 0 && !loading" class="empty">暂无求购</div>
    </div>
  </div>
</template>

<style scoped>
.page { padding: 32px 40px; }
.top-bar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.top-bar h1 { font-size: 28px; font-weight: 800; color: #2D1B2E; margin: 0; }
.top-bar p { font-size: 14px; color: #8E6B8E; margin: 4px 0 0; }
.btn-publish { background: linear-gradient(135deg, #2563EB, #7C3AED); color: #FFF; border: none; padding: 12px 28px; border-radius: 14px; font-size: 15px; font-weight: 700; cursor: pointer; }
.cat-tabs { display: flex; gap: 8px; margin-bottom: 24px; flex-wrap: wrap; }
.cat-tab { padding: 8px 18px; border-radius: 20px; border: 1px solid #E0E7FF; background: #FFF; color: #3730A3; font-size: 13px; cursor: pointer; }
.cat-tab-active { background: #2563EB; color: #FFF; border-color: #2563EB; }

.list { display: flex; flex-direction: column; gap: 12px; }
.card { background: #FFF; border-radius: 18px; padding: 20px 24px; display: flex; justify-content: space-between; box-shadow: 0 2px 12px rgba(0,0,0,0.04); cursor: pointer; transition: background 0.15s; }
.card:hover { background: #F5F3FF; }
.card-left h3 { font-size: 16px; font-weight: 700; color: #2D1B2E; margin: 8px 0 4px; }
.card-left p { font-size: 13px; color: #8E6B8E; margin: 0; }
.status { font-size: 12px; padding: 4px 12px; border-radius: 12px; }
.status-open { background: #DBEAFE; color: #1E40AF; }
.status-responded { background: #FEF3C7; color: #92400E; }
.status-selected { background: #E0E7FF; color: #3730A3; }
.status-completed { background: #D1FAE5; color: #065F46; }
.card-right { text-align: right; }
.budget { font-size: 22px; font-weight: 800; color: #2563EB; display: block; }
.date { font-size: 12px; color: #B8A0B8; margin-top: 4px; display: block; }

.empty { text-align: center; padding: 80px 0; color: #B8A0B8; font-size: 15px; }
</style>
