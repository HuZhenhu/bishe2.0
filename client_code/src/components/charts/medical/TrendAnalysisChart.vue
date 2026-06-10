<template>
  <BaseChart
    ref="baseChartRef"
    :options="chartOptions"
    :data="formattedData"
    :loading="loading"
    :error="error"
    :theme="theme"
    :auto-resize="autoResize"
    :container-class="containerClass"
    :container-style="containerStyle"
    :width="width"
    :height="height"
    :animation="animation"
    :update-animation="updateAnimation"
    @chart-initialized="handleChartInitialized"
    @chart-disposed="handleChartDisposed"
    @chart-click="handleChartClick"
    @chart-dblclick="handleChartDblclick"
    @chart-mouseover="handleChartMouseover"
    @chart-mouseout="handleChartMouseout"
    @chart-datazoom="handleDataZoom"
    @chart-legendselectchanged="handleLegendSelectChanged"
    @chart-error="handleChartError"
    @chart-resize="handleChartResize"
    @chart-rendered="handleChartRendered"
    @retry="handleRetry"
  >
    <!-- 自定义工具栏插槽 -->
    <template v-if="$slots.toolbar" #toolbar>
      <slot name="toolbar"></slot>
    </template>

    <!-- 自定义图例插槽 -->
    <template v-if="$slots.legend" #legend>
      <slot name="legend"></slot>
    </template>

    <!-- 自定义标题插槽 -->
    <template v-if="$slots.title" #title>
      <slot name="title"></slot>
    </template>

    <!-- 自定义无数据状态 -->
    <template v-if="$slots.empty" #empty>
      <slot name="empty"></slot>
    </template>
  </BaseChart>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import BaseChart from '../base/BaseChart.vue'
import { formatMedicalData, generateTrendChartOptions } from '../utils/chart-utils'
import { registerMedicalTheme, getMetricConfig, getMetricDisplayName, getMetricUnit } from '../themes/medical-theme'
import * as echarts from 'echarts'

// Props定义
const props = defineProps({
  // 数据相关
  data: {
    type: [Array, Object],
    default: () => ({})
  },
  // 指标名称
  metric: {
    type: String,
    default: ''
  },
  // 数据类型
  dataType: {
    type: String,
    default: 'time_series', // time_series, categorical, etc.
    validator: (value) => ['time_series', 'categorical', 'correlation', 'distribution'].includes(value)
  },
  // 时间字段
  timeField: {
    type: String,
    default: 'timestamp'
  },
  // 数值字段
  valueField: {
    type: String,
    default: 'value'
  },
  // 分组字段
  groupField: {
    type: String,
    default: 'category'
  },

  // 图表配置
  title: {
    type: String,
    default: ''
  },
  showNormalRange: {
    type: Boolean,
    default: true
  },
  showAverageLine: {
    type: Boolean,
    default: true
  },
  showForecast: {
    type: Boolean,
    default: false
  },
  showLegend: {
    type: Boolean,
    default: true
  },
  showTooltip: {
    type: Boolean,
    default: true
  },
  showDataZoom: {
    type: Boolean,
    default: false
  },
  smooth: {
    type: Boolean,
    default: true
  },
  areaStyle: {
    type: Boolean,
    default: false
  },

  // 主题相关
  theme: {
    type: [String, Object],
    default: 'medical'
  },
  useMedicalTheme: {
    type: Boolean,
    default: true
  },

  // 基础图表属性
  loading: {
    type: Boolean,
    default: false
  },
  error: {
    type: String,
    default: ''
  },
  autoResize: {
    type: Boolean,
    default: true
  },
  containerClass: {
    type: [String, Array, Object],
    default: ''
  },
  containerStyle: {
    type: [String, Object],
    default: ''
  },
  width: {
    type: [String, Number],
    default: '100%'
  },
  height: {
    type: [String, Number],
    default: '400px'
  },
  animation: {
    type: Boolean,
    default: true
  },
  updateAnimation: {
    type: Boolean,
    default: true
  }
})

// 事件定义
const emit = defineEmits([
  // 基础图表事件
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
  'retry',

  // 趋势分析图特有事件
  'data-point-click',
  'trend-change',
  'anomaly-detected',
  'range-selected',
  'metric-change',

  // 工具栏事件
  'export-chart',
  'print-chart',
  'save-chart',
  'refresh-chart'
])

// 响应式引用
const baseChartRef = ref(null)
const chartInstance = ref(null)
const formattedData = ref({})

// 计算属性
const chartOptions = computed(() => {
  const options = generateTrendChartOptions(formattedData.value, {
    title: props.title || getChartTitle(),
    metric: props.metric,
    showNormalRange: props.showNormalRange,
    showAverageLine: props.showAverageLine,
    showForecast: props.showForecast,
    theme: props.theme
  })

  // 自定义配置
  if (!props.showLegend) {
    options.legend = { show: false }
  }

  if (!props.showTooltip) {
    options.tooltip = { show: false }
  }

  if (props.showDataZoom) {
    options.dataZoom = [
      {
        type: 'inside',
        xAxisIndex: 0,
        start: 0,
        end: 100
      },
      {
        type: 'slider',
        xAxisIndex: 0,
        start: 0,
        end: 100,
        bottom: 10
      }
    ]
  }

  // 系列配置
  if (options.series && options.series.length > 0) {
    options.series.forEach(series => {
      if (series.type === 'line') {
        series.smooth = props.smooth
        if (props.areaStyle) {
          series.areaStyle = {
            opacity: 0.1
          }
        }
      }
    })
  }

  return options
})

// 获取图表标题
function getChartTitle() {
  if (props.metric) {
    return `${getMetricDisplayName(props.metric)}趋势分析`
  }
  return '健康趋势分析'
}

// 格式化数据
function formatData() {
  try {
    formattedData.value = formatMedicalData(props.data, {
      dataType: props.dataType,
      metric: props.metric,
      timeField: props.timeField,
      valueField: props.valueField,
      groupField: props.groupField
    })

    // 检测趋势变化
    detectTrendChanges()
  } catch (error) {
    console.error('趋势分析图数据格式化失败:', error)
    formattedData.value = {
      timeline: [],
      seriesData: [],
      categories: []
    }
  }
}

// 检测趋势变化
function detectTrendChanges() {
  if (!formattedData.value.seriesData || formattedData.value.seriesData.length === 0) {
    return
  }

  const series = formattedData.value.seriesData[0]
  if (!series.data || series.data.length < 2) {
    return
  }

  const values = series.data.map(item => item.value || item)
  const firstHalf = values.slice(0, Math.floor(values.length / 2))
  const secondHalf = values.slice(Math.floor(values.length / 2))

  const avgFirst = firstHalf.reduce((sum, val) => sum + val, 0) / firstHalf.length
  const avgSecond = secondHalf.reduce((sum, val) => sum + val, 0) / secondHalf.length

  const change = ((avgSecond - avgFirst) / avgFirst) * 100

  let trend = '稳定'
  if (change > 10) {
    trend = '上升'
  } else if (change < -10) {
    trend = '下降'
  }

  emit('trend-change', {
    metric: props.metric,
    changePercent: change,
    trend: trend,
    avgFirst: avgFirst,
    avgSecond: avgSecond
  })
}

// 检测异常值
function detectAnomalies() {
  if (!formattedData.value.seriesData || formattedData.value.seriesData.length === 0) {
    return
  }

  const series = formattedData.value.seriesData[0]
  if (!series.data || series.data.length === 0) {
    return
  }

  const metricConfig = getMetricConfig(props.metric)
  if (!metricConfig.normalRange) {
    return
  }

  const { normalRange } = metricConfig
  const anomalies = []

  series.data.forEach((item, index) => {
    const value = item.value || item
    if (value < normalRange.min || value > normalRange.max) {
      anomalies.push({
        index,
        value,
        time: item.time || formattedData.value.timeline[index],
        normalRange,
        severity: value < normalRange.min ? '偏低' : '偏高'
      })
    }
  })

  if (anomalies.length > 0) {
    emit('anomaly-detected', {
      metric: props.metric,
      anomalies: anomalies,
      total: anomalies.length
    })
  }
}

// 事件处理函数
function handleChartInitialized(instance) {
  chartInstance.value = instance
  emit('chart-initialized', instance)

  // 注册医疗主题
  if (props.useMedicalTheme) {
    registerMedicalTheme(echarts)
  }
}

function handleChartDisposed() {
  chartInstance.value = null
  emit('chart-disposed')
}

function handleChartClick(params) {
  emit('chart-click', params)

  // 如果是数据点点击，触发特有事件
  if (params.componentType === 'series') {
    const pointData = formattedData.value.seriesData[params.seriesIndex]?.data[params.dataIndex]
    if (pointData) {
      emit('data-point-click', {
        ...params,
        pointData: pointData,
        metric: props.metric
      })
    }
  }
}

function handleChartDblclick(params) {
  emit('chart-dblclick', params)
}

function handleChartMouseover(params) {
  emit('chart-mouseover', params)
}

function handleChartMouseout(params) {
  emit('chart-mouseout', params)
}

function handleDataZoom(params) {
  emit('chart-datazoom', params)

  // 触发范围选择事件
  if (params.batch && params.batch.length > 0) {
    const zoom = params.batch[0]
    if (zoom.start !== undefined && zoom.end !== undefined) {
      const startIndex = Math.floor((zoom.start / 100) * formattedData.value.timeline.length)
      const endIndex = Math.ceil((zoom.end / 100) * formattedData.value.timeline.length)
      const selectedRange = formattedData.value.timeline.slice(startIndex, endIndex)

      emit('range-selected', {
        startIndex,
        endIndex,
        selectedRange,
        zoom
      })
    }
  }
}

function handleLegendSelectChanged(params) {
  emit('chart-legendselectchanged', params)

  // 触发指标变化事件
  const selectedMetrics = Object.entries(params.selected)
    .filter(([_, selected]) => selected)
    .map(([metric]) => metric)

  emit('metric-change', {
    selected: params.selected,
    selectedMetrics
  })
}

function handleChartError(error) {
  emit('chart-error', error)
}

function handleChartResize(instance) {
  emit('chart-resize', instance)
}

function handleChartRendered(instance) {
  emit('chart-rendered', instance)
}

function handleRetry() {
  emit('retry')
  formatData()
}

// 暴露的方法
function refresh() {
  if (baseChartRef.value) {
    baseChartRef.value.refreshChart()
  }
}

function getChart() {
  return baseChartRef.value?.getChartInstance() || chartInstance.value
}

function exportChart(type = 'png') {
  if (!chartInstance.value) return null

  try {
    const dataURL = chartInstance.value.getDataURL({
      type: type,
      pixelRatio: 2,
      backgroundColor: '#fff'
    })
    emit('export-chart', { type, dataURL })
    return dataURL
  } catch (error) {
    console.error('导出图表失败:', error)
    return null
  }
}

function printChart() {
  const dataURL = exportChart('png')
  if (dataURL) {
    const printWindow = window.open('', '_blank')
    printWindow.document.write(`
      <html>
        <head>
          <title>打印图表 - ${getChartTitle()}</title>
          <style>
            body { margin: 0; padding: 20px; }
            img { max-width: 100%; height: auto; }
          </style>
        </head>
        <body>
          <h2>${getChartTitle()}</h2>
          <p>生成时间: ${new Date().toLocaleString()}</p>
          <img src="${dataURL}" alt="${getChartTitle()}">
          <script>
            window.onload = () => window.print();
          <\/script>
        </body>
      </html>
    `)
    printWindow.document.close()
    emit('print-chart')
  }
}

// 监听数据变化
watch(() => props.data, (newData) => {
  formatData()
}, { deep: true })

watch(() => props.metric, (newMetric, oldMetric) => {
  if (newMetric !== oldMetric) {
    formatData()
    emit('metric-change', {
      oldMetric,
      newMetric
    })
  }
})

// 初始化
onMounted(() => {
  formatData()
  detectAnomalies()
})

onUnmounted(() => {
  chartInstance.value = null
})

// 暴露给父组件的方法
defineExpose({
  refresh,
  getChart,
  exportChart,
  printChart,
  formatData,
  detectAnomalies,
  getFormattedData: () => formattedData.value
})
</script>

<style scoped>
/* 趋势分析图特有样式 */
.trend-analysis-chart {
  position: relative;
}

.trend-analysis-chart ::v-deep(.base-chart) {
  transition: all 0.3s ease;
}

.trend-analysis-chart ::v-deep(.chart-loading) {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

.trend-analysis-chart ::v-deep(.chart-error) {
  background: linear-gradient(135deg, #ffeaea 0%, #ffcccc 100%);
}
</style>