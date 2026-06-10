/**
 * 图表组件库 - 主入口文件
 * 导出所有图表组件、工具和主题
 */

// 基础组件
export { BaseChart, ChartContainer, ChartLoader } from './base'

// 医疗专用图表组件
export {
  TrendAnalysisChart,
  BoxplotChart,
  ScatterMatrixChart,
  RadarChart,
  HeatmapChart,
  medicalTheme,
  medicalMetricsConfig,
  chartTypeConfig,
  registerMedicalTheme,
  getMetricConfig,
  getMetricDisplayName,
  getMetricUnit,
  getValueColor,
  formatMedicalData,
  formatMedicalTime,
  calculateStatistics,
  detectOutliers
} from './medical'

// 主题工具
export { medicalTheme as medicalThemeFull } from './themes/medical-theme'

// 工具函数
export {
  generateTrendChartOptions,
  generateBoxplotOptions,
  generateScatterMatrixOptions,
  generateRadarOptions,
  generateHeatmapOptions
} from './utils/chart-utils'

// 默认导出（Vue插件）
import ChartsPlugin from './charts-plugin'
export default ChartsPlugin

// 版本信息
export const VERSION = '1.0.0'
export const LAST_UPDATED = '2026-04-16'