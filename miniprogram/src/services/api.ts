export interface ServiceHealth {
  status: 'up' | 'down'
  detail?: string
}

export interface HealthData {
  status: 'healthy' | 'unhealthy'
  environment: string
  services: Record<string, ServiceHealth>
}

export interface UserSummary {
  id: string
  nickname: string
  avatar_url: string | null
  role: string
  status: string
  verification_status: string
  credit_score: number
  average_rating: string
}

export interface TokenPair {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
  user: UserSummary
}

export interface SupplyImage {
  id: string
  image_url: string
  sort_order: number
}

export interface SupplyItem {
  id: string
  title: string
  description: string | null
  price: number
  condition: string | null
  brand: string | null
  model: string | null
  original_price: number | null
  quantity: number
  status: string
  category_id: string
  campus_id: string | null
  supplier_id: string
  images: SupplyImage[]
  created_at: string
  published_at: string | null
}

export interface DemandItem {
  id: string
  title: string
  description: string | null
  budget_min: number | null
  budget_max: number | null
  transaction_mode: string
  status: string
  category_id: string
  campus_id: string | null
  school_id: string | null
  requester_id: string
  selected_response_id: string | null
  deadline_at: string | null
  created_at: string
  published_at: string | null
  completed_at: string | null
}

export interface ResponseItem {
  id: string
  demand_id: string
  responder_id: string
  supply_id: string | null
  quoted_price: number | null
  description: string | null
  estimated_completion_at: string | null
  status: string
  created_at: string
  selected_at: string | null
}

export interface OrderItem {
  id: string
  order_number: string
  order_type: string
  demand_id: string | null
  supply_id: string | null
  response_id: string | null
  requester_id: string
  provider_id: string
  amount: number
  status: string
  buyer_note: string | null
  seller_note: string | null
  deadline_at: string | null
  completed_at: string | null
  cancelled_at: string | null
  cancel_reason: string | null
  created_at: string
}

interface ApiResponse<T> {
  success: boolean
  data: T
  message: string
  request_id: string
}

interface ListResponse<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

function getToken(): string {
  try {
    return uni.getStorageSync('campuslink_access_token') || ''
  } catch {
    return ''
  }
}

function setToken(token: string): void {
  uni.setStorageSync('campuslink_access_token', token)
}

function clearToken(): void {
  uni.removeStorageSync('campuslink_access_token')
}

async function request<T>(opts: {
  url: string
  method?: 'GET' | 'POST' | 'PATCH' | 'DELETE'
  data?: Record<string, unknown>
  auth?: boolean
}): Promise<T> {
  const { url, method = 'GET', data, auth = true } = opts
  const header: Record<string, string> = { 'Content-Type': 'application/json' }
  if (auth) {
    const token = getToken()
    if (token) header['Authorization'] = `Bearer ${token}`
  }
  const response = await uni.request<ApiResponse<T>>({
    url: `${API_BASE_URL}${url}`,
    method,
    data,
    header,
    timeout: 10000,
  })
  if (response.statusCode !== 200) {
    throw new Error(`请求失败 (${response.statusCode})`)
  }
  const body = response.data as ApiResponse<T>
  if (!body.success) {
    throw new Error(body.message || '请求失败')
  }
  return body.data
}

// ---- Health ----

export async function fetchHealth(): Promise<HealthData> {
  const response = await uni.request<ApiResponse<HealthData>>({
    url: `${API_BASE_URL}/health`,
    method: 'GET',
    timeout: 5000,
  })
  if (response.statusCode !== 200) throw new Error('后端健康检查失败')
  return (response.data as ApiResponse<HealthData>).data
}

// ---- Auth ----

export async function devLogin(externalId: string, nickname: string): Promise<TokenPair> {
  const data = await request<TokenPair>({
    url: '/api/v1/auth/dev-login',
    method: 'POST',
    data: { external_id: externalId, nickname },
    auth: false,
  })
  setToken(data.access_token)
  return data
}

export function logout(): void {
  clearToken()
}

export async function getCurrentUser(): Promise<UserSummary> {
  return request<UserSummary>({ url: '/api/v1/auth/me' })
}

// ---- Supplies ----

export async function fetchSupplies(params: {
  category_id?: string
  campus_id?: string
  page?: number
  page_size?: number
}): Promise<ListResponse<SupplyItem>> {
  const query = new URLSearchParams()
  if (params.category_id) query.set('category_id', params.category_id)
  if (params.campus_id) query.set('campus_id', params.campus_id)
  if (params.page) query.set('page', String(params.page))
  if (params.page_size) query.set('page_size', String(params.page_size))
  return request<ListResponse<SupplyItem>>({ url: `/api/v1/supplies?${query.toString()}` })
}

export async function fetchSupplyDetail(id: string): Promise<SupplyItem> {
  return request<SupplyItem>({ url: `/api/v1/supplies/${id}` })
}

export async function createSupply(data: {
  title: string
  description?: string
  price: number
  condition?: string
  brand?: string
  model?: string
  original_price?: number
  quantity?: number
  category_id: string
  campus_id?: string
  image_urls?: string[]
}): Promise<SupplyItem> {
  return request<SupplyItem>({ url: '/api/v1/supplies', method: 'POST', data: data as unknown as Record<string, unknown> })
}

export async function publishSupply(id: string): Promise<SupplyItem> {
  return request<SupplyItem>({ url: `/api/v1/supplies/${id}/publish`, method: 'POST' })
}

// ---- Demands ----

export async function fetchDemands(params: {
  category_id?: string
  campus_id?: string
  page?: number
  page_size?: number
}): Promise<ListResponse<DemandItem>> {
  const query = new URLSearchParams()
  if (params.category_id) query.set('category_id', params.category_id)
  if (params.campus_id) query.set('campus_id', params.campus_id)
  if (params.page) query.set('page', String(params.page))
  if (params.page_size) query.set('page_size', String(params.page_size))
  return request<ListResponse<DemandItem>>({ url: `/api/v1/demands?${query.toString()}` })
}

export async function fetchDemandDetail(id: string): Promise<DemandItem> {
  return request<DemandItem>({ url: `/api/v1/demands/${id}` })
}

export async function createDemand(data: {
  title: string
  description?: string
  budget_min?: number
  budget_max?: number
  category_id: string
  campus_id?: string
}): Promise<DemandItem> {
  return request<DemandItem>({ url: '/api/v1/demands', method: 'POST', data: data as unknown as Record<string, unknown> })
}

export async function fetchDemandResponses(demandId: string): Promise<{ items: ResponseItem[]; total: number }> {
  return request<{ items: ResponseItem[]; total: number }>({ url: `/api/v1/demands/${demandId}/responses` })
}

export async function createResponse(demandId: string, data: {
  quoted_price?: number
  description?: string
  supply_id?: string
}): Promise<ResponseItem> {
  return request<ResponseItem>({
    url: `/api/v1/demands/${demandId}/responses`,
    method: 'POST',
    data: data as unknown as Record<string, unknown>,
  })
}

export async function selectResponse(responseId: string): Promise<{ order: OrderItem }> {
  return request<{ order: OrderItem }>({ url: `/api/v1/demands/responses/${responseId}/select`, method: 'POST' })
}

// ---- Orders ----

export async function fetchMyOrders(params: {
  page?: number
  page_size?: number
}): Promise<ListResponse<OrderItem>> {
  const query = new URLSearchParams()
  if (params.page) query.set('page', String(params.page))
  if (params.page_size) query.set('page_size', String(params.page_size))
  return request<ListResponse<OrderItem>>({ url: `/api/v1/orders/my?${query.toString()}` })
}

export async function fetchOrderDetail(id: string): Promise<OrderItem> {
  return request<OrderItem>({ url: `/api/v1/orders/${id}` })
}

export async function confirmOrder(id: string): Promise<OrderItem> {
  return request<OrderItem>({ url: `/api/v1/orders/${id}/confirm`, method: 'POST' })
}

export async function completeOrder(id: string): Promise<OrderItem> {
  return request<OrderItem>({ url: `/api/v1/orders/${id}/complete`, method: 'POST' })
}

export async function cancelOrder(id: string, reason?: string): Promise<OrderItem> {
  const query = reason ? `?reason=${encodeURIComponent(reason)}` : ''
  return request<OrderItem>({ url: `/api/v1/orders/${id}/cancel${query}`, method: 'POST' })
}
