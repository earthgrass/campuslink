<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { fetchSupplies, type SupplyItem } from '@/api/campuslink'

const items = ref<SupplyItem[]>([])
const loading = ref(false)
const error = ref('')
const total = ref(0)

async function load() {
  loading.value = true
  error.value = ''
  try {
    const res = await fetchSupplies({ page: '1', page_size: '50' })
    items.value = res.items
    total.value = res.total
  } catch (e: unknown) {
    error.value = e instanceof Error ? e.message : '加载失败'
  } finally {
    loading.value = false
  }
}

onMounted(load)

const condLabels: Record<string, string> = {
  NEW: '全新', ALMOST_NEW: '几乎全新', GOOD: '良好', USED: '使用过',
}
const statusLabels: Record<string, string> = {
  DRAFT: '草稿', PUBLISHED: '已发布', SOLD: '已售出', OFF_SHELF: '已下架',
}
</script>

<template>
  <section class="page">
    <div class="page-heading">
      <h1>商品管理</h1>
      <p>共 {{ total }} 件商品</p>
    </div>
    <el-alert v-if="error" :title="error" type="error" show-icon :closable="false" />
    <el-table :data="items" v-loading="loading" stripe>
      <el-table-column prop="title" label="标题" min-width="200" />
      <el-table-column label="价格" width="100">
        <template #default="{ row }">¥{{ row.price }}</template>
      </el-table-column>
      <el-table-column label="成色" width="100">
        <template #default="{ row }">{{ condLabels[row.condition] || row.condition || '-' }}</template>
      </el-table-column>
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.status === 'PUBLISHED' ? 'success' : 'info'" size="small">
            {{ statusLabels[row.status] || row.status }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="发布时间" width="180">
        <template #default="{ row }">{{ row.published_at?.slice(0, 10) || row.created_at.slice(0, 10) }}</template>
      </el-table-column>
    </el-table>
    <el-button style="margin-top: 16px" @click="load">刷新</el-button>
  </section>
</template>
