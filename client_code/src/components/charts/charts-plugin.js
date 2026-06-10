/**
 * 图表组件库 Vue 插件
 * 提供全局注册和配置功能
 */

import BaseChart from './base/BaseChart.vue'
import ChartContainer from './base/ChartContainer.vue'
import ChartLoader from './base/ChartLoader.vue'

import {
  TrendAnalysisChart,
  BoxplotChart,
  ScatterMatrixChart,
  RadarChart,
  HeatmapChart,
  registerMedicalTheme,
  medicalMetricsConfig,
  getMetricConfig,
  getMetricDisplayName,
  getMetricUnit,
  getValueColor,
  formatMedicalData,
  formatMedicalTime,
  calculateStatistics,
  detectOutliers
} from './medical'

// 插件安装函数
const ChartsPlugin = {
  install(app, options = {}) {
    const {
      registerMedicalTheme: registerTheme = true,
      theme = 'medical',
      prefix = ''
    } = options

    // 组件名称（可添加前缀）
    const componentNames = {
      BaseChart: `${prefix}BaseChart`,
      ChartContainer: `${prefix}ChartContainer`,
      ChartLoader: `${prefix}ChartLoader`,
      TrendAnalysisChart: `${prefix}TrendAnalysisChart`,
      BoxplotChart: `${prefix}BoxplotChart`,
      ScatterMatrixChart: `${prefix}ScatterMatrixChart`,
      RadarChart: `${prefix}RadarChart`,
      HeatmapChart: `${prefix}HeatmapChart`
    }

    // 注册基础组件
    app.component(componentNames.BaseChart, BaseChart)
    app.component(componentNames.ChartContainer, ChartContainer)
    app.component(componentNames.ChartLoader, ChartLoader)

    // 注册医疗专用组件
    app.component(componentNames.TrendAnalysisChart, TrendAnalysisChart)
    app.component(componentNames.BoxplotChart, BoxplotChart)
    app.component(componentNames.ScatterMatrixChart, ScatterMatrixChart)
    app.component(componentNames.RadarChart, RadarChart)
    app.component(componentNames.HeatmapChart, HeatmapChart)

    // 注册医疗主题（如果需要）
    if (registerTheme) {
      try {
        // 动态导入echarts，避免包体积过大
        const echarts = require('echarts')
        if (echarts) {
          registerMedicalTheme(echarts)
          console.log('医疗主题注册成功')
        }
      } catch (error) {
        console.warn('无法自动注册医疗主题，请手动注册:', error)
      }
    }

    // 注册全局属性
    app.config.globalProperties.$charts = {
      // 主题相关
      theme,

      // 医疗配置
      medical: {
        config: medicalMetricsConfig,
        getMetricConfig,
        getMetricDisplayName,
        getMetricUnit,
        getValueColor
      },

      // 工具函数
      utils: {
        formatMedicalData,
        formatMedicalTime,
        calculateStatistics,
        detectOutliers
      },

      // 组件引用（按需使用）
      components: componentNames
    }

    // 注册全局方法（可选）
    app.provide('medicalCharts', {
      config: medicalMetricsConfig,
      utils: {
        formatMedicalData,
        calculateStatistics
      }
    })

    // 注册全局混入（可选）
    app.mixin({
      created() {
        // 可以在所有组件中访问图表工具
        this.$medicalCharts = app.config.globalProperties.$charts
      }
    })
  }
}

// 插件配置类型
/**
 * @typedef {Object} ChartsPluginOptions
 * @property {boolean} [registerMedicalTheme=true] - 是否自动注册医疗主题
 * @property {string} [theme='medical'] - 默认主题
 * @property {string} [prefix=''] - 组件名称前缀
 */

// 导出插件
export default ChartsPlugin

// 导出安装函数，便于手动安装
export function installCharts(app, options) {
  ChartsPlugin.install(app, options)
}

// 导出配置获取函数
export function getChartsConfig() {
  return {
    version: '1.0.0',
    components: {
      BaseChart: '基础图表组件',
      ChartContainer: '图表容器组件',
      ChartLoader: '图表加载器',
      TrendAnalysisChart: '趋势分析图',
      BoxplotChart: '箱线图',
      ScatterMatrixChart: '散点图矩阵',
      RadarChart: '雷达图',
      HeatmapChart: '热力图'
    },
    features: [
      '医疗专用主题配色',
      '指标正常范围标注',
      '异常值检测',
      '趋势分析',
      '相关性分析',
      '多维评估'
    ]
  }
}