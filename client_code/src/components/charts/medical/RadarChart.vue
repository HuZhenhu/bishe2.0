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

    <!-- 维度选择器插槽 -->
    <template v-if="$slots.dimensionSelector" #dimensionSelector>
      <slot name="dimensionSelector"></slot>
    </template>
  </BaseChart>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import BaseChart from '../base/BaseChart.vue'
import { formatMedicalData, generateRadarOptions } from '../utils/chart-utils'
import { registerMedicalTheme, getMetricConfig, getMetricDisplayName, getMetricUnit } from '../themes/medical-theme'
import * as echarts from 'echarts'

// Props定义
const props = defineProps({
  // 数据相关
  data: {
    type: [Array, Object],
    default: () => ({})
  },
  // 维度列表
  dimensions: {
    type: Array,
    default: () => []
  },
  // 数据类型
  dataType: {
    type: String,
    default: 'radar', // radar, multi_dimensional
    validator: (value) => ['radar', 'multi_dimensional', 'spider'].includes(value)
  },
  // 分组字段
  groupField: {
    type: String,
    default: 'category'
  },
  // 最大值
  maxValue: {
    type: Number,
    default: 100
  },
  // 最小值
  minValue: {
    type: Number,
    default: 0
  },
  // 是否显示参考线
  showReferenceLines: {
    type: Boolean,
    default: true
  },
  // 是否显示区域
  showArea: {
    type: Boolean,
    default: true
  },
  // 是否显示数值
  showValues: {
    type: Boolean,
    default: true
  },
  // 雷达图形状
  shape: {
    type: String,
    default: 'polygon', // polygon, circle
    validator: (value) => ['polygon', 'circle'].includes(value)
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
  // 雷达图样式
  lineWidth: {
    type: Number,
    default: 2
  },
  areaOpacity: {
    type: Number,
    default: 0.1
  },
  symbolSize: {
    type: Number,
    default: 4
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

  // 雷达图特有事件
  'dimension-score',
  'profile-comparison',
  'strength-weakness',
  'dimension-click',

  // 工具栏事件
  'export-chart',
  'print-chart',
  'save-chart',
  'refresh-chart',

  // 维度选择事件
  'dimensions-change'
])

// 响应式引用
const baseChartRef = ref(null)
const chartInstance = ref(null)
const formattedData = ref({})
const dimensionScores = ref({})
const strengths = ref([])
const weaknesses = ref([])

// 计算属性
const chartOptions = computed(() => {
  const options = generateRadarOptions(formattedData.value, {
    title: props.title || getChartTitle(),
    dimensions: props.dimensions,
    maxValue: props.maxValue
  })

  // 自定义配置
  if (!props.showLegend) {
    options.legend = { show: false }
  }

  if (!props.showTooltip) {
    options.tooltip = { show: false }
  }

  // 雷达图形状
  if (options.radar) {
    options.radar.shape = props.shape

    // 参考线配置
    if (props.showReferenceLines) {
      options.radar.splitNumber = 5
      options.radar.splitArea = {
        show: true,
        areaStyle: {
          color: ['rgba(180, 180, 180, 0.1)', 'rgba(180, 180, 180, 0.05)']
        }
      }
    } else {
      options.radar.splitArea = { show: false }
    }
  }

  // 系列样式配置
  if (options.series && options.series.length > 0) {
    options.series.forEach(series => {
      if (series.type === 'radar') {
        series.lineStyle = {
          width: props.lineWidth
        }

        series.symbolSize = props.symbolSize

        if (props.showArea) {
          series.areaStyle = {
            opacity: props.areaOpacity
          }
        } else {
          series.areaStyle = { opacity: 0 }
        }

        // 显示数值标签
        if (props.showValues) {
          series.label = {
            show: true,
            formatter: function(params) {
              return params.value
            },
            fontSize: 11
          }
        }
      }
    })
  }

  // 添加参考值
  if (props.showReferenceLines) {
    addReferenceValues(options)
  }

  // 添加强弱分析
  addStrengthWeaknessAnalysis(options)

  return options
})

// 获取图表标题
function getChartTitle() {
  if (props.dimensions && props.dimensions.length > 0) {
    const dimensionNames = props.dimensions.slice(0, 3).map(d => getMetricDisplayName(d)).join(', ')
    return `${dimensionNames}${props.dimensions.length > 3 ? '...' : ''} 多维评估`
  }
  return '健康多维评估雷达图'
}

// 格式化数据
function formatData() {
  try {
    formattedData.value = formatMedicalData(props.data, {
      dataType: props.dataType,
      dimensions: props.dimensions
    })

    // 计算维度得分
    calculateDimensionScores()

    // 分析强弱项
    analyzeStrengthsWeaknesses()
  } catch (error) {
    console.error('雷达图数据格式化失败:', error)
    formattedData.value = {
      radarData: [],
      dimensions: props.dimensions
    }
  }
}

// 计算维度得分
function calculateDimensionScores() {
  if (!props.data || (Array.isArray(props.data) && props.data.length === 0)) {
    dimensionScores.value = {}
    return
  }

  if (props.dimensions.length === 0) {
    dimensionScores.value = {}
    return
  }

  const scores = {}

  // 如果是数组数据
  if (Array.isArray(props.data)) {
    // 按分组计算
    const groups = {}

    props.data.forEach(item => {
      const group = item[props.groupField] || item.category || 'default'
      if (!groups[group]) {
        groups[group] = []
      }
      groups[group].push(item)
    })

    // 计算每个组的维度得分
    Object.entries(groups).forEach(([group, items]) => {
      const groupScores = {}

      props.dimensions.forEach(dimension => {
        const values = items
          .map(item => item[dimension])
          .filter(value => !isNaN(value) && value !== null)

        if (values.length > 0) {
          const average = values.reduce((sum, val) => sum + val, 0) / values.length
          groupScores[dimension] = {
            value: average,
            normalized: normalizeValue(dimension, average),
            count: values.length,
            min: Math.min(...values),
            max: Math.max(...values)
          }
        }
      })

      scores[group] = groupScores
    })
  } else if (typeof props.data === 'object') {
    // 如果是对象数据
    Object.entries(props.data).forEach(([group, groupData]) => {
      if (typeof groupData === 'object') {
        const groupScores = {}

        props.dimensions.forEach(dimension => {
          const value = groupData[dimension]
          if (!isNaN(value) && value !== null) {
            groupScores[dimension] = {
              value: value,
              normalized: normalizeValue(dimension, value),
              count: 1,
              min: value,
              max: value
            }
          }
        })

        scores[group] = groupScores
      }
    })
  }

  dimensionScores.value = scores
  emit('dimension-score', scores)
}

// 归一化值到0-100范围
function normalizeValue(dimension, value) {
  // 获取指标配置
  const config = getMetricConfig(dimension)
  if (config && config.normalRange) {
    const { normalRange } = config

    if (normalRange.min !== undefined && normalRange.max !== undefined) {
      // 基于正常范围归一化
      const normalized = ((value - normalRange.min) / (normalRange.max - normalRange.min)) * 100
      return Math.min(Math.max(normalized, 0), 100) // 限制在0-100之间
    }
  }

  // 默认归一化（基于props的minValue和maxValue）
  const normalized = ((value - props.minValue) / (props.maxValue - props.minValue)) * 100
  return Math.min(Math.max(normalized, 0), 100)
}

// 分析强弱项
function analyzeStrengthsWeaknesses() {
  if (!dimensionScores.value || Object.keys(dimensionScores.value).length === 0) {
    strengths.value = []
    weaknesses.value = []
    return
  }

  // 分析第一个组（通常是主要评估对象）
  const firstGroup = Object.keys(dimensionScores.value)[0]
  const scores = dimensionScores.value[firstGroup]

  if (!scores) {
    strengths.value = []
    weaknesses.value = []
    return
  }

  const strengthThreshold = 70 // 强项阈值
  const weaknessThreshold = 30 // 弱项阈值

  const strengthsList = []
  const weaknessesList = []

  Object.entries(scores).forEach(([dimension, score]) => {
    const normalized = score.normalized || score.value

    if (normalized >= strengthThreshold) {
      strengthsList.push({
        dimension,
        score: normalized,
        rawValue: score.value,
        displayName: getMetricDisplayName(dimension)
      })
    } else if (normalized <= weaknessThreshold) {
      weaknessesList.push({
        dimension,
        score: normalized,
        rawValue: score.value,
        displayName: getMetricDisplayName(dimension)
      })
    }
  })

  // 按得分排序
  strengthsList.sort((a, b) => b.score - a.score)
  weaknessesList.sort((a, b) => a.score - b.score)

  strengths.value = strengthsList
  weaknesses.value = weaknessesList

  emit('strength-weakness', {
    strengths: strengthsList,
    weaknesses: weaknessesList,
    group: firstGroup
  })
}

// 添加参考值
function addReferenceValues(options) {
  if (!options.series || options.series.length === 0) return
  if (!options.radar || !options.radar.indicator) return

  // 添加正常范围参考线
  const referenceSeries = {
    name: '正常范围',
    type: 'radar',
    data: [{
      value: options.radar.indicator.map(() => 70), // 正常范围参考值
      name: '正常范围',
      lineStyle: {
        type: 'dashed',
        color: '#66CC33',
        width: 1
      },
      areaStyle: {
        color: 'rgba(102, 204, 51, 0.05)'
      },
      symbol: 'none'
    }],
    silent: true
  }

  options.series.push(referenceSeries)

  // 添加优秀参考线
  const excellentSeries = {
    name: '优秀水平',
    type: 'radar',
    data: [{
      value: options.radar.indicator.map(() => 90),
      name: '优秀水平',
      lineStyle: {
        type: 'dashed',
        color: '#2E93FF',
        width: 1
      },
      symbol: 'none'
    }],
    silent: true
  }

  options.series.push(excellentSeries)
}

// 添加强弱分析
function addStrengthWeaknessAnalysis(options) {
  if (!options.series || options.series.length === 0) return
  if (!options.radar || !options.radar.indicator) return

  // 在雷达图上标注强弱项
  if (strengths.value.length > 0 || weaknesses.value.length > 0) {
    const annotations = []

    // 标注强项
    strengths.value.forEach(strength => {
      const dimensionIndex = props.dimensions.indexOf(strength.dimension)
      if (dimensionIndex !== -1) {
        annotations.push({
          type: 'text',
          position: getRadarPosition(dimensionIndex, 105), // 在雷达图外侧
          style: {
            text: `👍 ${strength.displayName}`,
            fontSize: 10,
            fill: '#66CC33',
            fontWeight: 'bold'
          }
        })
      }
    })

    // 标注弱项
    weaknesses.value.forEach(weakness => {
      const dimensionIndex = props.dimensions.indexOf(weakness.dimension)
      if (dimensionIndex !== -1) {
        annotations.push({
          type: 'text',
          position: getRadarPosition(dimensionIndex, 105),
          style: {
            text: `⚠️ ${weakness.displayName}`,
            fontSize: 10,
            fill: '#FF6B6B',
            fontWeight: 'bold'
          }
        })
      }
    })

    // 添加注释到图表
    if (annotations.length > 0) {
      options.graphic = annotations
    }
  }
}

// 获取雷达图坐标位置
function getRadarPosition(dimensionIndex, radius) {
  const indicatorCount = props.dimensions.length
  const angle = (dimensionIndex / indicatorCount) * Math.PI * 2 - Math.PI / 2

  const x = 50 + radius * Math.cos(angle)
  const y = 50 + radius * Math.sin(angle)

  return [x + '%', y + '%']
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

  // 如果是维度点击，触发特有事件
  if (params.componentType === 'radar') {
    const dimensionIndex = params.dataIndex
    const dimension = props.dimensions[dimensionIndex]

    if (dimension) {
      emit('dimension-click', {
        dimension,
        dimensionIndex,
        value: params.value,
        seriesName: params.seriesName,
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

  // 触发配置文件比较
  if (Object.keys(params.selected).length >= 2) {
    const selectedGroups = Object.entries(params.selected)
      .filter(([_, selected]) => selected)
      .map(([group]) => group)

    if (selectedGroups.length >= 2) {
      compareProfiles(selectedGroups)
    }
  }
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

// 比较配置文件
function compareProfiles(groups) {
  if (groups.length < 2) return

  const comparisons = []

  for (let i = 0; i < groups.length; i++) {
    for (let j = i + 1; j < groups.length; j++) {
      const group1 = groups[i]
      const group2 = groups[j]

      const scores1 = dimensionScores.value[group1]
      const scores2 = dimensionScores.value[group2]

      if (scores1 && scores2) {
        const comparison = {
          group1,
          group2,
          differences: []
        }

        props.dimensions.forEach(dimension => {
          const score1 = scores1[dimension]?.normalized || scores1[dimension]?.value || 0
          const score2 = scores2[dimension]?.normalized || scores2[dimension]?.value || 0
          const diff = score2 - score1

          comparison.differences.push({
            dimension,
            diff,
            score1,
            score2,
            displayName: getMetricDisplayName(dimension)
          })
        })

        // 找出最大差异
        comparison.differences.sort((a, b) => Math.abs(b.diff) - Math.abs(a.diff))
        comparison.maxDifference = comparison.differences[0]

        comparisons.push(comparison)
      }
    }
  }

  emit('profile-comparison', comparisons)
  return comparisons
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

function getDimensionScores() {
  return dimensionScores.value
}

function getStrengths() {
  return strengths.value
}

function getWeaknesses() {
  return weaknesses.value
}

// 监听数据变化
watch(() => props.data, (newData) => {
  formatData()
}, { deep: true })

watch(() => props.dimensions, (newDimensions, oldDimensions) => {
  if (JSON.stringify(newDimensions) !== JSON.stringify(oldDimensions)) {
    formatData()
    emit('dimensions-change', {
      oldDimensions,
      newDimensions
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
  getDimensionScores,
  getStrengths,
  getWeaknesses,
  compareProfiles,
  getFormattedData: () => formattedData.value
})
</script>

<style scoped>
/* 雷达图特有样式 */
.radar-chart {
  position: relative;
}

.radar-chart ::v-deep(.base-chart) {
  transition: all 0.3s ease;
}

.radar-chart ::v-deep(.chart-loading) {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

.radar-chart ::v-deep(.chart-error) {
  background: linear-gradient(135deg, #ffeaea 0%, #ffcccc 100%);
}

/* 雷达图维度标签样式 */
.dimension-label {
  font-size: 11px;
  fill: #666;
  text-anchor: middle;
  dominant-baseline: middle;
}

/* 强弱项标注样式 */
.strength-marker {
  fill: #66cc33;
  font-size: 12px;
}

.weakness-marker {
  fill: #ff6b6b;
  font-size: 12px;
}
</style>