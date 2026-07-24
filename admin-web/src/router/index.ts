import { createRouter, createWebHistory } from 'vue-router'
import DashboardView from '@/views/DashboardView.vue'
import LoginView from '@/views/LoginView.vue'
import MarketView from '@/views/MarketView.vue'
import DemandsView from '@/views/DemandsView.vue'
import PublishView from '@/views/PublishView.vue'
import OrdersView from '@/views/OrdersView.vue'

export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'dashboard', component: DashboardView },
    { path: '/login', name: 'login', component: LoginView },
    { path: '/market', name: 'market', component: MarketView },
    { path: '/demands', name: 'demands', component: DemandsView },
    { path: '/publish', name: 'publish', component: PublishView },
    { path: '/orders', name: 'orders', component: OrdersView },
  ],
})

