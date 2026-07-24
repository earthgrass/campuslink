<script setup lang="ts">
import { useRouter, useRoute } from 'vue-router'
import { computed } from 'vue'

const router = useRouter()
const route = useRoute()

const menuItems = [
  { path: '/', label: '首页', icon: '🏠' },
  { path: '/market', label: '商品市场', icon: '🛍️' },
  { path: '/demands', label: '求购广场', icon: '🔍' },
  { path: '/publish', label: '发布商品', icon: '➕' },
  { path: '/orders', label: '我的订单', icon: '📋' },
  { path: '/login', label: '登录', icon: '👤' },
]
</script>

<template>
  <el-container style="min-height:100vh">
    <el-aside width="200px" style="background:linear-gradient(180deg,#E11D48,#BE123C);color:#FFF">
      <div style="padding:24px 20px;font-size:20px;font-weight:800;border-bottom:1px solid rgba(255,255,255,0.15);cursor:pointer" @click="router.push('/')">
        🎓 CampusLink
      </div>
      <div style="padding:12px 8px;display:flex;flex-direction:column;gap:4px">
        <div
          v-for="m in menuItems" :key="m.path"
          :style="{
            padding:'12px 16px', borderRadius:'12px', cursor:'pointer',
            display:'flex', gap:'12px', alignItems:'center', fontSize:'15px',
            color: route.path === m.path ? '#FFF' : 'rgba(255,255,255,0.7)',
            background: route.path === m.path ? 'rgba(255,255,255,0.2)' : 'transparent',
            fontWeight: route.path === m.path ? '700' : '400'
          }"
          @click="router.push(m.path)"
        >
          <span>{{ m.icon }}</span>
          <span>{{ m.label }}</span>
        </div>
      </div>
    </el-aside>
    <el-main style="background:#FFF1F2;padding:0">
      <RouterView />
    </el-main>
  </el-container>
</template>
