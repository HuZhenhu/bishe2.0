<template>
  <div ref="chartContainer" :class="['base-chart', containerClass]" :style="containerStyle">
    <div v-if="loading" class="chart-loading">
      <el-icon class="loading-icon"><Loading /></el-icon>
      <span class="loading-text">图表加载中...</span>
    </div>
    <div v-else-if="error" class="chart-error">
      <el-icon class="error-icon"><Warning /></el-icon>
      <span class="error-text">{{ error }}</span>
      <el-button type="text" @click="handleRetry">重试</el-button>
    </div>
    <div v-else ref="chartElement" :style="{ width: '100%', height: '100%' }"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch, nextTick } from 'vue'
import * as echarts from 'echarts'
import { Loading, Warning } from '@element-plus/icons-vue'

// Props定义
const props = defineProps({
  // 图表选项
  options: {
    type: Object,
    default: () => ({})
  },
  // 图表数据
  data: {
    type: [Array, Object],
    default: () => ({})
  },
  // 加载状态
  loading: {
    type: Boolean,
    default: false
  },
  // 错误信息
  error: {
    type: String,
    default: ''
  },
  // 图表主题
  theme: {
    type: [String, Object],
    default: null
  },
  // 是否自动调整大小
  autoResize: {
    type: Boolean,
    default: true
  },
  // 初始化选项
  initOptions: {
    type: Object,
    default: () => ({
      renderer: 'canvas',
      devicePixelRatio: window.devicePixelRatio || 1
    })
  },
  // 容器类名
  containerClass: {
    type: [String, Array, Object],
    default: ''
  },
  // 容器样式
  containerStyle: {
    type: [String, Object],
    default: ''
  },
  // 图表宽度
  width: {
    type: [String, Number],
    default: '100%'
  },
  // 图表高度
  height: {
    type: [String, Number],
    default: '400px'
  },
  // 是否启用动画
  animation: {
    type: Boolean,
    default: true
  },
  // 是否启用数据更新动画
  updateAnimation: {
    type: Boolean,
    default: true
  }
})

// 定义可触发的事件
const emit = defineEmits([
  'chart-initialized',
  'chart-disposed',
  'chart-click',
  'chart-dblclick',
  'chart-mouseover',
  'chart-mouseout',
  'chart-datazoom',
  'chart-legendselectchanged',
  'chart-error',
  'chart-resize',
  'chart-rendered',
  'retry'
])

// 响应式引用
const chartContainer = ref(null)
const chartElement = ref(null)
const chartInstance = ref(null)
const resizeObserver = ref(null)

// 初始化图表
const initChart = () => {
  if (!chartElement.value || chartInstance.value) return

  try {
    // 初始化ECharts实例
    chartInstance.value = echarts.init(
      chartElement.value,
      props.theme,
      props.initOptions
    )

    // 设置图表选项
    updateChartOptions()

    // 绑定事件
    bindChartEvents()

    // 触发初始化事件
    emit('chart-initialized', chartInstance.value)

    // 监听窗口大小变化
    if (props.autoResize) {
      window.addEventListener('resize', handleResize)

      // 使用ResizeObserver监听容器大小变化
      if (typeof ResizeObserver !== 'undefined') {
        resizeObserver.value = new ResizeObserver(handleResize)
        resizeObserver.value.observe(chartContainer.value)
      }
    }

  } catch (err) {
    console.error('图表初始化失败:', err)
    emit('chart-error', err)
  }
}

// 更新图表选项
const updateChartOptions = () => {
  if (!chartInstance.value) return

  try {
    const options = props.options || {}

    // 合并数据到选项
    if (props.data && Object.keys(props.data).length > 0) {
      options.dataset = options.dataset || {}
      options.dataset.source = props.data
    }

    // 设置动画选项
    if (!props.animation) {
      options.animation = false
    }

    // 设置更新动画
    const animationOption = props.updateAnimation ? { animation: true } : { animation: false }

    // 设置选项
    chartInstance.value.setOption(options, animationOption)

    // 触发渲染完成事件
    emit('chart-rendered', chartInstance.value)

  } catch (err) {
    console.error('图表选项更新失败:', err)
    emit('chart-error', err)
  }
}

// 绑定图表事件
const bindChartEvents = () => {
  if (!chartInstance.value) return

  // 通用事件处理
  const eventMap = {
    click: 'chart-click',
    dblclick: 'chart-dblclick',
    mouseover: 'chart-mouseover',
    mouseout: 'chart-mouseout',
    datazoom: 'chart-datazoom',
    legendselectchanged: 'chart-legendselectchanged'
  }

  Object.entries(eventMap).forEach(([eventName, emitName]) => {
    chartInstance.value.on(eventName, (params) => {
      emit(emitName, params)
    })
  })
}

// 处理重试
const handleRetry = () => {
  emit('retry')
}

// 处理窗口大小变化
const handleResize = () => {
  if (!chartInstance.value) return

  try {
    chartInstance.value.resize()
    emit('chart-resize', chartInstance.value)
  } catch (err) {
    console.error('图表调整大小失败:', err)
  }
}

// 销毁图表
const disposeChart = () => {
  if (chartInstance.value) {
    // 移除事件监听
    if (props.autoResize) {
      window.removeEventListener('resize', handleResize)
      if (resizeObserver.value) {
        resizeObserver.value.disconnect()
        resizeObserver.value = null
      }
    }

    // 销毁图表实例
    chartInstance.value.dispose()
    chartInstance.value = null

    // 触发销毁事件
    emit('chart-disposed')
  }
}

// 手动刷新图表
const refreshChart = () => {
  disposeChart()
  nextTick(() => {
    initChart()
  })
}

// 获取图表实例
const getChartInstance = () => chartInstance.value

// 暴露方法给父组件
defineExpose({
  getChartInstance,
  refreshChart,
  disposeChart,
  updateChartOptions
})

// 监听props变化
watch(() => props.options, (newOptions, oldOptions) => {
  if (chartInstance.value) {
    updateChartOptions()
  }
}, { deep: true })

watch(() => props.data, (newData, oldData) => {
  if (chartInstance.value) {
    updateChartOptions()
  }
}, { deep: true })

watch(() => props.loading, (newLoading) => {
  if (!newLoading && chartInstance.value) {
    // 加载完成后刷新图表
    nextTick(() => {
      updateChartOptions()
    })
  }
})

watch(() => props.theme, (newTheme, oldTheme) => {
  if (newTheme !== oldTheme) {
    refreshChart()
  }
})

// 生命周期
onMounted(() => {
  nextTick(() => {
    initChart()
  })
})

onUnmounted(() => {
  disposeChart()
})
</script>

<style scoped>
.base-chart {
  position: relative;
  width: v-bind(width);
  height: v-bind(height);
  overflow: hidden;
}

.chart-loading,
.chart-error {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: rgba(255, 255, 255, 0.8);
  z-index: 10;
}

.chart-loading {
  color: #409eff;
}

.chart-error {
  color: #f56c6c;
}

.loading-icon,
.error-icon {
  font-size: 40px;
  margin-bottom: 10px;
}

.loading-text,
.error-text {
  font-size: 14px;
  margin-bottom: 10px;
}
</style>
