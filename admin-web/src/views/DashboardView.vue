<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchSupplies, fetchDemands, type SupplyItem, type DemandItem } from '@/api/campuslink'

const router = useRouter()
const supplies = ref<SupplyItem[]>([])
const demands = ref<DemandItem[]>([])
const supplyTotal = ref(0)
const demandTotal = ref(0)

onMounted(async () => {
  try {
    const [sRes, dRes] = await Promise.all([
      fetchSupplies({ page: '1', page_size: '6' }),
      fetchDemands({ page: '1', page_size: '6' }),
    ])
    supplies.value = sRes.items; supplyTotal.value = sRes.total
    demands.value = dRes.items; demandTotal.value = dRes.total
  } catch { /* silent */ }
})
</script>

<template>
  <div class="page">
    <!-- Hero -->
    <div class="hero">
      <h1>🎓 CampusLink</h1>
      <p>校园二手交易平台 · 发现好物，轻松交易</p>
      <div class="hero-actions">
        <button class="btn-rose" @click="router.push('/market')">🛍️ 逛市场</button>
        <button class="btn-blue" @click="router.push('/demands')">🔍 看求购</button>
        <button class="btn-purple" @click="router.push('/publish')">➕ 发布商品</button>
      </div>
    </div>

    <!-- Stats -->
    <div class="stats-row">
      <div class="stat-card">
        <span class="stat-num">{{ supplyTotal }}</span>
        <span class="stat-label">在售商品</span>
      </div>
      <div class="stat-card">
        <span class="stat-num">{{ demandTotal }}</span>
        <span class="stat-label">求购需求</span>
      </div>
      <div class="stat-card">
        <span class="stat-num">0</span>
        <span class="stat-label">已完成订单</span>
      </div>
    </div>

    <!-- Latest Supplies -->
    <div class="section">
      <div class="section-head">
        <h2>🔥 最新商品</h2>
        <a @click="router.push('/market')">查看全部 →</a>
      </div>
      <div class="card-grid">
        <div class="goods-card" v-for="item in supplies" :key="item.id" @click="router.push('/market')">
          <div class="card-img" :style="{ background: ['#E11D48','#2563EB','#7C3AED','#F59E0B','#10B981','#EC4899'][supplies.indexOf(item) % 6] }">
            <span style="font-size:40px">{{ ['📚','⌨️','💡','📖','🏸','💻'][supplies.indexOf(item) % 6] }}</span>
          </div>
          <div class="card-info">
            <span class="card-title">{{ item.title }}</span>
            <span class="card-price">¥{{ item.price }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Latest Demands -->
    <div class="section">
      <div class="section-head">
        <h2>💬 最新求购</h2>
        <a @click="router.push('/demands')">查看全部 →</a>
      </div>
      <div class="demand-list">
        <div class="demand-item" v-for="d in demands" :key="d.id" @click="router.push('/demands')">
          <span class="d-title">{{ d.title }}</span>
          <span class="d-budget" v-if="d.budget_max">¥{{ d.budget_max }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.page { padding: 0; }
.hero {
  background: linear-gradient(135deg, #E11D48, #FB7185, #FDA4AF);
  padding: 60px 48px; color: #FFF; text-align: center;
}
.hero h1 { font-size: 42px; font-weight: 800; margin: 0 0 8px; }
.hero p { font-size: 18px; opacity: 0.9; margin: 0 0 28px; }
.hero-actions { display: flex; gap: 16px; justify-content: center; flex-wrap: wrap; }
.btn-rose, .btn-blue, .btn-purple {
  padding: 14px 32px; border-radius: 16px; border: none; font-size: 16px;
  font-weight: 700; cursor: pointer; color: #FFF; transition: transform 0.15s;
}
.btn-rose { background: rgba(255,255,255,0.25); backdrop-filter: blur(10px); }
.btn-blue { background: rgba(37,99,235,0.6); }
.btn-purple { background: rgba(124,58,237,0.6); }
.btn-rose:hover, .btn-blue:hover, .btn-purple:hover { transform: scale(1.05); }

.stats-row { display: flex; gap: 20px; padding: 32px 40px; margin-top: -20px; position: relative; z-index: 2; }
.stat-card {
  flex: 1; background: #FFF; border-radius: 20px; padding: 28px;
  text-align: center; box-shadow: 0 4px 24px rgba(0,0,0,0.06);
}
.stat-num { font-size: 40px; font-weight: 800; color: #E11D48; display: block; }
.stat-label { font-size: 14px; color: #8E6B8E; margin-top: 4px; }

.section { padding: 0 40px 40px; }
.section-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.section-head h2 { font-size: 22px; font-weight: 700; color: #2D1B2E; margin: 0; }
.section-head a { color: #E11D48; font-size: 14px; font-weight: 600; cursor: pointer; }

.card-grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 16px; }
.goods-card {
  background: #FFF; border-radius: 16px; overflow: hidden;
  box-shadow: 0 2px 12px rgba(0,0,0,0.05); cursor: pointer;
  transition: transform 0.15s;
}
.goods-card:hover { transform: translateY(-4px); }
.card-img {
  height: 120px; display: flex; align-items: center; justify-content: center;
}
.card-info { padding: 14px 16px; }
.card-title { font-size: 13px; font-weight: 600; color: #2D1B2E; display: block; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.card-price { font-size: 18px; font-weight: 800; color: #E11D48; margin-top: 4px; display: block; }

.demand-list { display: flex; flex-direction: column; gap: 8px; }
.demand-item {
  background: #FFF; border-radius: 14px; padding: 18px 24px;
  display: flex; justify-content: space-between; align-items: center;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04); cursor: pointer;
  transition: background 0.15s;
}
.demand-item:hover { background: #FFF5F5; }
.d-title { font-size: 15px; font-weight: 600; color: #2D1B2E; }
.d-budget { font-size: 16px; font-weight: 700; color: #2563EB; }

@media (max-width: 1200px) { .card-grid { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 768px) { .card-grid { grid-template-columns: repeat(2, 1fr); } .stats-row { padding: 24px 20px; } .section { padding: 0 20px 24px; } }
</style>
