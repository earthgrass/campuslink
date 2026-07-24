import { beforeEach, describe, expect, it, vi } from 'vitest'
import { http } from '../src/api/http'
import { getHealth } from '../src/api/campuslink'

vi.mock('../src/api/http', () => ({
  http: { get: vi.fn(), post: vi.fn() },
}))

describe('CampusLink API client', () => {
  beforeEach(() => vi.clearAllMocks())

  it('returns health payload from the unified response', async () => {
    vi.mocked(http.get).mockResolvedValue({
      data: {
        success: true,
        message: 'ok',
        request_id: 'request-1',
        data: { status: 'healthy', environment: 'test', services: {} },
      },
    })
    await expect(getHealth()).resolves.toEqual({
      status: 'healthy',
      environment: 'test',
      services: {},
    })
  })
})

