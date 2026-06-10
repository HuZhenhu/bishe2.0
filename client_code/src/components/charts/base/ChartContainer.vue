<template>
  <div class="chart-container" :class="containerClass" :style="containerStyle">
    <!-- 标题栏 -->
    <div v-if="showHeader" class="chart-header">
      <div class="header-left">
        <h3 v-if="title" class="chart-title">{{ title }}</h3>
        <slot name="title">
          <span v-if="!title && $slots.title" class="chart-title-slot">
            <slot name="title" />
          </span>
        </slot>
        <el-tooltip v-if="description" :content="description" placement="top">
          <el-icon class="description-icon"><InfoFilled /></el-icon>
        </el-tooltip>
      </div>
      <div class="header-right">
        <!-- 工具栏 -->
        <div v-if="showToolbar" class="chart-toolbar">
          <!-- 时间范围选择器 -->
          <el-select
            v-if="timeRanges && timeRanges.length > 0"
            v-model="selectedTimeRange"
            size="small"
            class="time-range-selector"
            placeholder="时间范围"
            @change="handleTimeRangeChange"
          >
            <el-option
              v-for="range in timeRanges"
              :key="range.value"
              :label="range.label"
              :value="range.value"
            />
          </el-select>

          <!-- 指标选择器 -->
          <el-select
            v-if="metrics && metrics.length > 0"
            v-model="selectedMetric"
            size="small"
            class="metric-selector"
            placeholder="选择指标"
            @change="handleMetricChange"
          >
            <el-option
              v-for="metric in metrics"
              :key="metric.value"
              :label="metric.label"
              :value="metric.value"
            />
          </el-select>

          <!-- 刷新按钮 -->
          <el-tooltip v-if="showRefresh" content="刷新数据" placement="top">
            <el-button
              type="text"
              size="small"
              :loading="refreshing"
              @click="handleRefresh"
            >
              <el-icon><Refresh /></el-icon>
            </el-button>
          </el-tooltip>

          <!-- 全屏按钮 -->
          <el-tooltip v-if="showFullscreen" content="全屏查看" placement="top">
            <el-button type="text" size="small" @click="handleFullscreen">
              <el-icon><FullScreen /></el-icon>
            </el-button>
          </el-tooltip>

          <!-- 导出按钮 -->
          <el-tooltip v-if="showExport" content="导出图表" placement="top">
            <el-dropdown @command="handleExport" trigger="click">
              <el-button type="text" size="small">
                <el-icon><Download /></el-icon>
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="png">导出为PNG</el-dropdown-item>
                  <el-dropdown-item command="jpg">导出为JPG</el-dropdown-item>
                  <el-dropdown-item command="svg">导出为SVG</el-dropdown-item>
                  <el-dropdown-item command="data" divided>导出数据(CSV)</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </el-tooltip>

          <!-- 设置按钮 -->
          <el-tooltip v-if="showSettings" content="图表设置" placement="top">
            <el-button type="text" size="small" @click="handleSettings">
              <el-icon><Setting /></el-icon>
            </el-button>
          </el-tooltip>

          <!-- 自定义工具栏插槽 -->
          <slot name="toolbar" />
        </div>
      </div>
    </div>

    <!-- 图表主体 -->
    <div class="chart-body" :style="bodyStyle">
      <slot :time-range="selectedTimeRange" :metric="selectedMetric" />
    </div>

    <!-- 图例控制（底部） -->
    <div v-if="showLegend && legendItems && legendItems.length > 0" class="chart-legend">
      <div class="legend-title">图例:</div>
      <div class="legend-items">
        <el-checkbox-group v-model="selectedLegends">
          <el-checkbox
            v-for="item in legendItems"
            :key="item.name"
            :label="item.name"
            :style="{ color: item.color }"
            @change="handleLegendChange"
          >
            {{ item.label || item.name }}
          </el-checkbox>
        </el-checkbox-group>
      </div>
    </div>

    <!-- 设置弹窗 -->
    <el-dialog
      v-model="settingsVisible"
      title="图表设置"
      width="500px"
      destroy-on-close
    >
      <div class="settings-content">
        <slot name="settings" :settings="chartSettings">
          <!-- 默认设置内容 -->
          <el-form :model="chartSettings" label-width="100px">
            <el-form-item label="图表标题">
              <el-input v-model="chartSettings.title" placeholder="输入图表标题" />
            </el-form-item>
            <el-form-item label="显示网格">
              <el-switch v-model="chartSettings.showGrid" />
            </el-form-item>
            <el-form-item label="显示图例">
              <el-switch v-model="chartSettings.showLegend" />
            </el-form-item>
            <el-form-item label="动画效果">
              <el-switch v-model="chartSettings.animation" />
            </el-form-item>
          </el-form>
        </slot>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="settingsVisible = false">取消</el-button>
          <el-button type="primary" @click="saveSettings">保存设置</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import {
  InfoFilled,
  Refresh,
  FullScreen,
  Download,
  Setting
} from '@element-plus/icons-vue'

// Props定义
const props = defineProps({
  // 容器标题
  title: {
    type: String,
    default: ''
  },
  // 描述信息
  description: {
    type: String,
    default: ''
  },
  // 是否显示头部
  showHeader: {
    type: Boolean,
    default: true
  },
  // 是否显示工具栏
  showToolbar: {
    type: Boolean,
    default: true
  },
  // 是否显示刷新按钮
  showRefresh: {
    type: Boolean,
    default: true
  },
  // 是否显示全屏按钮
  showFullscreen: {
    type: Boolean,
    default: true
  },
  // 是否显示导出按钮
  showExport: {
    type: Boolean,
    default: true
  },
  // 是否显示设置按钮
  showSettings: {
    type: Boolean,
    default: true
  },
  // 是否显示图例
  showLegend: {
    type: Boolean,
    default: true
  },
  // 时间范围选项
  timeRanges: {
    type: Array,
    default: () => [
      { label: '近7天', value: '7d' },
      { label: '近30天', value: '30d' },
      { label: '近90天', value: '90d' },
      { label: '全部', value: 'all' }
    ]
  },
  // 指标选项
  metrics: {
    type: Array,
    default: () => []
  },
  // 图例项
  legendItems: {
    type: Array,
    default: () => []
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
  // 主体样式
  bodyStyle: {
    type: [String, Object],
    default: ''
  },
  // 默认时间范围
  defaultTimeRange: {
    type: String,
    default: '30d'
  },
  // 默认指标
  defaultMetric: {
    type: String,
    default: ''
  },
  // 默认图例选择
  defaultLegends: {
    type: Array,
    default: () => []
  },
  // 是否正在刷新
  refreshing: {
    type: Boolean,
    default: false
  }
})

// 定义可触发的事件
const emit = defineEmits([
  'time-range-change',
  'metric-change',
  'refresh',
  'fullscreen',
  'export',
  'settings-change',
  'legend-change'
])

// 响应式状态
const selectedTimeRange = ref(props.defaultTimeRange)
const selectedMetric = ref(props.defaultMetric)
const selectedLegends = ref([...props.defaultLegends])
const settingsVisible = ref(false)

// 图表设置
const chartSettings = ref({
  title: props.title,
  showGrid: true,
  showLegend: true,
  animation: true
})

// 计算属性
const hasTimeRanges = computed(() => props.timeRanges && props.timeRanges.length > 0)
const hasMetrics = computed(() => props.metrics && props.metrics.length > 0)
const hasLegend = computed(() => props.legendItems && props.legendItems.length > 0)

// 处理时间范围变化
const handleTimeRangeChange = (value) => {
  emit('time-range-change', value)
}

// 处理指标变化
const handleMetricChange = (value) => {
  emit('metric-change', value)
}

// 处理刷新
const handleRefresh = () => {
  emit('refresh')
}

// 处理全屏
const handleFullscreen = () => {
  emit('fullscreen')
}

// 处理导出
const handleExport = (command) => {
  emit('export', command)
}

// 处理设置
const handleSettings = () => {
  settingsVisible.value = true
}

// 处理图例变化
const handleLegendChange = () => {
  emit('legend-change', selectedLegends.value)
}

// 保存设置
const saveSettings = () => {
  emit('settings-change', chartSettings.value)
  settingsVisible.value = false
}

// 监听props变化
watch(() => props.defaultTimeRange, (newVal) => {
  selectedTimeRange.value = newVal
})

watch(() => props.defaultMetric, (newVal) => {
  selectedMetric.value = newVal
})

watch(() => props.defaultLegends, (newVal) => {
  selectedLegends.value = [...newVal]
})

// 暴露方法
defineExpose({
  selectedTimeRange,
  selectedMetric,
  selectedLegends,
  handleRefresh,
  handleFullscreen
})
</script>

<style scoped>
.chart-container {
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  background-color: #fff;
  overflow: hidden;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid #e4e7ed;
  background-color: #f5f7fa;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.chart-title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.chart-title-slot {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.description-icon {
  color: #909399;
  cursor: help;
  font-size: 14px;
}

.chart-toolbar {
  display: flex;
  align-items: center;
  gap: 8px;
}

.time-range-selector,
.metric-selector {
  width: 100px;
}

.chart-body {
  padding: 16px;
  min-height: 300px;
}

.chart-legend {
  padding: 12px 16px;
  border-top: 1px solid #e4e7ed;
  background-color: #f9fafc;
  display: flex;
  align-items: center;
  gap: 12px;
}

.legend-title {
  font-size: 14px;
  font-weight: 500;
  color: #606266;
  white-space: nowrap;
}

.legend-items {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.legend-items :deep(.el-checkbox) {
  margin-right: 0;
}

.settings-content {
  padding: 10px 0;
}
</style>
