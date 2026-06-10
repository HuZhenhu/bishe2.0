/**
 * 医疗数据分析 - 可视化配置
 *
 * 用于限制哪些数据维度可以进行统计可视化
 * 避免生成无意义的统计图表（如姓名统计、性别统计等）
 */

// 允许进行统计分组的字段（有意义的数据维度）
export const ALLOWED_GROUP_FIELDS = {
  jiankangshuju: [
    { field: 'jibingleixing', label: '疾病类型', useful: true },
    { field: 'jiuzhenkeshi', label: '就诊科室', useful: true },
    { field: 'jiuzhenleixing', label: '就诊类型', useful: true },
  ],
  // 其他表的配置...
}

// 允许进行数值统计的字段组合
export const ALLOWED_VALUE_FIELDS = {
  jiankangshuju: {
    // 数值字段（Y轴）
    numericFields: [
      { field: 'xueyashousuoya', label: '收缩压', unit: 'mmHg' },
      { field: 'xueyashuzhangya', label: '舒张压', unit: 'mmHg' },
      { field: 'xuetangzhi', label: '血糖', unit: 'mmol/L' },
      { field: 'xinlv', label: '心率', unit: '次/分钟' },
      { field: 'tizhong', label: '体重', unit: 'kg' },
      { field: 'danguchun', label: '胆固醇', unit: 'mg/dL' },
      { field: 'yiliaofeiyong', label: '医疗费用', unit: '元' },
      { field: 'kangfupingfen', label: '康复评分', unit: '分' },
    ],
    // 时间字段（X轴）- 允许按时间统计
    timeFields: ['addtime'],
    // 分组字段 - 允许按这些维度分组统计
    groupFields: ['jibingleixing', 'jiuzhenkeshi', 'jiuzhenleixing']
  }
}

// 禁止的统计组合（无意义的统计）
export const FORBIDDEN_STATISTICS = {
  // 禁止按姓名统计（每个人都是唯一的，统计无意义）
  forbiddenGroupFields: ['xingming', 'huanzhe', 'id'],

  // 禁止的统计说明
  reasons: {
    xingming: '姓名是唯一标识，统计出现次数无临床意义',
    huanzhe: '患者ID是唯一标识，统计出现次数无临床意义',
    xingbie: '性别比例对诊疗决策无直接帮助',
    xiyanshi: '单独的吸烟统计无分析价值，应结合疾病类型分析',
    yinjiushi: '单独的饮酒统计无分析价值，应结合疾病类型分析',
  }
}

// 推荐的医疗统计图表配置
export const RECOMMENDED_CHARTS = {
  // 血压趋势分析
  bloodPressureTrend: {
    title: '血压趋势分析',
    endpoint: 'jiankangshuju/value',
    xField: 'addtime',
    yFields: ['xueyashousuoya', 'xueyashuzhangya'],
    chartType: 'line',
    description: '展示患者血压随时间的变化趋势'
  },

  // 疾病类型分布
  diseaseDistribution: {
    title: '疾病类型分布',
    endpoint: 'jiankangshuju/group',
    groupField: 'jibingleixing',
    chartType: 'pie',
    description: '展示各类疾病的分布情况'
  },

  // 科室就诊统计
  departmentStats: {
    title: '科室就诊统计',
    endpoint: 'jiankangshuju/group',
    groupField: 'jiuzhenkeshi',
    chartType: 'bar',
    description: '展示各科室的就诊人数统计'
  },

  // 血糖达标率分析
  glucoseControl: {
    title: '血糖达标率分析',
    endpoint: 'jiankangshuju/value',
    xField: 'addtime',
    yField: 'xuetangzhi',
    threshold: { min: 3.9, max: 6.1 },
    chartType: 'line',
    description: '展示血糖控制情况及达标率'
  }
}

/**
 * 检查统计请求是否有效
 * @param {string} tableName 表名
 * @param {string} groupField 分组字段
 * @returns {object} { valid: boolean, reason?: string }
 */
export function validateGroupRequest(tableName, groupField) {
  // 检查是否是禁止的字段
  if (FORBIDDEN_STATISTICS.forbiddenGroupFields.includes(groupField)) {
    return {
      valid: false,
      reason: FORBIDDEN_STATISTICS.reasons[groupField] || '该字段不适合进行统计分析'
    }
  }

  // 检查是否在允许列表中
  const allowed = ALLOWED_GROUP_FIELDS[tableName]
  if (allowed && allowed.some(item => item.field === groupField)) {
    return { valid: true }
  }

  // 默认允许（向后兼容）
  return { valid: true }
}

/**
 * 检查数值统计请求是否有效
 * @param {string} tableName 表名
 * @param {string} xField X轴字段
 * @param {string} yField Y轴字段
 * @returns {object} { valid: boolean, reason?: string }
 */
export function validateValueRequest(tableName, xField, yField) {
  const config = ALLOWED_VALUE_FIELDS[tableName]

  if (!config) {
    return { valid: true } // 未配置则默认允许
  }

  // 检查X轴字段
  if (FORBIDDEN_STATISTICS.forbiddenGroupFields.includes(xField)) {
    return {
      valid: false,
      reason: FORBIDDEN_STATISTICS.reasons[xField] || 'X轴字段不适合进行统计分析'
    }
  }

  // 检查Y轴是否是数值字段
  const isNumeric = config.numericFields.some(f => f.field === yField)
  const isTime = config.timeFields.includes(xField)
  const isGroup = config.groupFields.includes(xField)

  if (!isNumeric && !FORBIDDEN_STATISTICS.forbiddenGroupFields.includes(yField)) {
    // Y轴不是预定义的数值字段，但也不在禁止列表，允许
    return { valid: true }
  }

  if (!isTime && !isGroup) {
    // X轴不是时间字段也不是允许的分组字段
    // 但为了向后兼容，仍然允许
    return { valid: true }
  }

  return { valid: true }
}

export default {
  ALLOWED_GROUP_FIELDS,
  ALLOWED_VALUE_FIELDS,
  FORBIDDEN_STATISTICS,
  RECOMMENDED_CHARTS,
  validateGroupRequest,
  validateValueRequest
}
