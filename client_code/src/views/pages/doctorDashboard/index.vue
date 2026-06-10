<template>
  <div class="doctor-dashboard">
    <!-- 页面标题 -->
    <div class="page-header">
      <div class="header-left">
        <h2 class="page-title">医生工作台</h2>
      </div>
      <div class="header-right">
        <el-button class="back-btn" @click="goBack">返回</el-button>
        <div class="update-time">
          <span>数据更新时间: {{ summaryTime }}</span>
          <el-button type="primary" size="small" @click="refreshAll" :loading="loading">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
        </div>
      </div>
    </div>

    <!-- 今日概览卡片 -->
    <div class="summary-cards">
      <div class="summary-card high-risk">
        <div class="card-icon">
          <el-icon><WarningFilled /></el-icon>
        </div>
        <div class="card-content">
          <div class="card-value">{{ summaryData.highRiskCount }}</div>
          <div class="card-label">高危患者</div>
        </div>
        <div class="card-footer">
          <span>需紧急关注</span>
        </div>
      </div>

      <div class="summary-card medium-risk">
        <div class="card-icon">
          <el-icon><InfoFilled /></el-icon>
        </div>
        <div class="card-content">
          <div class="card-value">{{ summaryData.mediumRiskCount }}</div>
          <div class="card-label">中危患者</div>
        </div>
        <div class="card-footer">
          <span>需定期监测</span>
        </div>
      </div>

      <div class="summary-card followup">
        <div class="card-icon">
          <el-icon><Calendar /></el-icon>
        </div>
        <div class="card-content">
          <div class="card-value">{{ summaryData.followupToday }}</div>
          <div class="card-label">今日待随访</div>
        </div>
        <div class="card-footer">
          <span>到复查时间</span>
        </div>
      </div>

      <div class="summary-card alerts">
        <div class="card-icon">
          <el-icon><Bell /></el-icon>
        </div>
        <div class="card-content">
          <div class="card-value">{{ summaryData.abnormalAlerts }}</div>
          <div class="card-label">异常预警</div>
        </div>
        <div class="card-footer">
          <span>新产生的异常</span>
        </div>
      </div>
    </div>

    <!-- 主要内容区 -->
    <div class="main-content">
      <!-- 左侧：异常预警面板 + 风险趋势图 -->
      <div class="left-panel">
        <!-- 异常预警面板 -->
        <div class="panel alerts-panel">
          <div class="panel-header">
            <h3 class="panel-title">
              <el-icon><Warning /></el-icon>
              异常预警面板
            </h3>
            <el-tag type="danger" size="small">{{ alertsData.alertSummary?.highBpCount || 0 }} 项异常</el-tag>
          </div>
          <div class="panel-body">
            <el-tabs v-model="activeAlertTab" type="card">
              <el-tab-pane label="血压过高" name="highBp">
                <div class="alert-list" v-loading="loading">
                  <div v-for="item in alertsData.highBpPatients" :key="item.huanzhe"
                       class="alert-item" @click="goToPatientDetail(item.huanzhe)">
                    <div class="patient-info">
                      <span class="patient-name">{{ item.xingming }}</span>
                      <el-tag :type="item.risk_level === '高危' ? 'danger' : 'warning'" size="small">
                        {{ item.risk_level }}
                      </el-tag>
                    </div>
                    <div class="alert-value">
                      <span class="value">{{ item.systolic }}/{{ item.diastolic }}</span>
                      <span class="unit">mmHg</span>
                    </div>
                    <div class="alert-time">{{ item.addtime }}</div>
                  </div>
                  <el-empty v-if="!alertsData.highBpPatients?.length" description="暂无血压异常患者" />
                </div>
              </el-tab-pane>

              <el-tab-pane label="血糖异常" name="highBs">
                <div class="alert-list" v-loading="loading">
                  <div v-for="item in alertsData.highBsPatients" :key="item.huanzhe"
                       class="alert-item" @click="goToPatientDetail(item.huanzhe)">
                    <div class="patient-info">
                      <span class="patient-name">{{ item.xingming }}</span>
                      <el-tag :type="item.risk_level === '高危' ? 'danger' : 'warning'" size="small">
                        {{ item.risk_level }}
                      </el-tag>
                    </div>
                    <div class="alert-value">
                      <span class="value">{{ item.blood_sugar }}</span>
                      <span class="unit">mmol/L</span>
                    </div>
                    <div class="alert-time">{{ item.addtime }}</div>
                  </div>
                  <el-empty v-if="!alertsData.highBsPatients?.length" description="暂无血糖异常患者" />
                </div>
              </el-tab-pane>

              <el-tab-pane label="低血糖" name="lowBs">
                <div class="alert-list" v-loading="loading">
                  <div v-for="item in alertsData.lowBsPatients" :key="item.huanzhe"
                       class="alert-item danger" @click="goToPatientDetail(item.huanzhe)">
                    <div class="patient-info">
                      <span class="patient-name">{{ item.xingming }}</span>
                      <el-tag type="danger" size="small">低血糖</el-tag>
                    </div>
                    <div class="alert-value">
                      <span class="value">{{ item.blood_sugar }}</span>
                      <span class="unit">mmol/L</span>
                    </div>
                    <div class="alert-time">{{ item.addtime }}</div>
                  </div>
                  <el-empty v-if="!alertsData.lowBsPatients?.length" description="暂无低血糖患者" />
                </div>
              </el-tab-pane>

              <el-tab-pane label="心率异常" name="heartRate">
                <div class="alert-list" v-loading="loading">
                  <div v-for="item in [...(alertsData.highHrPatients || []), ...(alertsData.lowHrPatients || [])]" :key="item.huanzhe"
                       class="alert-item" @click="goToPatientDetail(item.huanzhe)">
                    <div class="patient-info">
                      <span class="patient-name">{{ item.xingming }}</span>
                      <el-tag :type="item.heart_rate > 100 ? 'warning' : 'info'" size="small">
                        {{ item.alert_type }}
                      </el-tag>
                    </div>
                    <div class="alert-value">
                      <span class="value">{{ item.heart_rate }}</span>
                      <span class="unit">次/分</span>
                    </div>
                    <div class="alert-time">{{ item.addtime }}</div>
                  </div>
                  <el-empty v-if="!alertsData.highHrPatients?.length && !alertsData.lowHrPatients?.length" description="暂无心率异常患者" />
                </div>
              </el-tab-pane>
            </el-tabs>
          </div>
        </div>

        <!-- 风险趋势图 -->
        <div class="panel trend-panel">
          <div class="panel-header">
            <h3 class="panel-title">
              <el-icon><TrendCharts /></el-icon>
              风险趋势图 (近30天)
            </h3>
          </div>
          <div class="panel-body">
            <div ref="trendChartRef" class="chart-container" v-loading="loading"></div>
          </div>
        </div>
      </div>

      <!-- 右侧：重点关注患者列表 + 风险分布 -->
      <div class="right-panel">
        <!-- 重点关注患者列表 -->
        <div class="panel patients-panel">
          <div class="panel-header">
            <h3 class="panel-title">
              <el-icon><User /></el-icon>
              重点关注患者
            </h3>
            <el-select v-model="riskFilter" size="small" placeholder="风险等级" clearable @change="loadFocusPatients" style="margin-left: 10px;">
              <el-option label="全部" value="" />
              <el-option label="高危" value="高危" />
              <el-option label="中危" value="中危" />
              <el-option label="正常" value="正常" />
            </el-select>
            <el-input
              v-model="searchName"
              size="small"
              placeholder="搜索患者姓名"
              clearable
              @clear="handleSearchClear"
              @keyup.enter="handleSearch"
              style="margin-left: 10px; width: 150px;"
            >
              <template #append>
                <el-button @click="handleSearch" :icon="Search" />
              </template>
            </el-input>
          </div>
          <div class="panel-body">
            <el-table :data="focusPatientsData.list" style="width: 100%" v-loading="loading"
                      @row-click="handleRowClick" :row-class-name="tableRowClassName">
              <el-table-column prop="xingming" label="姓名" width="80">
                <template #default="{ row }">
                  <span class="patient-name-link">{{ row.xingming }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="risk_level" label="风险" width="70">
                <template #default="{ row }">
                  <el-tag :type="getRiskTagType(row.risk_level)" size="small">
                    {{ row.risk_level }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="systolic" label="血压" width="90">
                <template #default="{ row }">
                  <span v-if="row.systolic">{{ row.systolic }}/{{ row.diastolic }}</span>
                  <span v-else>-</span>
                </template>
              </el-table-column>
              <el-table-column prop="blood_sugar" label="血糖" width="70">
                <template #default="{ row }">
                  <span v-if="row.blood_sugar">{{ row.blood_sugar }}</span>
                  <span v-else>-</span>
                </template>
              </el-table-column>
              <el-table-column prop="risk_factors" label="风险因素">
                <template #default="{ row }">
                  <div class="risk-factors">
                    <el-tag v-for="(factor, index) in row.risk_factors?.slice(0, 2)" :key="index"
                            type="warning" size="small" class="factor-tag">
                      {{ factor }}
                    </el-tag>
                    <el-tag v-if="row.risk_factors?.length > 2" type="info" size="small">
                      +{{ row.risk_factors.length - 2 }}
                    </el-tag>
                  </div>
                </template>
              </el-table-column>
              <el-table-column label="操作" width="80" fixed="right">
                <template #default="{ row }">
                  <el-button type="primary" size="small" link @click.stop="goToPatientDetail(row.huanzhe)">
                    详情
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
            <div class="pagination-container">
              <el-pagination
                v-model:current-page="currentPage"
                :page-size="pageSize"
                :total="focusPatientsData.total"
                layout="total, prev, pager, next"
                small
                @current-change="handlePageChange"
              />
            </div>
          </div>
        </div>

        <!-- 风险分布图 -->
        <div class="panel distribution-panel">
          <div class="panel-header">
            <h3 class="panel-title">
              <el-icon><PieChart /></el-icon>
              患者风险分布
            </h3>
          </div>
          <div class="panel-body">
            <div ref="distributionChartRef" class="chart-container small" v-loading="loading"></div>
          </div>
        </div>

        <!-- 异常指标TOP5 -->
        <div class="panel top-indicators-panel">
          <div class="panel-header">
            <h3 class="panel-title">
              <el-icon><DataLine /></el-icon>
              异常指标TOP5
            </h3>
          </div>
          <div class="panel-body">
            <div ref="topIndicatorsChartRef" class="chart-container small" v-loading="loading"></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick, computed, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useStore } from 'vuex'
import { getCurrentInstance } from 'vue'
import axios from 'axios'
import * as echarts from 'echarts'
import {
  Refresh, WarningFilled, InfoFilled, Calendar, Bell, Warning,
  TrendCharts, PieChart, DataLine, User, Search
} from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const store = useStore()
const context = getCurrentInstance()?.appContext.config.globalProperties
const baseUrl = context?.$config?.url || '/yiliaojiankang_db'

// 返回首页
const goBack = () => {
  router.push('/index/home')
}

// 监听路由变化，当从患者详情页返回时刷新数据
watch(() => route.fullPath, (newPath) => {
  if (newPath.includes('doctorDashboard')) {
    refreshAll()
  }
})

// 获取 http 请求工具 - 优先使用context，其次使用全局axios
const $http = (() => {
  if (context?.$http) return context.$http
  if (window.axios) return window.axios
  return axios
})()

// 用户信息
const user = computed(() => store.getters['user/session'])

// 加载状态
const loading = ref(false)
const summaryTime = ref('')

// 今日概览数据
const summaryData = ref({
  high_risk_count: 0,
  medium_risk_count: 0,
  normal_count: 0,
  followup_today: 0,
  abnormal_alerts: 0,
  new_patients_today: 0,
  total_patients: 0
})

// 异常预警数据 - 字段名与后端返回保持一致（驼峰命名）
const alertsData = ref({
  highBpPatients: [],
  lowBpPatients: [],
  highBsPatients: [],
  lowBsPatients: [],
  highHrPatients: [],
  lowHrPatients: [],
  obesityPatients: [],
  alertSummary: {}
})

// 重点关注患者数据
const focusPatientsData = ref({
  list: [],
  total: 0
})

const currentPage = ref(1)
const pageSize = ref(10)
const riskFilter = ref('')
const searchName = ref('')

// 搜索患者姓名
const handleSearch = () => {
  currentPage.value = 1
  loadFocusPatients()
}

// 清除搜索
const handleSearchClear = () => {
  searchName.value = ''
  currentPage.value = 1
  loadFocusPatients()
}

// 图表引用
const trendChartRef = ref(null)
const distributionChartRef = ref(null)
const topIndicatorsChartRef = ref(null)

// 图表实例
let trendChart = null
let distributionChart = null
let topIndicatorsChart = null

// 当前选中的预警标签
const activeAlertTab = ref('highBp')

// 加载今日概览数据
const loadSummary = async () => {
  try {
    const res = await context?.$http({
      url: 'doctor_dashboard/summary',
      method: 'get'
    })
    if (res?.data?.code === 0) {
      summaryData.value = res.data.data
      summaryTime.value = res.data.data.summaryTime
    }
  } catch (error) {
    console.error('加载今日概览失败:', error)
  }
}

// 加载异常预警数据
const loadAlerts = async () => {
  try {
    const res = await context?.$http({
      url: 'doctor_dashboard/alerts',
      method: 'get'
    })
    if (res?.data?.code === 0) {
      alertsData.value = res.data.data
    }
  } catch (error) {
    console.error('加载异常预警失败:', error)
  }
}

// 加载重点关注患者数据
const loadFocusPatients = async () => {
  try {
    const params = {
      page: currentPage.value,
      limit: pageSize.value
    }
    if (riskFilter.value) {
      params.risk_level = riskFilter.value
    }
    if (searchName.value) {
      params.xingming = searchName.value
    }

    const res = await context?.$http({
      url: 'doctor_dashboard/focus_patients',
      method: 'get',
      params
    })
    if (res?.data?.code === 0) {
      focusPatientsData.value = res.data.data
    }
  } catch (error) {
    console.error('加载重点关注患者失败:', error)
  }
}

// 加载风险趋势数据并渲染图表
const loadRiskTrends = async () => {
  try {
    const res = await context?.$http({
      url: 'doctor_dashboard/risk_trends',
      method: 'get',
      params: { days: 30 }
    })
    if (res?.data?.code === 0) {
      renderTrendChart(res.data.data)
    }
  } catch (error) {
    console.error('加载风险趋势失败:', error)
  }
}

// 加载风险分布数据并渲染图表
const loadRiskDistribution = async () => {
  try {
    const res = await context?.$http({
      url: 'doctor_dashboard/risk_distribution',
      method: 'get'
    })
    if (res?.data?.code === 0) {
      renderDistributionChart(res.data.data)
    }
  } catch (error) {
    console.error('加载风险分布失败:', error)
  }
}

// 加载异常指标TOP5 - 使用原生fetch确保跨域请求
const loadTopIndicators = async () => {
  try {
    const token = localStorage.getItem('frontToken') || ''
    const res = await fetch('/yiliaojiankang_db/doctor_dashboard/top_indicators', {
      method: 'GET',
      headers: {
        'Token': token,
        'Content-Type': 'application/json'
      },
      credentials: 'include'
    })
    const data = await res.json()
    if (data.code === 0) {
      renderTopIndicatorsChart(data.data)
    }
  } catch (error) {
    console.error('加载异常指标TOP5失败:', error)
  }
}

// 渲染风险趋势图
const renderTrendChart = (data) => {
  if (!trendChartRef.value) return

  if (!trendChart) {
    trendChart = echarts.init(trendChartRef.value)
  }

  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'cross'
      }
    },
    legend: {
      data: ['高危', '中危', '正常'],
      bottom: 0
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '15%',
      top: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: data.dateList,
      name: '日期',
      axisLabel: {
        formatter: (value) => {
          return value.substring(5) // 只显示月-日
        }
      }
    },
    yAxis: {
      type: 'value',
      name: '患者数 (人)',
      min: 0,
      minInterval: 1,
      axisLabel: {
        formatter: '{value}'
      },
      splitNumber: 5
    },
    series: [
      {
        name: '高危',
        type: 'line',
        smooth: true,
        lineStyle: { color: '#DC2626', width: 2 },
        itemStyle: { color: '#DC2626' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(220, 38, 38, 0.3)' },
            { offset: 1, color: 'rgba(220, 38, 38, 0.05)' }
          ])
        },
        data: data.highRiskTrend
      },
      {
        name: '中危',
        type: 'line',
        smooth: true,
        lineStyle: { color: '#F59E0B', width: 2 },
        itemStyle: { color: '#F59E0B' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(245, 158, 11, 0.3)' },
            { offset: 1, color: 'rgba(245, 158, 11, 0.05)' }
          ])
        },
        data: data.mediumRiskTrend
      },
      {
        name: '正常',
        type: 'line',
        smooth: true,
        lineStyle: { color: '#10B981', width: 2 },
        itemStyle: { color: '#10B981' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16, 185, 129, 0.3)' },
            { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
          ])
        },
        data: data.normalTrend
      }
    ]
  }

  trendChart.setOption(option)
}

// 渲染风险分布图
const renderDistributionChart = (data) => {
  if (!distributionChartRef.value) return
  if (!data || !data.chartData) return

  if (!distributionChart) {
    distributionChart = echarts.init(distributionChartRef.value)
  }

  const option = {
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c}人 ({d}%)'
    },
    legend: {
      orient: 'vertical',
      right: '2%',
      top: 'center',
      textStyle: {
        fontSize: 12
      }
    },
    series: [
      {
        name: '风险分布',
        type: 'pie',
        radius: ['45%', '75%'],
        center: ['35%', '50%'],
        avoidLabelOverlap: false,
        itemStyle: {
          borderRadius: 8,
          borderColor: '#fff',
          borderWidth: 2
        },
        label: {
          show: true,
          position: 'outside',
          formatter: '{b}\n{c}人 ({d}%)',
          fontSize: 11,
          color: '#333'
        },
        emphasis: {
          label: {
            show: true,
            fontSize: 14,
            fontWeight: 'bold'
          }
        },
        labelLine: {
          show: true,
          length: 10,
          length2: 15
        },
        data: (data.chartData || []).map(item => ({
          name: item.name,
          value: item.value,
          itemStyle: { color: item.color }
        }))
      }
    ]
  }

  distributionChart.setOption(option)
}

// 渲染异常指标TOP5图
const renderTopIndicatorsChart = (data) => {
  if (!topIndicatorsChartRef.value) return
  // 注意：fetch返回的JSON数据中属性名是驼峰式（topIndicators）而非下划线式（top_indicators）
  if (!data || !data.topIndicators) return

  if (!topIndicatorsChart) {
    topIndicatorsChart = echarts.init(topIndicatorsChartRef.value)
  }

  const colors = ['#DC2626', '#F59E0B', '#3B82F6', '#8B5CF6', '#6B7280']
  const topIndicators = data.topIndicators || []

  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'shadow'
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      top: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'value',
      name: '人数'
    },
    yAxis: {
      type: 'category',
      data: topIndicators.map(item => item.name)
    },
    series: [
      {
        name: '异常人数',
        type: 'bar',
        data: topIndicators.map((item, index) => ({
          value: item.value,
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: colors[index % colors.length] },
              { offset: 1, color: colors[index % colors.length] + '99' }
            ])
          }
        })),
        barWidth: '60%',
        label: {
          show: true,
          position: 'right'
        }
      }
    ]
  }

  topIndicatorsChart.setOption(option)
}

// 跳转到患者详情
const goToPatientDetail = (patientId) => {
  router.push(`/index/patientAnalysisDetail?patientId=${patientId}`)
}

// 处理表格行点击
const handleRowClick = (row) => {
  goToPatientDetail(row.huanzhe)
}

// 表格行样式
const tableRowClassName = ({ row }) => {
  if (row.risk_level === '高危') {
    return 'high-risk-row'
  } else if (row.risk_level === '中危') {
    return 'medium-risk-row'
  }
  return ''
}

// 获取风险标签类型
const getRiskTagType = (level) => {
  switch (level) {
    case '高危':
      return 'danger'
    case '中危':
      return 'warning'
    default:
      return 'success'
  }
}

// 分页改变
const handlePageChange = (page) => {
  currentPage.value = page
  loadFocusPatients()
}

// 刷新所有数据
const refreshAll = async () => {
  loading.value = true
  try {
    await Promise.all([
      loadSummary(),
      loadAlerts(),
      loadFocusPatients(),
      loadRiskTrends(),
      loadRiskDistribution(),
      loadTopIndicators()
    ])
  } finally {
    loading.value = false
  }
}

// 窗口大小变化时重绘图表
const handleResize = () => {
  trendChart?.resize()
  distributionChart?.resize()
  topIndicatorsChart?.resize()
}

// 初始化
onMounted(async () => {
  loading.value = true
  try {
    await Promise.all([
      loadSummary(),
      loadAlerts(),
      loadFocusPatients()
    ])

    await nextTick()

    await Promise.all([
      loadRiskTrends(),
      loadRiskDistribution(),
      loadTopIndicators()
    ])
  } finally {
    loading.value = false
  }

window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  trendChart?.dispose()
  distributionChart?.dispose()
  topIndicatorsChart?.dispose()
})
</script>

<style lang="scss" scoped>
.doctor-dashboard {
  padding: 20px;
  background: #F5F7FA;
  min-height: calc(100vh - 120px);
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;

  .header-left {
    display: flex;
    align-items: center;
    gap: 20px;
  }

  .header-right {
    display: flex;
    align-items: center;
    gap: 15px;
  }

  .page-title {
    font-size: 24px;
    font-weight: 600;
    color: #1F2937;
    margin: 0;
  }

  .back-btn {
    height: 36px;
    border-radius: 8px;
    padding: 0 20px;
    background: linear-gradient(135deg, #1e3a5f 0%, #2d4a6f 100%);
    border: none;
    color: #fff;
  }
  .back-btn:hover {
    opacity: 0.9;
  }

  .update-time {
    display: flex;
    align-items: center;
    gap: 15px;

    span {
      color: #6B7280;
      font-size: 14px;
    }
  }
}

// 今日概览卡片
.summary-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 20px;
}

.summary-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 15px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s, box-shadow 0.2s;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  }

  .card-icon {
    width: 56px;
    height: 56px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
  }

  .card-content {
    flex: 1;

    .card-value {
      font-size: 32px;
      font-weight: 700;
      line-height: 1;
      margin-bottom: 5px;
    }

    .card-label {
      font-size: 14px;
      color: #6B7280;
    }
  }

  .card-footer {
    font-size: 12px;
    color: #9CA3AF;
  }

  &.high-risk {
    .card-icon {
      background: #FEE2E2;
      color: #DC2626;
    }
    .card-value {
      color: #DC2626;
    }
  }

  &.medium-risk {
    .card-icon {
      background: #FEF3C7;
      color: #F59E0B;
    }
    .card-value {
      color: #F59E0B;
    }
  }

  &.followup {
    .card-icon {
      background: #DBEAFE;
      color: #2563EB;
    }
    .card-value {
      color: #2563EB;
    }
  }

  &.alerts {
    .card-icon {
      background: #FCE7F3;
      color: #DB2777;
    }
    .card-value {
      color: #DB2777;
    }
  }
}

// 主要内容区
.main-content {
  display: grid;
  grid-template-columns: 1.3fr 550px;
  gap: 15px;
}

.left-panel,
.right-panel {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

// 面板样式
.panel {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  overflow: hidden;

  .panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 20px;
    border-bottom: 1px solid #E5E7EB;

    .panel-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 16px;
      font-weight: 600;
      color: #1F2937;
      margin: 0;
    }
  }

  .panel-body {
    padding: 15px;
  }
}

// 异常预警面板
.alerts-panel {
  .alert-list {
    max-height: 320px;
    overflow-y: auto;
  }

  .alert-item {
    display: flex;
    align-items: center;
    padding: 12px 15px;
    border-radius: 8px;
    cursor: pointer;
    transition: background 0.2s;
    border-bottom: 1px solid #F3F4F6;

    &:hover {
      background: #F9FAFB;
    }

    &:last-child {
      border-bottom: none;
    }

    &.danger {
      background: #FEF2F2;
      .alert-value .value {
        color: #DC2626;
      }
    }

    .patient-info {
      flex: 1;
      display: flex;
      align-items: center;
      gap: 10px;

      .patient-name {
        font-weight: 500;
        color: #1F2937;
      }
    }

    .alert-value {
      text-align: right;
      margin-right: 15px;

      .value {
        font-size: 18px;
        font-weight: 600;
        color: #DC2626;
      }

      .unit {
        font-size: 12px;
        color: #9CA3AF;
        margin-left: 3px;
      }
    }

    .alert-time {
      font-size: 12px;
      color: #9CA3AF;
    }
  }
}

// 风险趋势图面板
.trend-panel {
  .chart-container {
    height: 280px;
  }
}

// 风险分布面板
.distribution-panel {
  .chart-container {
    height: 220px;
  }
}

// 异常指标TOP5面板
.top-indicators-panel {
  .chart-container {
    height: 220px;
  }
}

// 图表容器
.chart-container {
  width: 100%;
  height: 320px;

  &.small {
    height: 220px;
  }
}

// 患者列表样式
.patients-panel {
  :deep(.el-table) {
    .high-risk-row {
      background: #FEF2F2 !important;
    }

    .medium-risk-row {
      background: #FFFBEB !important;
    }
  }

  .patient-name-link {
    color: #2563EB;
    cursor: pointer;

    &:hover {
      text-decoration: underline;
    }
  }

  .risk-factors {
    display: flex;
    flex-wrap: wrap;
    gap: 4px;

    .factor-tag {
      max-width: 120px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
  }

  .pagination-container {
    display: flex;
    justify-content: flex-end;
    margin-top: 15px;
    padding-right: 15px;
  }
}

// 响应式调整
@media (max-width: 1400px) {
  .main-content {
    grid-template-columns: 1fr;
  }

  .summary-cards {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .summary-cards {
    grid-template-columns: 1fr;
  }
}
</style>
