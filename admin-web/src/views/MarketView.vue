<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchSupplies, type SupplyItem } from '@/api/campuslink'

const router = useRouter()
const items = ref<SupplyItem[]>([])
const loading = ref(false)
const total = ref(0)
const search = ref('')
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
    const res = await fetchSupplies(params)
    items.value = res.items
    total.value = res.total
  } catch { /* */ }
  finally { loading.value = false }
}

onMounted(load)

const filtered = () => {
  if (!search.value) return items.value
  const q = search.value.toLowerCase()
  return items.value.filter(i => i.title.toLowerCase().includes(q))
}

function goPublish() { router.push('/publish') }
</script>

<template>
  <div class="page">
    <div class="top-bar">
      <div>
        <h1>🛍️ 商品市场</h1>
        <p>{{ total }} 件在售</p>
      </div>
      <button class="btn-publish" @click="goPublish">+ 发布商品</button>
    </div>

    <!-- Filters -->
    <div class="filters">
      <input class="search-input" v-model="search" placeholder="搜索商品..." />
      <div class="cat-tabs">
        <button
          v-for="cat in categories" :key="cat.value"
          :class="['cat-tab', catFilter === cat.value && 'cat-tab-active']"
          @click="catFilter = cat.value; load()"
        >{{ cat.label }}</button>
      </div>
    </div>

    <!-- Grid -->
    <div class="grid" v-loading="loading">
      <div class="card" v-for="item in filtered()" :key="item.id">
        <div class="card-img" :style="{ background: ['#E11D48','#2563EB','#7C3AED','#F59E0B','#10B981','#EC4899'][Math.floor(Math.random()*6)] }">
          <span class="card-emoji">{{ ['📚','⌨️','💡','📖','🏸','💻'][Math.floor(Math.random()*6)] }}</span>
        </div>
        <div class="card-body">
          <h3>{{ item.title }}</h3>
          <p v-if="item.description">{{ item.description }}</p>
          <div class="card-foot">
            <span class="price">¥{{ item.price }}</span>
            <span class="condition" v-if="item.condition">{{ item.condition }}</span>
          </div>
        </div>
      </div>
      <div v-if="filtered().length === 0 && !loading" class="empty">
        <span style="font-size:48px">📦</span>
        <p>暂无商品</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.page { padding: 32px 40px; }
.top-bar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.top-bar h1 { font-size: 28px; font-weight: 800; color: #2D1B2E; margin: 0; }
.top-bar p { font-size: 14px; color: #8E6B8E; margin: 4px 0 0; }
.btn-publish {
  background: linear-gradient(135deg, #E11D48, #FB7185); color: #FFF;
  border: none; padding: 12px 28px; border-radius: 14px; font-size: 15px;
  font-weight: 700; cursor: pointer; transition: transform 0.15s;
}
.btn-publish:hover { transform: scale(1.05); }

.filters { display: flex; gap: 16px; align-items: center; margin-bottom: 24px; flex-wrap: wrap; }
.search-input {
  width: 260px; padding: 12px 20px; border: 2px solid #FECDD3; border-radius: 14px;
  font-size: 14px; background: #FFF; outline: none;
}
.cat-tabs { display: flex; gap: 8px; flex-wrap: wrap; }
.cat-tab {
  padding: 8px 18px; border-radius: 20px; border: 1px solid #FECDD3;
  background: #FFF; color: #881337; font-size: 13px; cursor: pointer; transition: all 0.15s;
}
.cat-tab-active { background: #E11D48; color: #FFF; border-color: #E11D48; }

.grid {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px;
}
.card {
  background: #FFF; border-radius: 20px; overflow: hidden;
  box-shadow: 0 2px 16px rgba(0,0,0,0.06); cursor: pointer;
  transition: all 0.2s;
}
.card:hover { transform: translateY(-4px); box-shadow: 0 8px 30px rgba(225,29,72,0.15); }
.card-img { height: 160px; display: flex; align-items: center; justify-content: center; }
.card-emoji { font-size: 56px; }
.card-body { padding: 20px; }
.card-body h3 { font-size: 16px; font-weight: 700; color: #2D1B2E; margin: 0 0 6px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.card-body p { font-size: 13px; color: #8E6B8E; margin: 0 0 12px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.card-foot { display: flex; justify-content: space-between; align-items: center; }
.price { font-size: 24px; font-weight: 800; color: #E11D48; }
.condition { font-size: 12px; color: #2563EB; background: #DBEAFE; padding: 4px 10px; border-radius: 8px; }
.empty { grid-column: 1/-1; text-align: center; padding: 80px 0; color: #B8A0B8; }

@media (max-width: 1200px) { .grid { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 768px) { .grid { grid-template-columns: repeat(2, 1fr); } .page { padding: 20px; } }
</style>
