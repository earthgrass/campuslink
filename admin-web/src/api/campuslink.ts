import { http } from './http'

export interface ServiceHealth { status: 'up' | 'down'; detail?: string }
export interface HealthData {
  status: 'healthy' | 'unhealthy'
  environment: string
  services: Record<string, ServiceHealth>
}
export interface UserSummary {
  id: string
  nickname: string
  role: string
  status: string
  verification_status: string
}
export interface TokenPair {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
  user: UserSummary
}
export interface ApiResponse<T> {
  success: boolean
  data: T
  message: string
  request_id: string
}

export async function getHealth(): Promise<HealthData> {
  const response = await http.get<ApiResponse<HealthData>>('/health')
  return response.data.data
}

export async function devLogin(externalId: string, nickname: string): Promise<TokenPair> {
  const response = await http.post<ApiResponse<TokenPair>>('/api/v1/auth/dev-login', {
    external_id: externalId,
    nickname,
  })
  return response.data.data
}

export async function getCurrentUser(): Promise<UserSummary> {
  const response = await http.get<ApiResponse<UserSummary>>('/api/v1/auth/me')
  return response.data.data
}

// ---- Types ----

export interface SupplyImage { id: string; image_url: string; sort_order: number }
export interface SupplyItem {
  id: string; title: string; description: string | null; price: number
  condition: string | null; brand: string | null; model: string | null
  original_price: number | null; quantity: number; status: string
  category_id: string; campus_id: string | null; supplier_id: string
  images: SupplyImage[]; created_at: string; published_at: string | null
}
export interface DemandItem {
  id: string; title: string; description: string | null
  budget_min: number | null; budget_max: number | null
  transaction_mode: string; status: string; category_id: string
  campus_id: string | null; requester_id: string; created_at: string
}
export interface OrderItem {
  id: string; order_number: string; order_type: string
  demand_id: string | null; supply_id: string | null
  requester_id: string; provider_id: string; amount: number
  status: string; created_at: string
}
export interface ListResponse<T> { items: T[]; total: number; page: number; page_size: number }

// ---- Supplies API ----
export async function fetchSupplies(params?: Record<string, string>): Promise<ListResponse<SupplyItem>> {
  const query = new URLSearchParams(params).toString()
  const response = await http.get<ApiResponse<ListResponse<SupplyItem>>>(`/api/v1/supplies?${query}`)
  return response.data.data
}
export async function createSupply(data: {
  title: string; description?: string; price: number; condition?: string
  brand?: string; model?: string; original_price?: number
  quantity?: number; category_id: string; campus_id?: string
}): Promise<SupplyItem> {
  const response = await http.post<ApiResponse<SupplyItem>>('/api/v1/supplies', data)
  return response.data.data
}
export async function publishSupply(id: string): Promise<SupplyItem> {
  const response = await http.post<ApiResponse<SupplyItem>>(`/api/v1/supplies/${id}/publish`)
  return response.data.data
}
export async function deleteSupply(id: string): Promise<void> {
  await http.delete(`/api/v1/supplies/${id}`)
}

// ---- Demands API ----
export async function fetchDemands(params?: Record<string, string>): Promise<ListResponse<DemandItem>> {
  const query = new URLSearchParams(params).toString()
  const response = await http.get<ApiResponse<ListResponse<DemandItem>>>(`/api/v1/demands?${query}`)
  return response.data.data
}

// ---- Orders API ----
export async function fetchOrders(params?: Record<string, string>): Promise<ListResponse<OrderItem>> {
  const query = new URLSearchParams(params).toString()
  const response = await http.get<ApiResponse<ListResponse<OrderItem>>>(`/api/v1/orders/my?${query}`)
  return response.data.data
}
export async function confirmOrder(id: string): Promise<OrderItem> {
  const response = await http.post<ApiResponse<OrderItem>>(`/api/v1/orders/${id}/confirm`)
  return response.data.data
}
export async function completeOrder(id: string): Promise<OrderItem> {
  const response = await http.post<ApiResponse<OrderItem>>(`/api/v1/orders/${id}/complete`)
  return response.data.data
}
export async function cancelOrder(id: string, reason?: string): Promise<OrderItem> {
  const query = reason ? `?reason=${encodeURIComponent(reason)}` : ''
  const response = await http.post<ApiResponse<OrderItem>>(`/api/v1/orders/${id}/cancel${query}`)
  return response.data.data
}

