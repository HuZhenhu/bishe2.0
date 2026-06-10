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
import { formatMedicalData, generateBoxplotOptions, calculateStatistics, detectOutliers } from '../utils/chart-utils'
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
    default: 'categorical', // categorical, time_series_groups
    validator: (value) => ['categorical', 'time_series_groups', 'distribution'].includes(value)
  },
  // 分组字段
  groupField: {
    type: String,
    default: 'category'
  },
  // 数值字段
  valueField: {
    type: String,
    default: 'value'
  },
  // 是否显示异常值
  showOutliers: {
    type: Boolean,
    default: true
  },
  // 异常值检测阈值
  outlierThreshold: {
    type: Number,
    default: 1.5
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
  showStatistics: {
    type: Boolean,
    default: true
  },
  showLegend: {
    type: Boolean,
    default: true
  },
  showTooltip: {
    type: Boolean,
    default: true
  },
  horizontal: {
    type: Boolean,
    default: false
  },
  // 箱线图样式
  boxWidth: {
    type: [String, Array],
    default: '50%'
  },
  itemStyle: {
    type: Object,
    default: () => ({
      color: '#2E93FF',
      borderColor: '#1A73E8',
      borderWidth: 2
    })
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

  // 箱线图特有事件
  'outlier-detected',
  'statistics-calculated',
  'group-comparison',
  'box-click',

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
const statistics = ref({})
const outliers = ref([])

// 计算属性
const chartOptions = computed(() => {
  const options = generateBoxplotOptions(formattedData.value, {
    title: props.title || getChartTitle(),
    metric: props.metric,
    showOutliers: props.showOutliers
  })

  // 自定义配置
  if (!props.showLegend) {
    options.legend = { show: false }
  }

  if (!props.showTooltip) {
    options.tooltip = { show: false }
  }

  // 水平布局
  if (props.horizontal) {
    const temp = options.xAxis
    options.xAxis = options.yAxis
    options.yAxis = temp
    options.xAxis.type = 'value'
    options.yAxis.type = 'category'
  }

  // 箱线图样式
  if (options.series && options.series.length > 0) {
    const boxplotSeries = options.series.find(s => s.type === 'boxplot')
    if (boxplotSeries) {
      boxplotSeries.boxWidth = props.boxWidth
      boxplotSeries.itemStyle = {
        ...boxplotSeries.itemStyle,
        ...props.itemStyle
      }
    }
  }

  // 添加统计信息标注
  if (props.showStatistics && statistics.value && Object.keys(statistics.value).length > 0) {
    addStatisticsAnnotations(options)
  }

  return options
})

// 获取图表标题
function getChartTitle() {
  if (props.metric) {
    return `${getMetricDisplayName(props.metric)}分布分析（箱线图）`
  }
  return '数据分布分析（箱线图）'
}

// 格式化数据
function formatData() {
  try {
    formattedData.value = formatMedicalData(props.data, {
      dataType: props.dataType === 'time_series_groups' ? 'time_series' : props.dataType,
      metric: props.metric,
      groupField: props.groupField,
      valueField: props.valueField
    })

    // 转换为箱线图数据格式
    convertToBoxplotData()

    // 计算统计信息
    calculateStats()

    // 检测异常值
    detectBoxplotOutliers()
  } catch (error) {
    console.error('箱线图数据格式化失败:', error)
    formattedData.value = {
      categories: [],
      seriesData: []
    }
  }
}

// 转换为箱线图数据格式
function convertToBoxplotData() {
  if (!formattedData.value.seriesData || formattedData.value.seriesData.length === 0) {
    return
  }

  // 箱线图数据格式: [min, Q1, median, Q3, max]
  const boxplotData = []

  formattedData.value.seriesData.forEach(series => {
    if (series.data && series.data.length > 0) {
      const values = series.data.map(item => item.value || item).filter(v => !isNaN(v))

      if (values.length > 0) {
        const sorted = [...values].sort((a, b) => a - b)
        const stats = calculateStatistics(sorted)

        boxplotData.push([
          stats.min,
          stats.q1,
          stats.median,
          stats.q3,
          stats.max
        ])
      } else {
        boxplotData.push([0, 0, 0, 0, 0])
      }
    }
  })

  formattedData.value.seriesData = boxplotData
}

// 计算统计信息
function calculateStats() {
  if (!props.data || (Array.isArray(props.data) && props.data.length === 0)) {
    statistics.value = {}
    return
  }

  // 按分组计算统计信息
  const groups = {}

  if (Array.isArray(props.data)) {
    props.data.forEach(item => {
      const group = item[props.groupField] || item.category || 'default'
      const value = item[props.valueField] || item.value

      if (!groups[group]) {
        groups[group] = []
      }

      if (!isNaN(value)) {
        groups[group].push(value)
      }
    })
  }

  const groupStats = {}
  Object.entries(groups).forEach(([group, values]) => {
    if (values.length > 0) {
      groupStats[group] = calculateStatistics(values)
    }
  })

  statistics.value = groupStats
  emit('statistics-calculated', groupStats)
}

// 检测箱线图异常值
function detectBoxplotOutliers() {
  if (!props.data || (Array.isArray(props.data) && props.data.length === 0)) {
    outliers.value = []
    return
  }

  // 按分组检测异常值
  const groupOutliers = {}

  if (Array.isArray(props.data)) {
    const groups = {}

    // 分组数据
    props.data.forEach((item, index) => {
      const group = item[props.groupField] || item.category || 'default'
      const value = item[props.valueField] || item.value

      if (!groups[group]) {
        groups[group] = []
      }

      groups[group].push({ index, value, item })
    })

    // 检测每个组的异常值
    Object.entries(groups).forEach(([group, items]) => {
      const values = items.map(item => item.value).filter(v => !isNaN(v))
      const detected = detectOutliers(values, props.outlierThreshold)

      if (detected.length > 0) {
        groupOutliers[group] = detected.map(outlier => ({
          ...outlier,
          originalItem: items[outlier.index].item
        }))
      }
    })
  }

  outliers.value = groupOutliers

  // 触发异常值检测事件
  if (Object.keys(groupOutliers).length > 0) {
    emit('outlier-detected', {
      metric: props.metric,
      outliers: groupOutliers,
      totalOutliers: Object.values(groupOutliers).flat().length
    })
  }
}

// 添加统计信息标注
function addStatisticsAnnotations(options) {
  if (!options.series || options.series.length === 0) return

  const annotations = []
  const categories = formattedData.value.categories || []

  categories.forEach((category, index) => {
    const stats = statistics.value[category]
    if (!stats) return

    annotations.push({
      name: '统计信息',
      type: 'line',
      markPoint: {
        symbol: 'pin',
        symbolSize: 40,
        label: {
          show: true,
          formatter: function(params) {
            return `中位数\n${stats.median.toFixed(1)}`
          },
          fontSize: 10
        },
        data: [{
          name: '中位数',
          value: stats.median,
          xAxis: index,
          yAxis: stats.median
        }]
      },
      markLine: {
        silent: true,
        symbol: 'none',
        lineStyle: {
          color: '#FFA726',
          type: 'dashed',
          width: 1
        },
        label: {
          show: true,
          position: 'end',
          formatter: '平均值'
        },
        data: [{
          yAxis: stats.mean,
          xAxis: index
        }]
      },
      data: []
    })
  })

  options.series.push(...annotations)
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

  // 如果是箱线图点击，触发特有事件
  if (params.componentType === 'series' && params.seriesType === 'boxplot') {
    const boxIndex = params.dataIndex
    const category = formattedData.value.categories?.[boxIndex]
    const boxData = formattedData.value.seriesData?.[boxIndex]

    if (category && boxData) {
      const [min, q1, median, q3, max] = boxData

      emit('box-click', {
        category,
        statistics: {
          min, q1, median, q3, max,
          iqr: q3 - q1
        },
        outliers: outliers.value[category] || [],
        params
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
}

function handleLegendSelectChanged(params) {
  emit('chart-legendselectchanged', params)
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

function getStatistics() {
  return statistics.value
}

function getOutliers() {
  return outliers.value
}

// 比较组间差异
function compareGroups(group1, group2) {
  const stats1 = statistics.value[group1]
  const stats2 = statistics.value[group2]

  if (!stats1 || !stats2) {
    return null
  }

  const comparison = {
    group1, group2,
    meanDiff: stats2.mean - stats1.mean,
    meanDiffPercent: ((stats2.mean - stats1.mean) / stats1.mean) * 100,
    medianDiff: stats2.median - stats1.median,
    iqrComparison: stats2.iqr / stats1.iqr
  }

  emit('group-comparison', comparison)
  return comparison
}

// 监听数据变化
watch(() => props.data, (newData) => {
  formatData()
}, { deep: true })

watch(() => props.metric, (newMetric, oldMetric) => {
  if (newMetric !== oldMetric) {
    formatData()
  }
})

watch(() => props.showOutliers, (newValue) => {
  if (newValue) {
    detectBoxplotOutliers()
  }
})

// 初始化
onMounted(() => {
  formatData()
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
  getStatistics,
  getOutliers,
  compareGroups,
  getFormattedData: () => formattedData.value
})
</script>

<style scoped>
/* 箱线图特有样式 */
.boxplot-chart {
  position: relative;
}

.boxplot-chart ::v-deep(.base-chart) {
  transition: all 0.3s ease;
}

.boxplot-chart ::v-deep(.chart-loading) {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

.boxplot-chart ::v-deep(.chart-error) {
  background: linear-gradient(135deg, #ffeaea 0%, #ffcccc 100%);
}

/* 统计信息标签样式 */
.statistics-label {
  font-size: 11px;
  fill: #666;
  text-anchor: middle;
}

.outlier-point {
  fill: #ff6b6b;
  stroke: #fff;
  stroke-width: 1;
  r: 4;
}
</style>