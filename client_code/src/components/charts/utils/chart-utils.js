/**
 * 医疗健康图表工具函数
 * 提供图表数据处理、格式化、配置生成等实用功能
 */

import * as echarts from 'echarts';
import { medicalTheme, getMetricConfig, getMetricDisplayName, getMetricUnit, getValueColor } from '../themes/medical-theme';

/**
 * 格式化医疗数据为图表可用格式
 * @param {Array|Object} rawData - 原始数据
 * @param {Object} options - 格式化选项
 * @returns {Object} 格式化后的图表数据
 */
export function formatMedicalData(rawData, options = {}) {
  const {
    dataType = 'time_series', // time_series, categorical, correlation, distribution
    metric = '',
    timeField = 'timestamp',
    valueField = 'value',
    groupField = 'category',
    normalRange = null
  } = options;

  if (!rawData || (Array.isArray(rawData) && rawData.length === 0)) {
    return {
      timeline: [],
      seriesData: [],
      categories: []
    };
  }

  switch (dataType) {
    case 'time_series':
      return formatTimeSeriesData(rawData, { metric, timeField, valueField, groupField });

    case 'categorical':
      return formatCategoricalData(rawData, { metric, groupField, valueField });

    case 'correlation':
      return formatCorrelationData(rawData, { metrics: options.metrics });

    case 'distribution':
      return formatDistributionData(rawData, { metric, bins: options.bins });

    default:
      return formatGenericData(rawData, options);
  }
}

/**
 * 格式化时间序列数据
 */
function formatTimeSeriesData(data, options) {
  const { metric, timeField, valueField, groupField } = options;

  // 如果数据已经是数组格式
  if (Array.isArray(data) && data.length > 0) {
    const timeline = [];
    const seriesData = [];
    const groups = new Set();

    // 按时间排序
    const sortedData = [...data].sort((a, b) => {
      const timeA = new Date(a[timeField] || a.time || a.timestamp);
      const timeB = new Date(b[timeField] || b.time || b.timestamp);
      return timeA - timeB;
    });

    // 提取时间线和数据
    sortedData.forEach(item => {
      const timeValue = item[timeField] || item.time || item.timestamp;
      const dataValue = item[valueField] || item.value;
      const groupValue = item[groupField] || item.category || 'default';

      // 格式化时间
      const formattedTime = formatMedicalTime(timeValue);
      timeline.push(formattedTime);

      // 处理分组数据
      if (!groups.has(groupValue)) {
        groups.add(groupValue);
        seriesData.push({
          name: groupValue,
          type: 'line',
          data: []
        });
      }

      // 添加到对应的系列
      const seriesIndex = Array.from(groups).indexOf(groupValue);
      seriesData[seriesIndex].data.push({
        name: formattedTime,
        value: dataValue,
        rawValue: dataValue,
        time: timeValue,
        metric: metric
      });
    });

    return {
      timeline: Array.from(new Set(timeline)), // 去重
      seriesData: seriesData,
      categories: Array.from(groups)
    };
  }

  // 如果是对象格式（如按日期分组）
  return formatObjectTimeSeriesData(data, options);
}

/**
 * 格式化对象格式的时间序列数据
 */
function formatObjectTimeSeriesData(data, options) {
  const { metric } = options;
  const timeline = Object.keys(data).sort();
  const seriesData = [];

  // 检查数据是否包含多个指标
  const firstKey = timeline[0];
  const firstValue = data[firstKey];

  if (typeof firstValue === 'object' && !Array.isArray(firstValue)) {
    // 多指标数据格式：{ date: { metric1: value1, metric2: value2 } }
    const metrics = Object.keys(firstValue);

    metrics.forEach(metricKey => {
      const metricData = {
        name: getMetricDisplayName(metricKey) || metricKey,
        type: 'line',
        data: []
      };

      timeline.forEach(time => {
        const value = data[time][metricKey];
        metricData.data.push({
          name: time,
          value: value,
          rawValue: value,
          time: time,
          metric: metricKey
        });
      });

      seriesData.push(metricData);
    });
  } else {
    // 单指标数据格式：{ date: value }
    const metricData = {
      name: getMetricDisplayName(metric) || metric,
      type: 'line',
      data: []
    };

    timeline.forEach(time => {
      const value = data[time];
      metricData.data.push({
        name: time,
        value: value,
        rawValue: value,
        time: time,
        metric: metric
      });
    });

    seriesData.push(metricData);
  }

  return {
    timeline,
    seriesData,
    categories: seriesData.map(s => s.name)
  };
}

/**
 * 格式化分类数据
 */
function formatCategoricalData(data, options) {
  const { metric, groupField, valueField } = options;

  if (Array.isArray(data)) {
    const categories = [];
    const values = [];

    data.forEach(item => {
      const category = item[groupField] || item.category || item.group;
      const value = item[valueField] || item.value;

      if (category && value !== undefined) {
        categories.push(category);
        values.push({
          name: category,
          value: value,
          rawValue: value,
          metric: metric
        });
      }
    });

    return {
      categories,
      seriesData: [{
        name: getMetricDisplayName(metric) || metric,
        type: 'bar',
        data: values
      }]
    };
  }

  // 对象格式：{ category: value }
  const categories = Object.keys(data);
  const values = categories.map(category => ({
    name: category,
    value: data[category],
    rawValue: data[category],
    metric: metric
  }));

  return {
    categories,
    seriesData: [{
      name: getMetricDisplayName(metric) || metric,
      type: 'bar',
      data: values
    }]
  };
}

/**
 * 格式化相关性数据
 */
function formatCorrelationData(data, options) {
  const { metrics } = options;

  if (!Array.isArray(data) || data.length === 0) {
    return {
      correlationMatrix: [],
      metrics: []
    };
  }

  // 假设数据是相关性矩阵格式
  const correlationMatrix = data;
  const metricNames = metrics || Array.from({ length: data.length }, (_, i) => `指标${i + 1}`);

  return {
    correlationMatrix,
    metrics: metricNames,
    seriesData: [{
      type: 'heatmap',
      data: correlationMatrix.flatMap((row, i) =>
        row.map((value, j) => [i, j, value])
      )
    }]
  };
}

/**
 * 格式化分布数据
 */
function formatDistributionData(data, options) {
  const { metric, bins = 10 } = options;

  if (!Array.isArray(data) || data.length === 0) {
    return {
      distribution: [],
      bins: []
    };
  }

  // 计算数据范围
  const values = data.map(item => typeof item === 'object' ? item.value : item);
  const minValue = Math.min(...values);
  const maxValue = Math.max(...values);

  // 计算分箱
  const binSize = (maxValue - minValue) / bins;
  const distribution = [];
  const binLabels = [];

  for (let i = 0; i < bins; i++) {
    const binStart = minValue + i * binSize;
    const binEnd = binStart + binSize;
    const binLabel = `${binStart.toFixed(1)}-${binEnd.toFixed(1)}`;

    // 统计落在该区间的数据点数量
    const count = values.filter(value => value >= binStart && value < binEnd).length;

    distribution.push({
      name: binLabel,
      value: count,
      binStart,
      binEnd
    });

    binLabels.push(binLabel);
  }

  return {
    distribution,
    bins: binLabels,
    seriesData: [{
      name: getMetricDisplayName(metric) || metric,
      type: 'bar',
      data: distribution
    }]
  };
}

/**
 * 通用数据格式化
 */
function formatGenericData(data, options) {
  // 尝试自动检测数据类型
  if (Array.isArray(data)) {
    if (data.length === 0) {
      return { seriesData: [] };
    }

    const firstItem = data[0];
    if (typeof firstItem === 'number') {
      // 简单数值数组
      return {
        seriesData: [{
          name: options.metric || '数据',
          type: 'line',
          data: data.map((value, index) => ({
            name: `点${index + 1}`,
            value: value,
            rawValue: value
          }))
        }]
      };
    }
  }

  // 默认返回原始数据
  return {
    seriesData: [{
      name: options.metric || '数据',
      type: 'line',
      data: data
    }]
  };
}

/**
 * 格式化医疗时间
 * @param {string|Date} timestamp - 时间戳
 * @returns {string} 格式化后的时间
 */
export function formatMedicalTime(timestamp) {
  if (!timestamp) return '';

  const date = new Date(timestamp);
  if (isNaN(date.getTime())) return String(timestamp);

  // 判断是否在同一天
  const now = new Date();
  const isToday = date.toDateString() === now.toDateString();
  const isThisYear = date.getFullYear() === now.getFullYear();

  if (isToday) {
    // 今天：显示时分
    return date.toLocaleTimeString('zh-CN', {
      hour: '2-digit',
      minute: '2-digit'
    });
  } else if (isThisYear) {
    // 今年：显示月日
    return date.toLocaleDateString('zh-CN', {
      month: '2-digit',
      day: '2-digit'
    });
  } else {
    // 往年：显示年月日
    return date.toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit'
    });
  }
}

/**
 * 生成趋势分析图选项
 * @param {Object} data - 格式化后的数据
 * @param {Object} options - 图表选项
 * @returns {Object} ECharts配置选项
 */
export function generateTrendChartOptions(data, options = {}) {
  const {
    title = '',
    metric = '',
    showNormalRange = true,
    showAverageLine = true,
    showForecast = false,
    theme = 'medical'
  } = options;

  const { timeline, seriesData } = data;
  const metricConfig = getMetricConfig(metric);

  const chartOptions = {
    backgroundColor: 'transparent',
    title: {
      text: title || `${getMetricDisplayName(metric)}趋势分析`,
      left: 'center',
      textStyle: {
        fontSize: 16,
        fontWeight: 'normal'
      }
    },
    tooltip: {
      trigger: 'axis',
      formatter: function(params) {
        const time = params[0].name;
        let result = `<div style="margin-bottom: 5px;">${time}</div>`;

        params.forEach(param => {
          const value = param.value;
          const metricName = param.seriesName;
          const unit = getMetricUnit(metric) || '';

          result += `
            <div style="display: flex; align-items: center; margin: 3px 0;">
              <span style="display: inline-block; width: 10px; height: 10px; background-color: ${param.color}; border-radius: 50%; margin-right: 8px;"></span>
              <span style="flex: 1;">${metricName}:</span>
              <span style="font-weight: bold; color: ${getValueColor(metric, value.value || value)};">${value.value || value} ${unit}</span>
            </div>
          `;
        });

        // 添加正常范围提示
        if (metricConfig.normalRange) {
          const { normalRange } = metricConfig;
          if (normalRange.min !== undefined && normalRange.max !== undefined) {
            result += `<div style="margin-top: 8px; padding-top: 8px; border-top: 1px solid #eee; font-size: 12px; color: #666;">正常范围: ${normalRange.min}-${normalRange.max} ${unit}</div>`;
          }
        }

        return result;
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '12%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: timeline,
      axisLabel: {
        rotate: 45,
        fontSize: 11
      },
      axisLine: {
        lineStyle: {
          color: '#B0BEC5'
        }
      }
    },
    yAxis: {
      type: 'value',
      name: getMetricUnit(metric),
      nameTextStyle: {
        fontSize: 12,
        padding: [0, 0, 0, 10]
      },
      axisLine: {
        lineStyle: {
          color: '#B0BEC5'
        }
      },
      splitLine: {
        lineStyle: {
          type: 'dashed',
          color: '#ECEFF1'
        }
      }
    },
    series: seriesData
  };

  // 添加正常范围区域
  if (showNormalRange && metricConfig.normalRange) {
    const { normalRange } = metricConfig;
    if (normalRange.min !== undefined && normalRange.max !== undefined) {
      chartOptions.series.push({
        name: '正常范围',
        type: 'line',
        markArea: {
          silent: true,
          itemStyle: {
            color: 'rgba(102, 204, 51, 0.1)'
          },
          data: [[
            {
              yAxis: normalRange.min,
              label: {
                show: false
              }
            },
            {
              yAxis: normalRange.max
            }
          ]]
        },
        lineStyle: {
          opacity: 0
        },
        data: new Array(timeline.length).fill(normalRange.min)
      });

      // 添加正常范围边界线
      chartOptions.series.push({
        name: '正常下限',
        type: 'line',
        markLine: {
          silent: true,
          lineStyle: {
            color: '#66CC33',
            type: 'dashed',
            width: 1
          },
          label: {
            show: true,
            position: 'end',
            formatter: '正常下限'
          },
          data: [{
            yAxis: normalRange.min
          }]
        },
        lineStyle: {
          opacity: 0
        },
        data: new Array(timeline.length).fill(normalRange.min)
      });

      chartOptions.series.push({
        name: '正常上限',
        type: 'line',
        markLine: {
          silent: true,
          lineStyle: {
            color: '#F44336',
            type: 'dashed',
            width: 1
          },
          label: {
            show: true,
            position: 'end',
            formatter: '正常上限'
          },
          data: [{
            yAxis: normalRange.max
          }]
        },
        lineStyle: {
          opacity: 0
        },
        data: new Array(timeline.length).fill(normalRange.max)
      });
    }
  }

  // 添加平均值线
  if (showAverageLine && seriesData.length > 0 && seriesData[0].data.length > 0) {
    const values = seriesData[0].data.map(item => item.value || item);
    const average = values.reduce((sum, val) => sum + val, 0) / values.length;

    chartOptions.series.push({
      name: '平均值',
      type: 'line',
      markLine: {
        silent: true,
        lineStyle: {
          color: '#FFA726',
          type: 'dashed',
          width: 1
        },
        label: {
          show: true,
          position: 'end',
          formatter: `平均值: ${average.toFixed(1)}`
        },
        data: [{
          yAxis: average
        }]
      },
      lineStyle: {
        opacity: 0
      },
      data: new Array(timeline.length).fill(average)
    });
  }

  return chartOptions;
}

/**
 * 生成箱线图选项
 */
export function generateBoxplotOptions(data, options = {}) {
  const { title = '', metric = '', showOutliers = true } = options;
  const metricConfig = getMetricConfig(metric);

  const chartOptions = {
    title: {
      text: title || `${getMetricDisplayName(metric)}分布分析`,
      left: 'center'
    },
    tooltip: {
      trigger: 'item',
      axisPointer: {
        type: 'shadow'
      },
      formatter: function(params) {
        const { data, name } = params;
        if (!data || !Array.isArray(data) || data.length < 5) return '';

        const [min, q1, median, q3, max] = data;
        const unit = getMetricUnit(metric);

        return `
          <div style="font-weight: bold; margin-bottom: 8px;">${name}</div>
          <div>最小值: ${min.toFixed(1)} ${unit}</div>
          <div>下四分位数(Q1): ${q1.toFixed(1)} ${unit}</div>
          <div>中位数: ${median.toFixed(1)} ${unit}</div>
          <div>上四分位数(Q3): ${q3.toFixed(1)} ${unit}</div>
          <div>最大值: ${max.toFixed(1)} ${unit}</div>
          <div>IQR: ${(q3 - q1).toFixed(1)} ${unit}</div>
        `;
      }
    },
    xAxis: {
      type: 'category',
      data: data.categories || [],
      axisLabel: {
        rotate: 45
      }
    },
    yAxis: {
      type: 'value',
      name: getMetricUnit(metric),
      splitLine: {
        lineStyle: {
          type: 'dashed'
        }
      }
    },
    series: [{
      name: 'boxplot',
      type: 'boxplot',
      data: data.seriesData || [],
      itemStyle: {
        color: '#2E93FF',
        borderColor: '#1A73E8'
      }
    }]
  };

  // 添加正常范围参考线
  if (metricConfig.normalRange) {
    const { normalRange } = metricConfig;
    if (normalRange.min !== undefined && normalRange.max !== undefined) {
      chartOptions.series.push({
        name: '正常范围',
        type: 'line',
        markArea: {
          silent: true,
          itemStyle: {
            color: 'rgba(102, 204, 51, 0.1)'
          },
          data: [[
            { yAxis: normalRange.min },
            { yAxis: normalRange.max }
          ]]
        },
        lineStyle: {
          opacity: 0
        },
        data: []
      });
    }
  }

  return chartOptions;
}

/**
 * 生成散点图矩阵选项
 */
export function generateScatterMatrixOptions(data, options = {}) {
  const { title = '', metrics = [], showRegressionLine = true } = options;

  const chartOptions = {
    title: {
      text: title || '多指标相关性分析',
      left: 'center'
    },
    tooltip: {
      trigger: 'item',
      formatter: function(params) {
        const { data, seriesName } = params;
        const [x, y, value] = data;

        const xMetric = metrics[0] || '指标1';
        const yMetric = metrics[1] || '指标2';

        return `
          <div style="font-weight: bold; margin-bottom: 8px;">${seriesName}</div>
          <div>${getMetricDisplayName(xMetric)}: ${x.toFixed(1)} ${getMetricUnit(xMetric)}</div>
          <div>${getMetricDisplayName(yMetric)}: ${y.toFixed(1)} ${getMetricUnit(yMetric)}</div>
          ${value !== undefined ? `<div>值: ${value.toFixed(1)}</div>` : ''}
        `;
      }
    },
    grid: {
      left: '10%',
      right: '10%',
      bottom: '15%'
    },
    xAxis: {
      name: metrics[0] ? getMetricDisplayName(metrics[0]) : '指标1',
      nameLocation: 'middle',
      nameGap: 30
    },
    yAxis: {
      name: metrics[1] ? getMetricDisplayName(metrics[1]) : '指标2',
      nameLocation: 'middle',
      nameGap: 40
    },
    series: [{
      name: '散点图',
      type: 'scatter',
      data: data.scatterData || [],
      symbolSize: 8,
      itemStyle: {
        borderWidth: 1,
        borderColor: '#fff'
      }
    }]
  };

  return chartOptions;
}

/**
 * 生成雷达图选项
 */
export function generateRadarOptions(data, options = {}) {
  const { title = '', dimensions = [], maxValue = 100 } = options;

  const indicator = dimensions.map(dim => ({
    name: getMetricDisplayName(dim) || dim,
    max: maxValue
  }));

  const chartOptions = {
    title: {
      text: title || '多维度健康评估',
      left: 'center'
    },
    tooltip: {
      trigger: 'item'
    },
    radar: {
      indicator: indicator,
      shape: 'polygon',
      splitNumber: 5,
      axisLine: {
        lineStyle: {
          color: 'rgba(180, 180, 180, 0.3)'
        }
      },
      splitLine: {
        lineStyle: {
          color: 'rgba(180, 180, 180, 0.3)'
        }
      },
      splitArea: {
        areaStyle: {
          color: ['rgba(180, 180, 180, 0.1)', 'rgba(180, 180, 180, 0.05)']
        }
      }
    },
    series: [{
      type: 'radar',
      data: data.radarData || []
    }]
  };

  return chartOptions;
}

/**
 * 生成热力图选项
 */
export function generateHeatmapOptions(data, options = {}) {
  const { title = '', metrics = [], showValues = true } = options;

  const chartOptions = {
    title: {
      text: title || '指标相关性热力图',
      left: 'center'
    },
    tooltip: {
      position: 'top',
      formatter: function(params) {
        const [i, j, value] = params.data;
        const xMetric = metrics[j] || `指标${j + 1}`;
        const yMetric = metrics[i] || `指标${i + 1}`;

        return `
          <div style="font-weight: bold; margin-bottom: 8px;">相关性分析</div>
          <div>${getMetricDisplayName(xMetric)} ↔ ${getMetricDisplayName(yMetric)}</div>
          <div>相关系数: ${value.toFixed(3)}</div>
          <div style="margin-top: 5px; font-size: 12px; color: #666;">
            ${getCorrelationInterpretation(value)}
          </div>
        `;
      }
    },
    grid: {
      height: '80%',
      top: '15%'
    },
    xAxis: {
      type: 'category',
      data: metrics.map(m => getMetricDisplayName(m) || m),
      splitArea: {
        show: true
      },
      axisLabel: {
        rotate: 45
      }
    },
    yAxis: {
      type: 'category',
      data: metrics.map(m => getMetricDisplayName(m) || m),
      splitArea: {
        show: true
      }
    },
    visualMap: {
      min: -1,
      max: 1,
      calculable: true,
      orient: 'vertical',
      left: 'right',
      top: 'center',
      inRange: {
        color: ['#313695', '#4575b4', '#74add1', '#abd9e9', '#e0f3f8', '#ffffbf', '#fee090', '#fdae61', '#f46d43', '#d73027', '#a50026']
      }
    },
    series: [{
      name: '相关性',
      type: 'heatmap',
      data: data.heatmapData || [],
      label: {
        show: showValues,
        formatter: function(params) {
          return params.data[2].toFixed(2);
        }
      },
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  };

  return chartOptions;
}

/**
 * 获取相关性解释
 */
function getCorrelationInterpretation(correlation) {
  const absCorr = Math.abs(correlation);

  if (absCorr >= 0.8) {
    return '强相关';
  } else if (absCorr >= 0.5) {
    return '中等相关';
  } else if (absCorr >= 0.3) {
    return '弱相关';
  } else if (absCorr >= 0.1) {
    return '极弱相关';
  } else {
    return '无相关';
  }
}

/**
 * 计算统计数据
 * @param {Array} data - 数据数组
 * @returns {Object} 统计结果
 */
export function calculateStatistics(data) {
  if (!Array.isArray(data) || data.length === 0) {
    return {
      count: 0,
      mean: 0,
      median: 0,
      std: 0,
      min: 0,
      max: 0,
      q1: 0,
      q3: 0
    };
  }

  const values = data.map(item => typeof item === 'object' ? item.value : item).filter(v => !isNaN(v));

  if (values.length === 0) {
    return {
      count: 0,
      mean: 0,
      median: 0,
      std: 0,
      min: 0,
      max: 0,
      q1: 0,
      q3: 0
    };
  }

  // 排序
  const sorted = [...values].sort((a, b) => a - b);
  const count = sorted.length;

  // 平均值
  const mean = sorted.reduce((sum, val) => sum + val, 0) / count;

  // 中位数
  const median = count % 2 === 0
    ? (sorted[count / 2 - 1] + sorted[count / 2]) / 2
    : sorted[Math.floor(count / 2)];

  // 标准差
  const variance = sorted.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / count;
  const std = Math.sqrt(variance);

  // 四分位数
  const q1Index = Math.floor(count * 0.25);
  const q3Index = Math.floor(count * 0.75);
  const q1 = sorted[q1Index];
  const q3 = sorted[q3Index];

  return {
    count,
    mean: parseFloat(mean.toFixed(2)),
    median: parseFloat(median.toFixed(2)),
    std: parseFloat(std.toFixed(2)),
    min: sorted[0],
    max: sorted[count - 1],
    q1: parseFloat(q1.toFixed(2)),
    q3: parseFloat(q3.toFixed(2)),
    iqr: parseFloat((q3 - q1).toFixed(2))
  };
}

/**
 * 检测异常值
 * @param {Array} data - 数据数组
 * @param {number} threshold - 异常值检测阈值（默认为1.5倍IQR）
 * @returns {Array} 异常值索引数组
 */
export function detectOutliers(data, threshold = 1.5) {
  if (!Array.isArray(data) || data.length < 4) {
    return [];
  }

  const values = data.map(item => typeof item === 'object' ? item.value : item);
  const stats = calculateStatistics(values);

  const lowerBound = stats.q1 - threshold * stats.iqr;
  const upperBound = stats.q3 + threshold * stats.iqr;

  const outliers = [];
  values.forEach((value, index) => {
    if (value < lowerBound || value > upperBound) {
      outliers.push({
        index,
        value,
        reason: value < lowerBound ? '低于正常范围' : '高于正常范围',
        bound: value < lowerBound ? lowerBound : upperBound
      });
    }
  });

  return outliers;
}

export default {
  formatMedicalData,
  formatMedicalTime,
  generateTrendChartOptions,
  generateBoxplotOptions,
  generateScatterMatrixOptions,
  generateRadarOptions,
  generateHeatmapOptions,
  calculateStatistics,
  detectOutliers
};