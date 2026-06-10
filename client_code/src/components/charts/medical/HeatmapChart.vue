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

    <!-- 指标选择器插槽 -->
    <template v-if="$slots.metricSelector" #metricSelector>
      <slot name="metricSelector"></slot>
    </template>
  </BaseChart>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import BaseChart from '../base/BaseChart.vue'
import { formatMedicalData, generateHeatmapOptions } from '../utils/chart-utils'
import { registerMedicalTheme, getMetricConfig, getMetricDisplayName, getMetricUnit } from '../themes/medical-theme'
import * as echarts from 'echarts'

// Props定义
const props = defineProps({
  // 数据相关
  data: {
    type: [Array, Object],
    default: () => ({})
  },
  // 指标列表
  metrics: {
    type: Array,
    default: () => []
  },
  // 数据类型
  dataType: {
    type: String,
    default: 'correlation', // correlation, time_series, categorical
    validator: (value) => ['correlation', 'time_series', 'categorical', 'density'].includes(value)
  },
  // 时间字段（时间序列热力图）
  timeField: {
    type: String,
    default: 'timestamp'
  },
  // 数值字段
  valueField: {
    type: String,
    default: 'value'
  },
  // 是否显示数值
  showValues: {
    type: Boolean,
    default: true
  },
  // 是否显示图例
  showLegend: {
    type: Boolean,
    default: true
  },
  // 颜色方案
  colorScheme: {
    type: String,
    default: 'viridis', // viridis, plasma, inferno, magma, cividis, medical
    validator: (value) => ['viridis', 'plasma', 'inferno', 'magma', 'cividis', 'medical'].includes(value)
  },
  // 是否对称（相关性矩阵）
  symmetric: {
    type: Boolean,
    default: true
  },

  // 图表配置
  title: {
    type: String,
    default: ''
  },
  showTooltip: {
    type: Boolean,
    default: true
  },
  showGrid: {
    type: Boolean,
    default: true
  },
  // 单元格样式
  cellWidth: {
    type: [Number, String],
    default: 'auto'
  },
  cellHeight: {
    type: [Number, String],
    default: 'auto'
  },
  borderRadius: {
    type: Number,
    default: 2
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
    default: '500px'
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

  // 热力图特有事件
  'cell-click',
  'cluster-detected',
  'pattern-identified',
  'correlation-highlighted',

  // 工具栏事件
  'export-chart',
  'print-chart',
  'save-chart',
  'refresh-chart',

  // 指标选择事件
  'metrics-change'
])

// 响应式引用
const baseChartRef = ref(null)
const chartInstance = ref(null)
const formattedData = ref({})
const correlations = ref({})
const clusters = ref([])
const patterns = ref([])

// 计算属性
const chartOptions = computed(() => {
  const options = generateHeatmapOptions(formattedData.value, {
    title: props.title || getChartTitle(),
    metrics: props.metrics,
    showValues: props.showValues
  })

  // 自定义配置
  if (!props.showLegend) {
    options.visualMap = undefined
  }

  if (!props.showTooltip) {
    options.tooltip = { show: false }
  }

  if (!props.showGrid) {
    options.grid = { show: false }
  }

  // 设置颜色方案
  setColorScheme(options)

  // 热力图单元格样式
  if (options.series && options.series.length > 0) {
    const heatmapSeries = options.series.find(s => s.type === 'heatmap')
    if (heatmapSeries) {
      heatmapSeries.itemStyle = {
        borderRadius: props.borderRadius,
        borderWidth: 1,
        borderColor: '#fff'
      }

      // 单元格尺寸
      if (props.cellWidth !== 'auto' || props.cellHeight !== 'auto') {
        heatmapSeries.itemStyle = {
          ...heatmapSeries.itemStyle,
          width: props.cellWidth,
          height: props.cellHeight
        }
      }
    }
  }

  // 添加聚类标注
  if (clusters.value.length > 0) {
    addClusterAnnotations(options)
  }

  // 添加模式标注
  if (patterns.value.length > 0) {
    addPatternAnnotations(options)
  }

  return options
})

// 获取图表标题
function getChartTitle() {
  if (props.dataType === 'correlation') {
    return '指标相关性热力图'
  } else if (props.dataType === 'time_series') {
    return '时间序列热力图'
  } else if (props.dataType === 'categorical') {
    return '分类数据热力图'
  }
  return '热力图分析'
}

// 设置颜色方案
function setColorScheme(options) {
  if (!options.visualMap) return

  const colorSchemes = {
    viridis: ['#440154', '#482878', '#3e4989', '#31688e', '#26828e', '#1f9e89', '#35b779', '#6ece58', '#b5de2b', '#fde725'],
    plasma: ['#0d0887', '#46039f', '#7201a8', '#9c179e', '#bd3786', '#d8576b', '#ed7953', '#fb9f3a', '#fdca26', '#f0f921'],
    inferno: ['#000004', '#1b0c41', '#4a0c6b', '#781c6d', '#a52c60', '#cf4446', '#ed6925', '#fb9b06', '#f7d13d', '#fcffa4'],
    magma: ['#000004', '#180f3d', '#440f76', '#721f81', '#9e2f7f', '#cd4071', '#f1605d', '#fd9668', '#feca8d', '#fcfdbf'],
    cividis: ['#00204d', '#00336f', '#2a4480', '#47578c', '#616a94', '#7c7d9c', '#9790a3', '#b2a4a9', '#ccb9b0', '#e5cfb8'],
    medical: ['#313695', '#4575b4', '#74add1', '#abd9e9', '#e0f3f8', '#ffffbf', '#fee090', '#fdae61', '#f46d43', '#d73027', '#a50026']
  }

  const colors = colorSchemes[props.colorScheme] || colorSchemes.medical

  options.visualMap.inRange = {
    color: colors
  }

  // 设置颜色渐变方向
  options.visualMap.orient = 'vertical'
  options.visualMap.left = 'right'
  options.visualMap.top = 'center'
}

// 格式化数据
function formatData() {
  try {
    formattedData.value = formatMedicalData(props.data, {
      dataType: props.dataType,
      metrics: props.metrics,
      timeField: props.timeField,
      valueField: props.valueField
    })

    // 计算相关性（如果是相关性热力图）
    if (props.dataType === 'correlation') {
      calculateCorrelations()
    }

    // 检测聚类
    detectHeatmapClusters()

    // 检测模式
    detectPatterns()
  } catch (error) {
    console.error('热力图数据格式化失败:', error)
    formattedData.value = {
      heatmapData: [],
      metrics: props.metrics
    }
  }
}

// 计算相关性矩阵
function calculateCorrelations() {
  if (!props.data || !Array.isArray(props.data) || props.data.length === 0) {
    correlations.value = {}
    return
  }

  if (props.metrics.length < 2) {
    correlations.value = {}
    return
  }

  // 提取每个指标的数据
  const metricData = {}
  props.metrics.forEach(metric => {
    metricData[metric] = props.data
      .map(item => item[metric])
      .filter(value => !isNaN(value) && value !== null)
  })

  // 计算两两相关性（Pearson相关系数）
  const correlationMatrix = []

  props.metrics.forEach((metric1, i) => {
    const row = []
    props.metrics.forEach((metric2, j) => {
      if (i === j) {
        row.push(1) // 对角线为1
      } else {
        const data1 = metricData[metric1]
        const data2 = metricData[metric2]

        // 确保数据长度一致
        const minLength = Math.min(data1.length, data2.length)
        if (minLength < 2) {
          row.push(0)
        } else {
          const truncated1 = data1.slice(0, minLength)
          const truncated2 = data2.slice(0, minLength)
          const correlation = calculatePearsonCorrelation(truncated1, truncated2)
          row.push(correlation)
        }
      }
    })
    correlationMatrix.push(row)
  })

  correlations.value = correlationMatrix

  // 更新热力图数据格式
  const heatmapData = []
  correlationMatrix.forEach((row, i) => {
    row.forEach((value, j) => {
      heatmapData.push([i, j, value])
    })
  })

  formattedData.value.heatmapData = heatmapData
}

// 计算Pearson相关系数
function calculatePearsonCorrelation(x, y) {
  const n = x.length

  // 计算均值
  const meanX = x.reduce((sum, val) => sum + val, 0) / n
  const meanY = y.reduce((sum, val) => sum + val, 0) / n

  // 计算协方差和标准差
  let covariance = 0
  let varianceX = 0
  let varianceY = 0

  for (let i = 0; i < n; i++) {
    const diffX = x[i] - meanX
    const diffY = y[i] - meanY
    covariance += diffX * diffY
    varianceX += diffX * diffX
    varianceY += diffY * diffY
  }

  covariance /= (n - 1)
  varianceX /= (n - 1)
  varianceY /= (n - 1)

  const stdX = Math.sqrt(varianceX)
  const stdY = Math.sqrt(varianceY)

  // 避免除以零
  if (stdX === 0 || stdY === 0) {
    return 0
  }

  return covariance / (stdX * stdY)
}

// 检测热力图聚类
function detectHeatmapClusters() {
  if (!correlations.value || correlations.value.length === 0) {
    clusters.value = []
    return
  }

  // 使用简单的层次聚类检测相关群组
  const matrix = correlations.value
  const n = matrix.length

  // 计算相似度矩阵（1 - 距离）
  const similarityMatrix = []
  for (let i = 0; i < n; i++) {
    const row = []
    for (let j = 0; j < n; j++) {
      // 使用相关性作为相似度度量（绝对值，因为负相关也表示关系）
      row.push(Math.abs(matrix[i][j]))
    }
    similarityMatrix.push(row)
  }

  // 简单的聚类算法：将高度相关的指标分组
  const visited = new Set()
  const clustersDetected = []

  for (let i = 0; i < n; i++) {
    if (visited.has(i)) continue

    const cluster = [i]
    visited.add(i)

    for (let j = i + 1; j < n; j++) {
      if (visited.has(j)) continue

      // 检查是否高度相关
      if (similarityMatrix[i][j] > 0.7) { // 阈值可调整
        cluster.push(j)
        visited.add(j)
      }
    }

    if (cluster.length > 1) {
      clustersDetected.push({
        indices: cluster,
        metrics: cluster.map(idx => props.metrics[idx]),
        avgCorrelation: cluster.reduce((sum, idx1) => {
          let sumRow = 0
          let count = 0
          cluster.forEach(idx2 => {
            if (idx1 !== idx2) {
              sumRow += similarityMatrix[idx1][idx2]
              count++
            }
          })
          return sum + (count > 0 ? sumRow / count : 0)
        }, 0) / cluster.length
      })
    }
  }

  clusters.value = clustersDetected

  if (clustersDetected.length > 0) {
    emit('cluster-detected', {
      clusters: clustersDetected,
      totalClusters: clustersDetected.length
    })
  }
}

// 检测模式
function detectPatterns() {
  if (!correlations.value || correlations.value.length === 0) {
    patterns.value = []
    return
  }

  const matrix = correlations.value
  const patternsDetected = []

  // 检测强正相关模式（相关系数 > 0.8）
  const strongPositive = []
  for (let i = 0; i < matrix.length; i++) {
    for (let j = i + 1; j < matrix[i].length; j++) {
      if (matrix[i][j] > 0.8) {
        strongPositive.push({
          metric1: props.metrics[i],
          metric2: props.metrics[j],
          correlation: matrix[i][j],
          type: 'strong_positive'
        })
      }
    }
  }

  if (strongPositive.length > 0) {
    patternsDetected.push({
      type: 'strong_positive_correlation',
      pairs: strongPositive,
      description: '发现强正相关指标对'
    })
  }

  // 检测强负相关模式
  const strongNegative = []
  for (let i = 0; i < matrix.length; i++) {
    for (let j = i + 1; j < matrix[i].length; j++) {
      if (matrix[i][j] < -0.8) {
        strongNegative.push({
          metric1: props.metrics[i],
          metric2: props.metrics[j],
          correlation: matrix[i][j],
          type: 'strong_negative'
        })
      }
    }
  }

  if (strongNegative.length > 0) {
    patternsDetected.push({
      type: 'strong_negative_correlation',
      pairs: strongNegative,
      description: '发现强负相关指标对'
    })
  }

  patterns.value = patternsDetected

  if (patternsDetected.length > 0) {
    emit('pattern-identified', {
      patterns: patternsDetected,
      totalPatterns: patternsDetected.length
    })
  }
}

// 添加聚类标注
function addClusterAnnotations(options) {
  if (!options.series || options.series.length === 0) return
  if (!options.xAxis || !options.yAxis) return

  const annotations = []

  clusters.value.forEach(cluster => {
    if (cluster.indices.length > 1) {
      // 计算聚类边界
      const minX = Math.min(...cluster.indices)
      const maxX = Math.max(...cluster.indices)
      const minY = Math.min(...cluster.indices)
      const maxY = Math.max(...cluster.indices)

      // 添加矩形标注
      annotations.push({
        type: 'rect',
        shape: {
          x: minX - 0.5,
          y: minY - 0.5,
          width: maxX - minX + 1,
          height: maxY - minY + 1
        },
        style: {
          fill: 'none',
          stroke: '#FFA726',
          strokeWidth: 2,
          lineDash: [5, 5]
        }
      })

      // 添加文本标注
      const centerX = (minX + maxX) / 2
      const centerY = (minY + maxY) / 2

      annotations.push({
        type: 'text',
        position: [centerX, centerY],
        style: {
          text: `聚类 ${cluster.indices.length}个指标`,
          fontSize: 10,
          fill: '#FFA726',
          fontWeight: 'bold',
          backgroundColor: 'rgba(255, 255, 255, 0.8)',
          padding: [2, 4]
        }
      })
    }
  })

  if (annotations.length > 0) {
    if (!options.graphic) options.graphic = []
    options.graphic.push(...annotations)
  }
}

// 添加模式标注
function addPatternAnnotations(options) {
  if (!options.series || options.series.length === 0) return
  if (!options.xAxis || !options.yAxis) return

  const annotations = []

  patterns.value.forEach(pattern => {
    if (pattern.type === 'strong_positive_correlation' && pattern.pairs) {
      pattern.pairs.forEach(pair => {
        const metric1Index = props.metrics.indexOf(pair.metric1)
        const metric2Index = props.metrics.indexOf(pair.metric2)

        if (metric1Index !== -1 && metric2Index !== -1) {
          // 添加连线标注
          annotations.push({
            type: 'line',
            shape: {
              x1: metric1Index,
              y1: metric1Index,
              x2: metric2Index,
              y2: metric2Index
            },
            style: {
              stroke: '#66CC33',
              strokeWidth: 1,
              lineDash: [2, 2]
            }
          })

          // 添加相关性值标注
          annotations.push({
            type: 'text',
            position: [(metric1Index + metric2Index) / 2, (metric1Index + metric2Index) / 2],
            style: {
              text: `+${pair.correlation.toFixed(2)}`,
              fontSize: 9,
              fill: '#66CC33',
              fontWeight: 'bold'
            }
          })
        }
      })
    }
  })

  if (annotations.length > 0) {
    if (!options.graphic) options.graphic = []
    options.graphic.push(...annotations)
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

  // 如果是单元格点击，触发特有事件
  if (params.componentType === 'series' && params.seriesType === 'heatmap') {
    const cellData = params.data
    const [xIndex, yIndex, value] = cellData

    const metricX = props.metrics[xIndex]
    const metricY = props.metrics[yIndex]

    emit('cell-click', {
      xIndex,
      yIndex,
      value,
      metricX,
      metricY,
      displayX: getMetricDisplayName(metricX),
      displayY: getMetricDisplayName(metricY),
      params
    })

    // 如果是相关性矩阵且点击非对角线，触发相关性高亮事件
    if (props.dataType === 'correlation' && xIndex !== yIndex) {
      emit('correlation-highlighted', {
        metric1: metricX,
        metric2: metricY,
        correlation: value,
        significance: Math.abs(value) > 0.7 ? '高' : Math.abs(value) > 0.4 ? '中' : '低'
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

function getCorrelations() {
  return correlations.value
}

function getClusters() {
  return clusters.value
}

function getPatterns() {
  return patterns.value
}

// 监听数据变化
watch(() => props.data, (newData) => {
  formatData()
}, { deep: true })

watch(() => props.metrics, (newMetrics, oldMetrics) => {
  if (JSON.stringify(newMetrics) !== JSON.stringify(oldMetrics)) {
    formatData()
    emit('metrics-change', {
      oldMetrics,
      newMetrics
    })
  }
}, { deep: true })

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
  getCorrelations,
  getClusters,
  getPatterns,
  getFormattedData: () => formattedData.value
})
</script>

<style scoped>
/* 热力图特有样式 */
.heatmap-chart {
  position: relative;
}

.heatmap-chart ::v-deep(.base-chart) {
  transition: all 0.3s ease;
}

.heatmap-chart ::v-deep(.chart-loading) {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

.heatmap-chart ::v-deep(.chart-error) {
  background: linear-gradient(135deg, #ffeaea 0%, #ffcccc 100%);
}

/* 热力图单元格样式 */
.heatmap-cell {
  transition: all 0.3s ease;
}

.heatmap-cell:hover {
  filter: brightness(1.1);
  transform: scale(1.05);
}

/* 聚类标注样式 */
.cluster-rect {
  stroke-dasharray: 5, 5;
  animation: dash 20s linear infinite;
}

@keyframes dash {
  to {
    stroke-dashoffset: -100;
  }
}
</style>