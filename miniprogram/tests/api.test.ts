import { describe, expect, it } from 'vitest'
import { unwrapResponse } from '../src/services/api'

describe('小程序 API 响应处理', () => {
  it('returns data from a successful unified response', () => {
    expect(
      unwrapResponse({ success: true, data: { status: 'ok' }, message: 'ok', request_id: '1' }),
    ).toEqual({ status: 'ok' })
  })

  it('throws the server message for a failed response', () => {
    expect(() =>
      unwrapResponse({ success: false, data: null, message: '请求失败', request_id: '2' }),
    ).toThrow('请求失败')
  })
})

