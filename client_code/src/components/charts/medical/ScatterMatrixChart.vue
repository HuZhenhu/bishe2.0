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
import { formatMedicalData, generateScatterMatrixOptions, calculateStatistics } from '../utils/chart-utils'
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
    default: 'correlation', // correlation, multi_variate
    validator: (value) => ['correlation', 'multi_variate', 'scatter'].includes(value)
  },
  // 分组字段
  groupField: {
    type: String,
    default: 'category'
  },
  // 是否显示回归线
  showRegressionLine: {
    type: Boolean,
    default: true
  },
  // 是否显示相关性系数
  showCorrelationCoefficient: {
    type: Boolean,
    default: true
  },
  // 是否显示置信区间
  showConfidenceInterval: {
    type: Boolean,
    default: false
  },
  // 是否显示密度估计
  showDensity: {
    type: Boolean,
    default: false
  },

  // 图表配置
  title: {
    type: String,
    default: ''
  },
  showLegend: {
    type: Boolean,
    default: true
  },
  showTooltip: {
    type: Boolean,
    default: true
  },
  showGrid: {
    type: Boolean,
    default: true
  },
  // 散点图样式
  symbolSize: {
    type: [Number, Function],
    default: 6
  },
  opacity: {
    type: Number,
    default: 0.7
  },
  // 颜色根据分组
  colorBy: {
    type: String,
    default: 'series', // series, value, none
    validator: (value) => ['series', 'value', 'none'].includes(value)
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

  // 散点图矩阵特有事件
  'correlation-calculated',
  'cluster-detected',
  'outlier-detected',
  'metric-pair-selected',
  'regression-analysis',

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
const regressionLines = ref({})
const clusters = ref([])

// 计算属性
const chartOptions = computed(() => {
  const options = generateScatterMatrixOptions(formattedData.value, {
    title: props.title || getChartTitle(),
    metrics: props.metrics,
    showRegressionLine: props.showRegressionLine
  })

  // 自定义配置
  if (!props.showLegend) {
    options.legend = { show: false }
  }

  if (!props.showTooltip) {
    options.tooltip = { show: false }
  }

  if (!props.showGrid) {
    options.grid = { show: false }
  } else {
    options.grid = {
      left: '10%',
      right: '10%',
      bottom: '15%',
      containLabel: true
    }
  }

  // 散点图样式配置
  if (options.series && options.series.length > 0) {
    options.series.forEach(series => {
      if (series.type === 'scatter') {
        series.symbolSize = props.symbolSize
        series.itemStyle = {
          opacity: props.opacity,
          borderWidth: 1,
          borderColor: '#fff'
        }

        // 根据分组设置颜色
        if (props.colorBy === 'value' && series.data && series.data.length > 0) {
          series.itemStyle.color = function(params) {
            const value = params.data[2] // 假设第三个值是颜色值
            if (value !== undefined) {
              // 根据值大小设置颜色
              return getValueColor(value)
            }
            return '#2E93FF'
          }
        }
      }
    })
  }

  // 添加相关性系数标注
  if (props.showCorrelationCoefficient && correlations.value) {
    addCorrelationAnnotations(options)
  }

  // 添加回归线
  if (props.showRegressionLine && regressionLines.value) {
    addRegressionLines(options)
  }

  // 添加密度估计
  if (props.showDensity) {
    addDensityEstimation(options)
  }

  return options
})

// 获取图表标题
function getChartTitle() {
  if (props.metrics && props.metrics.length > 0) {
    const metricNames = props.metrics.slice(0, 3).map(m => getMetricDisplayName(m)).join(', ')
    return `${metricNames}${props.metrics.length > 3 ? '...' : ''} 相关性分析`
  }
  return '多指标相关性分析'
}

// 根据值获取颜色
function getValueColor(value) {
  // 简单的颜色映射，可以根据需要扩展
  if (value < 0.3) return '#2E93FF' // 低值 - 蓝色
  if (value < 0.6) return '#66CC33' // 中值 - 绿色
  if (value < 0.8) return '#FFA726' // 较高值 - 橙色
  return '#FF6B6B' // 高值 - 红色
}

// 格式化数据
function formatData() {
  try {
    formattedData.value = formatMedicalData(props.data, {
      dataType: props.dataType,
      metrics: props.metrics
    })

    // 计算相关性
    calculateCorrelations()

    // 计算回归线
    if (props.showRegressionLine) {
      calculateRegressionLines()
    }

    // 检测聚类
    detectClusters()

    // 检测异常值
    detectScatterOutliers()
  } catch (error) {
    console.error('散点图矩阵数据格式化失败:', error)
    formattedData.value = {
      scatterData: [],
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
  const correlationMatrix = {}

  props.metrics.forEach(metric1 => {
    correlationMatrix[metric1] = {}
    props.metrics.forEach(metric2 => {
      if (metric1 === metric2) {
        correlationMatrix[metric1][metric2] = 1
      } else {
        const data1 = metricData[metric1]
        const data2 = metricData[metric2]

        // 确保数据长度一致
        const minLength = Math.min(data1.length, data2.length)
        if (minLength < 2) {
          correlationMatrix[metric1][metric2] = 0
        } else {
          const truncated1 = data1.slice(0, minLength)
          const truncated2 = data2.slice(0, minLength)
          correlationMatrix[metric1][metric2] = calculatePearsonCorrelation(truncated1, truncated2)
        }
      }
    })
  })

  correlations.value = correlationMatrix
  emit('correlation-calculated', correlationMatrix)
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

// 计算回归线
function calculateRegressionLines() {
  if (!props.data || !Array.isArray(props.data) || props.data.length < 2) {
    regressionLines.value = {}
    return
  }

  if (props.metrics.length < 2) {
    regressionLines.value = {}
    return
  }

  const regressionResults = {}

  // 对每一对指标计算线性回归
  for (let i = 0; i < props.metrics.length; i++) {
    for (let j = i + 1; j < props.metrics.length; j++) {
      const metricX = props.metrics[i]
      const metricY = props.metrics[j]

      const xData = props.data.map(item => item[metricX]).filter(v => !isNaN(v))
      const yData = props.data.map(item => item[metricY]).filter(v => !isNaN(v))

      // 确保数据长度一致
      const minLength = Math.min(xData.length, yData.length)
      if (minLength < 2) continue

      const truncatedX = xData.slice(0, minLength)
      const truncatedY = yData.slice(0, minLength)

      // 简单线性回归 y = a + bx
      const n = minLength
      const sumX = truncatedX.reduce((sum, val) => sum + val, 0)
      const sumY = truncatedY.reduce((sum, val) => sum + val, 0)
      const sumXY = truncatedX.reduce((sum, val, idx) => sum + val * truncatedY[idx], 0)
      const sumX2 = truncatedX.reduce((sum, val) => sum + val * val, 0)

      const b = (n * sumXY - sumX * sumY) / (n * sumX2 - sumX * sumX)
      const a = (sumY - b * sumX) / n

      // 计算R²
      const meanY = sumY / n
      const ssTotal = truncatedY.reduce((sum, val) => sum + Math.pow(val - meanY, 2), 0)
      const ssResidual = truncatedY.reduce((sum, val, idx) => {
        const predicted = a + b * truncatedX[idx]
        return sum + Math.pow(val - predicted, 2)
      }, 0)
      const r2 = 1 - (ssResidual / ssTotal)

      const key = `${metricX}_${metricY}`
      regressionResults[key] = {
        metricX,
        metricY,
        intercept: a,
        slope: b,
        rSquared: r2,
        correlation: calculatePearsonCorrelation(truncatedX, truncatedY)
      }
    }
  }

  regressionLines.value = regressionResults
  emit('regression-analysis', regressionResults)
}

// 检测聚类
function detectClusters() {
  if (!props.data || !Array.isArray(props.data) || props.data.length < 3) {
    clusters.value = []
    return
  }

  if (props.metrics.length < 2) {
    clusters.value = []
    return
  }

  // 简单的K-means聚类（简化版）
  // 这里实现一个简化的版本，实际应用中可以使用成熟的聚类算法
  try {
    // 使用前两个指标进行聚类
    const metricX = props.metrics[0]
    const metricY = props.metrics[1]

    const points = props.data
      .map(item => ({
        x: item[metricX],
        y: item[metricY],
        item: item
      }))
      .filter(p => !isNaN(p.x) && !isNaN(p.y))

    if (points.length < 3) {
      clusters.value = []
      return
    }

    // 简单的基于距离的聚类
    const clustersDetected = []
    const visited = new Set()

    points.forEach((point, index) => {
      if (visited.has(index)) return

      const cluster = [point]
      visited.add(index)

      // 寻找邻近点
      points.forEach((otherPoint, otherIndex) => {
        if (otherIndex !== index && !visited.has(otherIndex)) {
          const distance = Math.sqrt(
            Math.pow(point.x - otherPoint.x, 2) +
            Math.pow(point.y - otherPoint.y, 2)
          )

          // 简单距离阈值
          const threshold = 2.0 // 可根据数据调整
          if (distance < threshold) {
            cluster.push(otherPoint)
            visited.add(otherIndex)
          }
        }
      })

      if (cluster.length > 1) {
        clustersDetected.push({
          points: cluster,
          center: {
            x: cluster.reduce((sum, p) => sum + p.x, 0) / cluster.length,
            y: cluster.reduce((sum, p) => sum + p.y, 0) / cluster.length
          },
          size: cluster.length
        })
      }
    })

    clusters.value = clustersDetected

    if (clustersDetected.length > 0) {
      emit('cluster-detected', {
        clusters: clustersDetected,
        totalClusters: clustersDetected.length
      })
    }
  } catch (error) {
    console.error('聚类检测失败:', error)
    clusters.value = []
  }
}

// 检测异常值
function detectScatterOutliers() {
  if (!props.data || !Array.isArray(props.data) || props.data.length < 3) {
    return
  }

  if (props.metrics.length < 2) {
    return
  }

  // 使用马氏距离检测多元异常值（简化版）
  try {
    const metricX = props.metrics[0]
    const metricY = props.metrics[1]

    const points = props.data
      .map(item => [item[metricX], item[metricY]])
      .filter(p => !isNaN(p[0]) && !isNaN(p[1]))

    if (points.length < 3) return

    // 计算均值和协方差
    const n = points.length
    const mean = [0, 0]
    points.forEach(p => {
      mean[0] += p[0]
      mean[1] += p[1]
    })
    mean[0] /= n
    mean[1] /= n

    // 计算协方差矩阵
    let cov00 = 0, cov01 = 0, cov11 = 0
    points.forEach(p => {
      const diff0 = p[0] - mean[0]
      const diff1 = p[1] - mean[1]
      cov00 += diff0 * diff0
      cov01 += diff0 * diff1
      cov11 += diff1 * diff1
    })
    cov00 /= (n - 1)
    cov01 /= (n - 1)
    cov11 /= (n - 1)

    // 计算马氏距离
    const outliers = []
    points.forEach((p, index) => {
      const diff0 = p[0] - mean[0]
      const diff1 = p[1] - mean[1]

      // 计算马氏距离（简化版）
      const det = cov00 * cov11 - cov01 * cov01
      if (det === 0) return

      const invDet = 1 / det
      const invCov00 = cov11 * invDet
      const invCov01 = -cov01 * invDet
      const invCov11 = cov00 * invDet

      const mahalanobis = Math.sqrt(
        diff0 * (invCov00 * diff0 + invCov01 * diff1) +
        diff1 * (invCov01 * diff0 + invCov11 * diff1)
      )

      // 阈值（基于卡方分布，自由度=2，显著性水平0.05）
      const threshold = 2.447
      if (mahalanobis > threshold) {
        outliers.push({
          index,
          point: p,
          mahalanobisDistance: mahalanobis,
          originalItem: props.data[index]
        })
      }
    })

    if (outliers.length > 0) {
      emit('outlier-detected', {
        outliers,
        totalOutliers: outliers.length,
        metricX,
        metricY
      })
    }
  } catch (error) {
    console.error('异常值检测失败:', error)
  }
}

// 添加相关性系数标注
function addCorrelationAnnotations(options) {
  if (!options.series || options.series.length === 0) return

  // 在图表上显示相关性系数
  const annotations = []

  Object.entries(correlations.value).forEach(([metric1, correlationsRow]) => {
    Object.entries(correlationsRow).forEach(([metric2, correlation]) => {
      if (metric1 !== metric2) {
        const metric1Index = props.metrics.indexOf(metric1)
        const metric2Index = props.metrics.indexOf(metric2)

        if (metric1Index !== -1 && metric2Index !== -1) {
          annotations.push({
            type: 'text',
            x: '50%',
            y: '50%',
            style: {
              text: `${getMetricDisplayName(metric1)}-${getMetricDisplayName(metric2)}: ${correlation.toFixed(3)}`,
              fontSize: 10,
              fill: getCorrelationColor(correlation)
            }
          })
        }
      }
    })
  })

  // 这里只是示例，实际实现可能需要更复杂的布局
}

// 根据相关性系数获取颜色
function getCorrelationColor(correlation) {
  const absCorr = Math.abs(correlation)

  if (absCorr >= 0.8) return '#FF6B6B' // 强相关 - 红色
  if (absCorr >= 0.5) return '#FFA726' // 中等相关 - 橙色
  if (absCorr >= 0.3) return '#66CC33' // 弱相关 - 绿色
  if (absCorr >= 0.1) return '#2E93FF' // 极弱相关 - 蓝色
  return '#999' // 无相关 - 灰色
}

// 添加回归线
function addRegressionLines(options) {
  if (!options.series || options.series.length === 0) return
  if (!regressionLines.value || Object.keys(regressionLines.value).length === 0) return

  // 为每对指标添加回归线
  Object.entries(regressionLines.value).forEach(([key, regression]) => {
    const { metricX, metricY, intercept, slope, rSquared } = regression

    // 找到数据的范围
    const xData = props.data.map(item => item[metricX]).filter(v => !isNaN(v))
    if (xData.length < 2) return

    const minX = Math.min(...xData)
    const maxX = Math.max(...xData)

    // 计算回归线上的点
    const lineData = [
      [minX, intercept + slope * minX],
      [maxX, intercept + slope * maxX]
    ]

    options.series.push({
      name: `${getMetricDisplayName(metricX)}-${getMetricDisplayName(metricY)} 回归线 (R²=${rSquared.toFixed(3)})`,
      type: 'line',
      data: lineData,
      lineStyle: {
        color: '#FFA726',
        width: 2,
        type: 'dashed'
      },
      symbol: 'none',
      smooth: true
    })
  })
}

// 添加密度估计
function addDensityEstimation(options) {
  // 这里可以添加核密度估计或2D直方图
  // 简化版：添加轮廓线
  if (!options.series || options.series.length === 0) return

  // 示例：添加简单的轮廓线
  options.series.push({
    name: '密度估计',
    type: 'line',
    data: [],
    lineStyle: {
      color: 'rgba(102, 204, 51, 0.3)',
      width: 1
    },
    areaStyle: {
      color: 'rgba(102, 204, 51, 0.1)'
    },
    symbol: 'none'
  })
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

  // 如果是散点点击，触发特有事件
  if (params.componentType === 'series' && params.seriesType === 'scatter') {
    const pointData = params.data
    const metricX = props.metrics[0]
    const metricY = props.metrics[1]

    emit('metric-pair-selected', {
      metricX,
      metricY,
      pointData,
      params
    })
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

function getRegressionLines() {
  return regressionLines.value
}

function getClusters() {
  return clusters.value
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
  getRegressionLines,
  getClusters,
  getFormattedData: () => formattedData.value
})
</script>

<style scoped>
/* 散点图矩阵特有样式 */
.scatter-matrix-chart {
  position: relative;
}

.scatter-matrix-chart ::v-deep(.base-chart) {
  transition: all 0.3s ease;
}

.scatter-matrix-chart ::v-deep(.chart-loading) {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

.scatter-matrix-chart ::v-deep(.chart-error) {
  background: linear-gradient(135deg, #ffeaea 0%, #ffcccc 100%);
}

/* 相关性标签样式 */
.correlation-label {
  font-size: 10px;
  fill: #666;
  text-anchor: middle;
  dominant-baseline: middle;
}

.regression-line {
  stroke: #ffa726;
  stroke-width: 2;
  stroke-dasharray: 5, 5;
  fill: none;
}
</style>