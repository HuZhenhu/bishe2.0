/**
 * 医疗专用图表组件库
 * 导出所有医疗健康数据分析相关的图表组件
 */

// 导入图表组件
import TrendAnalysisChart from './TrendAnalysisChart.vue'
import BoxplotChart from './BoxplotChart.vue'
import ScatterMatrixChart from './ScatterMatrixChart.vue'
import RadarChart from './RadarChart.vue'
import HeatmapChart from './HeatmapChart.vue'

// 导入工具和主题
import {
  medicalTheme,
  medicalMetricsConfig,
  chartTypeConfig,
  registerMedicalTheme,
  getMetricConfig,
  getMetricDisplayName,
  getMetricUnit,
  getValueColor
} from '../themes/medical-theme'

import {
  formatMedicalData,
  formatMedicalTime,
  generateTrendChartOptions,
  generateBoxplotOptions,
  generateScatterMatrixOptions,
  generateRadarOptions,
  generateHeatmapOptions,
  calculateStatistics,
  detectOutliers
} from '../utils/chart-utils'

// 导出所有组件
export {
  // 医疗专用图表组件
  TrendAnalysisChart,
  BoxplotChart,
  ScatterMatrixChart,
  RadarChart,
  HeatmapChart,

  // 主题和配置
  medicalTheme,
  medicalMetricsConfig,
  chartTypeConfig,
  registerMedicalTheme,
  getMetricConfig,
  getMetricDisplayName,
  getMetricUnit,
  getValueColor,

  // 工具函数
  formatMedicalData,
  formatMedicalTime,
  generateTrendChartOptions,
  generateBoxplotOptions,
  generateScatterMatrixOptions,
  generateRadarOptions,
  generateHeatmapOptions,
  calculateStatistics,
  detectOutliers
}

// 默认导出（按需导入）
export default {
  // 组件
  TrendAnalysisChart,
  BoxplotChart,
  ScatterMatrixChart,
  RadarChart,
  HeatmapChart,

  // 主题
  medicalTheme,
  medicalMetricsConfig,
  chartTypeConfig,

  // 工具函数
  formatMedicalData,
  formatMedicalTime,
  calculateStatistics,
  detectOutliers,

  // 安装函数（Vue插件）
  install(app) {
    // 注册全局组件
    app.component('TrendAnalysisChart', TrendAnalysisChart)
    app.component('BoxplotChart', BoxplotChart)
    app.component('ScatterMatrixChart', ScatterMatrixChart)
    app.component('RadarChart', RadarChart)
    app.component('HeatmapChart', HeatmapChart)

    // 注册全局属性
    app.config.globalProperties.$medicalCharts = {
      theme: medicalTheme,
      config: medicalMetricsConfig,
      utils: {
        formatMedicalData,
        formatMedicalTime,
        calculateStatistics,
        detectOutliers
      }
    }
  }
}

// 类型定义提示（用于TypeScript项目）
/**
 * @typedef {Object} MedicalChartOptions
 * @property {string} [theme] - 主题名称
 * @property {boolean} [showNormalRange] - 是否显示正常范围
 * @property {boolean} [showLegend] - 是否显示图例
 * @property {boolean} [showTooltip] - 是否显示工具提示
 */

/**
 * @typedef {Object} MedicalMetricData
 * @property {string} metric - 指标名称
 * @property {number} value - 指标值
 * @property {string} [unit] - 单位
 * @property {string} [time] - 时间戳
 * @property {string} [category] - 分类
 */