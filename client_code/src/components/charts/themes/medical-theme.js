/**
 * 医疗健康数据可视化主题配置
 * 专门为医疗健康数据分析设计的ECharts主题
 */

export const medicalTheme = {
  // 颜色配置 - 医疗专用配色方案
  color: [
    '#2E93FF', // 主蓝色 - 血压相关
    '#66CC33', // 健康绿 - 正常范围
    '#FF6B6B', // 警示红 - 异常/高风险
    '#FFA726', // 警告橙 - 警告/中风险
    '#9C27B0', // 紫色 - 特殊指标
    '#00BCD4', // 青色 - 血糖相关
    '#8BC34A', // 浅绿 - 健康状态
    '#FF9800', // 橙色 - 血脂相关
    '#607D8B', // 蓝灰 - 中性指标
    '#E91E63', // 粉红 - 心率相关
  ],

  // 渐变颜色配置
  gradientColor: {
    // 血压正常范围渐变
    bloodPressureNormal: [
      { offset: 0, color: '#4CAF50' },   // 正常下限 - 绿色
      { offset: 0.5, color: '#FFC107' }, // 临界值 - 黄色
      { offset: 1, color: '#F44336' }    // 正常上限 - 红色
    ],
    // 血糖渐变
    bloodSugar: [
      { offset: 0, color: '#4CAF50' },   // 低血糖范围 - 绿色
      { offset: 0.6, color: '#FFC107' }, // 正常范围 - 黄色
      { offset: 1, color: '#F44336' }    // 高血糖范围 - 红色
    ],
    // 风险等级渐变
    riskLevel: [
      { offset: 0, color: '#4CAF50' },   // 低风险 - 绿色
      { offset: 0.5, color: '#FFC107' }, // 中风险 - 黄色
      { offset: 1, color: '#F44336' }    // 高风险 - 红色
    ]
  },

  // 图表通用配置
  backgroundColor: 'rgba(255, 255, 255, 0.9)',
  textStyle: {
    fontFamily: '"Helvetica Neue", Arial, "PingFang SC", "Microsoft YaHei", sans-serif',
    fontSize: 12,
    color: '#333'
  },

  // 标题配置
  title: {
    textStyle: {
      fontSize: 18,
      fontWeight: 'bold',
      color: '#2C3E50'
    },
    subtextStyle: {
      fontSize: 14,
      color: '#7F8C8D'
    },
    left: 'center',
    padding: [10, 0, 20, 0]
  },

  // 图例配置
  legend: {
    textStyle: {
      fontSize: 12,
      color: '#333'
    },
    itemWidth: 25,
    itemHeight: 14,
    itemGap: 10,
    top: 'bottom',
    type: 'scroll'
  },

  // 网格配置
  grid: {
    left: '3%',
    right: '4%',
    bottom: '15%',
    containLabel: true
  },

  // 坐标轴配置
  axisLine: {
    lineStyle: {
      color: '#B0BEC5',
      width: 1
    }
  },
  axisTick: {
    lineStyle: {
      color: '#B0BEC5'
    }
  },
  axisLabel: {
    textStyle: {
      color: '#546E7A',
      fontSize: 11
    }
  },
  splitLine: {
    lineStyle: {
      color: '#ECEFF1',
      width: 1,
      type: 'dashed'
    }
  },

  // 工具提示配置
  tooltip: {
    backgroundColor: 'rgba(255, 255, 255, 0.95)',
    borderColor: '#E0E0E0',
    borderWidth: 1,
    textStyle: {
      color: '#333',
      fontSize: 12
    },
    extraCssText: 'box-shadow: 0 2px 12px 0 rgba(0,0,0,0.1); padding: 8px;'
  },

  // 数据区域缩放
  dataZoom: {
    backgroundColor: 'rgba(255, 255, 255, 0.8)',
    dataBackgroundColor: 'rgba(236, 239, 241, 0.5)',
    fillerColor: 'rgba(46, 147, 255, 0.2)',
    handleColor: '#2E93FF',
    handleSize: '100%',
    textStyle: {
      color: '#333'
    }
  },

  // 视觉映射配置
  visualMap: {
    textStyle: {
      color: '#333'
    }
  },

  // 系列通用配置
  series: {
    // 折线图配置
    line: {
      symbol: 'circle',
      symbolSize: 6,
      lineStyle: {
        width: 3,
        shadowColor: 'rgba(0, 0, 0, 0.1)',
        shadowBlur: 4,
        shadowOffsetY: 2
      },
      itemStyle: {
        borderWidth: 2,
        borderColor: '#fff'
      },
      areaStyle: {
        opacity: 0.1
      }
    },
    // 柱状图配置
    bar: {
      barWidth: '70%',
      itemStyle: {
        barBorderRadius: [2, 2, 0, 0]
      }
    },
    // 散点图配置
    scatter: {
      symbolSize: 8,
      itemStyle: {
        borderWidth: 1,
        borderColor: '#fff'
      }
    },
    // 箱线图配置
    boxplot: {
      itemStyle: {
        borderWidth: 2,
        borderColor: '#333'
      }
    },
    // 雷达图配置
    radar: {
      symbolSize: 6,
      lineStyle: {
        width: 2
      },
      areaStyle: {
        opacity: 0.1
      }
    },
    // 热力图配置
    heatmap: {
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }
  },

  // 动画配置
  animation: true,
  animationDuration: 1000,
  animationEasing: 'cubicOut',
  animationDelay: function (idx) {
    return idx * 100;
  }
};

/**
 * 医疗指标特定配置
 */
export const medicalMetricsConfig = {
  // 血压指标配置
  bloodPressure: {
    normalRange: {
      systolic: { min: 90, max: 140 },  // 收缩压正常范围
      diastolic: { min: 60, max: 90 }   // 舒张压正常范围
    },
    colors: {
      systolic: '#2E93FF',    // 收缩压 - 蓝色
      diastolic: '#66CC33',   // 舒张压 - 绿色
      abnormal: '#FF6B6B'     // 异常值 - 红色
    },
    thresholds: {
      hypertensionStage1: { systolic: 140, diastolic: 90 },
      hypertensionStage2: { systolic: 160, diastolic: 100 }
    }
  },

  // 血糖指标配置
  bloodSugar: {
    normalRange: {
      fasting: { min: 3.9, max: 6.1 },     // 空腹血糖
      postprandial: { min: 4.4, max: 7.8 } // 餐后2小时
    },
    colors: {
      normal: '#66CC33',      // 正常 - 绿色
      prediabetes: '#FFA726', // 糖尿病前期 - 橙色
      diabetes: '#FF6B6B'     // 糖尿病 - 红色
    },
    thresholds: {
      prediabetes: { fasting: 6.1, postprandial: 7.8 },
      diabetes: { fasting: 7.0, postprandial: 11.1 }
    }
  },

  // 血脂指标配置
  bloodLipid: {
    normalRange: {
      cholesterol: { min: 0, max: 200 },   // 总胆固醇
      triglyceride: { min: 0, max: 150 },  // 甘油三酯
      hdl: { min: 40, max: 60 },           // 高密度脂蛋白
      ldl: { min: 0, max: 100 }            // 低密度脂蛋白
    },
    colors: {
      cholesterol: '#FF9800',  // 总胆固醇 - 橙色
      triglyceride: '#9C27B0', // 甘油三酯 - 紫色
      hdl: '#4CAF50',          // 高密度脂蛋白 - 绿色
      ldl: '#F44336'           // 低密度脂蛋白 - 红色
    }
  },

  // 心率指标配置
  heartRate: {
    normalRange: { min: 60, max: 100 },
    colors: {
      normal: '#66CC33',    // 正常 - 绿色
      bradycardia: '#2E93FF', // 心动过缓 - 蓝色
      tachycardia: '#FF6B6B'  // 心动过速 - 红色
    },
    thresholds: {
      bradycardia: 60,
      tachycardia: 100
    }
  },

  // BMI指标配置
  bmi: {
    categories: [
      { range: [0, 18.5], label: '偏瘦', color: '#2E93FF' },
      { range: [18.5, 24], label: '正常', color: '#66CC33' },
      { range: [24, 28], label: '超重', color: '#FFA726' },
      { range: [28, 32], label: '肥胖', color: '#FF6B6B' },
      { range: [32, Infinity], label: '重度肥胖', color: '#9C27B0' }
    ]
  }
};

/**
 * 医疗图表类型配置
 */
export const chartTypeConfig = {
  // 趋势分析图配置
  trendAnalysis: {
    defaultMetrics: ['blood_pressure', 'blood_sugar', 'heart_rate'],
    timeRangeOptions: [
      { value: '7d', label: '近7天' },
      { value: '30d', label: '近30天' },
      { value: '90d', label: '近90天' },
      { value: '180d', label: '近半年' },
      { value: '365d', label: '近一年' },
      { value: 'all', label: '全部' }
    ],
    granularityOptions: [
      { value: 'hour', label: '小时' },
      { value: 'day', label: '天' },
      { value: 'week', label: '周' },
      { value: 'month', label: '月' }
    ]
  },

  // 箱线图配置
  boxplot: {
    defaultMetrics: ['blood_pressure', 'blood_sugar', 'heart_rate', 'bmi'],
    showOutliers: true,
    whiskerType: 'min/max' // 或 'percentile'
  },

  // 散点图矩阵配置
  scatterMatrix: {
    defaultMetrics: ['systolic', 'diastolic', 'blood_sugar', 'heart_rate', 'bmi'],
    correlationMethod: 'pearson', // pearson, spearman, kendall
    showRegressionLine: true
  },

  // 雷达图配置
  radar: {
    defaultDimensions: [
      'blood_pressure', 'blood_sugar', 'heart_rate', 'bmi',
      'cholesterol', 'physical_activity', 'sleep_quality'
    ],
    maxValue: 100,
    shape: 'polygon' // polygon, circle
  },

  // 热力图配置
  heatmap: {
    colorScale: 'viridis', // viridis, plasma, inferno, magma, cividis
    showValues: true
  }
};

/**
 * 注册ECharts主题
 * @param {object} echarts - ECharts实例
 */
export function registerMedicalTheme(echarts) {
  if (!echarts) {
    console.warn('ECharts实例未提供，无法注册医疗主题');
    return;
  }

  try {
    echarts.registerTheme('medical', medicalTheme);
    console.log('医疗主题注册成功');
  } catch (error) {
    console.error('注册医疗主题失败:', error);
  }
}

/**
 * 获取指标配置
 * @param {string} metric - 指标名称
 * @returns {object} 指标配置
 */
export function getMetricConfig(metric) {
  const configs = {
    blood_pressure: medicalMetricsConfig.bloodPressure,
    blood_sugar: medicalMetricsConfig.bloodSugar,
    blood_lipid: medicalMetricsConfig.bloodLipid,
    heart_rate: medicalMetricsConfig.heartRate,
    bmi: medicalMetricsConfig.bmi,
    systolic: medicalMetricsConfig.bloodPressure,
    diastolic: medicalMetricsConfig.bloodPressure,
    cholesterol: medicalMetricsConfig.bloodLipid,
    triglyceride: medicalMetricsConfig.bloodLipid,
    hdl: medicalMetricsConfig.bloodLipid,
    ldl: medicalMetricsConfig.bloodLipid
  };

  return configs[metric] || {};
}

/**
 * 获取指标显示名称
 * @param {string} metric - 指标标识
 * @returns {string} 显示名称
 */
export function getMetricDisplayName(metric) {
  const nameMap = {
    blood_pressure: '血压',
    systolic: '收缩压',
    diastolic: '舒张压',
    blood_sugar: '血糖',
    heart_rate: '心率',
    bmi: 'BMI指数',
    cholesterol: '总胆固醇',
    triglyceride: '甘油三酯',
    hdl: '高密度脂蛋白',
    ldl: '低密度脂蛋白',
    weight: '体重',
    height: '身高',
    temperature: '体温',
    spo2: '血氧饱和度'
  };

  return nameMap[metric] || metric;
}

/**
 * 获取指标单位
 * @param {string} metric - 指标标识
 * @returns {string} 单位
 */
export function getMetricUnit(metric) {
  const unitMap = {
    blood_pressure: 'mmHg',
    systolic: 'mmHg',
    diastolic: 'mmHg',
    blood_sugar: 'mmol/L',
    heart_rate: '次/分钟',
    bmi: 'kg/m²',
    cholesterol: 'mg/dL',
    triglyceride: 'mg/dL',
    hdl: 'mg/dL',
    ldl: 'mg/dL',
    weight: 'kg',
    height: 'cm',
    temperature: '°C',
    spo2: '%'
  };

  return unitMap[metric] || '';
}

/**
 * 根据指标值获取状态颜色
 * @param {string} metric - 指标标识
 * @param {number} value - 指标值
 * @returns {string} 颜色代码
 */
export function getValueColor(metric, value) {
  const config = getMetricConfig(metric);

  if (!config || !config.normalRange) {
    return '#333'; // 默认颜色
  }

  const { normalRange, thresholds } = config;

  // 检查是否在正常范围内
  if (normalRange.min !== undefined && normalRange.max !== undefined) {
    if (value >= normalRange.min && value <= normalRange.max) {
      return config.colors?.normal || '#66CC33';
    } else if (value < normalRange.min) {
      return config.colors?.low || '#2E93FF';
    } else {
      return config.colors?.high || '#FF6B6B';
    }
  }

  return '#333';
}

export default {
  medicalTheme,
  medicalMetricsConfig,
  chartTypeConfig,
  registerMedicalTheme,
  getMetricConfig,
  getMetricDisplayName,
  getMetricUnit,
  getValueColor
};