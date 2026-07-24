<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { createSupply, publishSupply } from '@/api/campuslink'

const router = useRouter()
const loading = ref(false)
const success = ref(false)

const form = reactive({
  title: '', description: '', price: '', condition: 'GOOD',
  category_id: '', brand: '', quantity: 1,
})

const categories = [
  { value: 'BOOK', label: '📚 教材' },
  { value: 'STUDY_SUPPLY', label: '✏️ 学习用品' },
  { value: 'SMALL_DIGITAL', label: '📱 小型数码' },
  { value: 'SPORTS_ITEM', label: '⚽ 体育用品' },
  { value: 'DORM_ITEM', label: '🏠 宿舍用品' },
]

const conditions = [
  { value: 'NEW', label: '全新' }, { value: 'ALMOST_NEW', label: '几乎全新' },
  { value: 'GOOD', label: '良好' }, { value: 'USED', label: '使用过' },
]

async function submit() {
  if (!form.title || !form.price || !form.category_id) return
  loading.value = true
  try {
    const supply = await createSupply({
      title: form.title, description: form.description,
      price: parseFloat(form.price), condition: form.condition,
      category_id: form.category_id, brand: form.brand, quantity: form.quantity,
    })
    await publishSupply(supply.id)
    success.value = true
  } catch { /* */ }
  finally { loading.value = false }
}
</script>

<template>
  <div class="page">
    <h1>➕ 发布商品</h1>
    <p class="sub">填写商品信息，快速上架</p>

    <div class="form-card" v-if="!success">
      <div class="row">
        <div class="field flex-1">
          <label>商品标题 *</label>
          <input v-model="form.title" placeholder="例如：高等数学第七版" maxlength="100" />
        </div>
        <div class="field" style="width:160px">
          <label>价格 (元) *</label>
          <input v-model="form.price" type="number" placeholder="35" />
        </div>
      </div>

      <div class="field">
        <label>分类 *</label>
        <div class="chips">
          <span v-for="c in categories" :key="c.value"
            :class="['chip', form.category_id === c.value && 'chip-active']"
            @click="form.category_id = c.value"
          >{{ c.label }}</span>
        </div>
      </div>

      <div class="field">
        <label>成色</label>
        <div class="chips">
          <span v-for="c in conditions" :key="c.value"
            :class="['chip', form.condition === c.value && 'chip-active']"
            @click="form.condition = c.value"
          >{{ c.label }}</span>
        </div>
      </div>

      <div class="field">
        <label>品牌</label>
        <input v-model="form.brand" placeholder="选填" />
      </div>

      <div class="field">
        <label>描述</label>
        <textarea v-model="form.description" rows="4" placeholder="描述商品成色、使用情况..." maxlength="500"></textarea>
      </div>

      <button class="btn-submit" :disabled="loading" @click="submit">
        {{ loading ? '发布中...' : '立即发布' }}
      </button>
    </div>

    <div class="form-card success" v-else>
      <span style="font-size:64px">🎉</span>
      <h2>发布成功！</h2>
      <p>商品已上架到市场</p>
      <button class="btn-submit" @click="router.push('/market')">去市场看看</button>
    </div>
  </div>
</template>

<style scoped>
.page { padding: 32px 40px; max-width: 700px; }
h1 { font-size: 28px; font-weight: 800; color: #2D1B2E; margin: 0; }
.sub { font-size: 14px; color: #8E6B8E; margin: 4px 0 28px; }

.form-card { background: #FFF; border-radius: 24px; padding: 36px; box-shadow: 0 2px 20px rgba(0,0,0,0.05); }
.row { display: flex; gap: 20px; }
.field { margin-bottom: 24px; }
.flex-1 { flex: 1; }
label { display: block; font-size: 14px; font-weight: 700; color: #4A2040; margin-bottom: 8px; }
input, textarea {
  width: 100%; padding: 12px 16px; border: 2px solid #FECDD3; border-radius: 12px;
  font-size: 14px; background: #FFF5F5; outline: none; box-sizing: border-box;
  font-family: inherit;
}
input:focus, textarea:focus { border-color: #E11D48; }

.chips { display: flex; gap: 10px; flex-wrap: wrap; }
.chip {
  padding: 10px 22px; border-radius: 24px; border: 2px solid #FECDD3;
  font-size: 14px; color: #881337; cursor: pointer; background: #FFF5F5; transition: all 0.15s;
}
.chip-active { background: #E11D48; color: #FFF; border-color: #E11D48; }
.chip:hover:not(.chip-active) { border-color: #E11D48; }

.btn-submit {
  width: 100%; padding: 14px; background: linear-gradient(135deg, #E11D48, #FB7185);
  color: #FFF; border: none; border-radius: 16px; font-size: 16px; font-weight: 700;
  cursor: pointer; transition: transform 0.15s; margin-top: 8px;
}
.btn-submit:hover { transform: scale(1.02); }
.btn-submit:disabled { opacity: 0.6; }

.success { text-align: center; padding: 60px 36px; }
.success h2 { color: #E11D48; margin: 16px 0 8px; }
.success p { color: #8E6B8E; margin: 0 0 24px; }
</style>
