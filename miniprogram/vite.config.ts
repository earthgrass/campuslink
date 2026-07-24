import type { PluginOption } from 'vite'
import { defineConfig } from 'vite'
import uniPackage from '@dcloudio/vite-plugin-uni'

type UniFactory = () => PluginOption[]
const uni = (
  typeof uniPackage === 'function'
    ? uniPackage
    : (uniPackage as unknown as { default: UniFactory }).default
) as UniFactory

export default defineConfig({
  plugins: [uni()],
})

