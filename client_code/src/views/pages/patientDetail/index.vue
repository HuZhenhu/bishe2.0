<template>
  <div class="patient-detail-page">
    <!-- 页面加载中 -->
    <div v-if="pageLoading" class="loading-container">
      <el-skeleton :rows="10" animated />
    </div>

    <!-- 主内容 -->
    <div v-else class="content-container">
      <!-- 页面头部 -->
      <div class="page-header">
        <div class="header-left">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item :to="{ path: fromGeren ? '/index/gerenjiankangxinxiList' : '/index/doctorDashboard' }">{{ fromGeren ? '个人健康信息' : '医生工作台' }}</el-breadcrumb-item>
            <el-breadcrumb-item>患者详情分析</el-breadcrumb-item>
          </el-breadcrumb>
          <h2 class="page-title">{{ patientInfo.xingming || '患者' }} - 病情分析报告
            <span class="patient-meta" v-if="patientInfo.xingbie || patientInfo.huanzhe">
              ({{ patientInfo.xingbie || '--' }} | ID: {{ patientInfo.huanzhe || '--' }})
            </span>
          </h2>
        </div>
        <div class="header-right">
          <el-button class="back-btn" @click="goBack">返回</el-button>
          <span class="update-time">更新时间: {{ diagnosisData.analysisTime || '--' }}</span>
          <el-button type="primary" @click="refreshData" :loading="loading">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
          <!-- 生成报告按钮暂不开放 -->
          <!-- <el-button type="success" @click="generateReport">
            <el-icon><Document /></el-icon>
            生成报告
          </el-button> -->
        </div>
      </div>

      <!-- 智能诊断摘要卡片 -->
      <div class="diagnosis-summary-card">
        <div class="card-header">
          <h3><el-icon><DocumentChecked /></el-icon> 智能诊断摘要</h3>
          <el-tag :type="getRiskTagType(diagnosisData.riskLevel)" size="large" effect="dark">
            {{ diagnosisData.riskLevel || '未评估' }}
          </el-tag>
        </div>
        <div class="summary-content">
          <div class="summary-left">
            <div class="diagnosis-section">
              <label>主要诊断</label>
              <div class="diagnosis-value">
                <el-tag v-for="d in diagnosisData.diagnosis" :key="d" type="danger" size="small" class="diagnosis-tag">
                  {{ d }}
                </el-tag>
                <span v-if="!diagnosisData.diagnosis?.length">暂无明确诊断</span>
              </div>
            </div>
            <div class="risk-section">
              <label>风险评分</label>
              <div class="risk-score-container">
                <el-progress
                  :percentage="diagnosisData.riskScore || 0"
                  :status="getRiskProgressStatus(diagnosisData.riskLevel)"
                  :stroke-width="20"
                  :text-inside="true"
                />
                <span class="score-text">{{ diagnosisData.riskScore || 0 }}分</span>
              </div>
            </div>
            <div class="factors-section" v-if="diagnosisData.riskFactors?.length">
              <label>关键发现</label>
              <ul class="factors-list">
                <li v-for="factor in diagnosisData.riskFactors" :key="factor">
                  <el-icon><Warning /></el-icon> {{ factor }}
                </li>
              </ul>
            </div>
          </div>
          <div class="summary-right">
            <div class="cv-risk-section">
              <label>心血管并发症风险</label>
              <div class="cv-risk-value">
                <span class="risk-percent">{{ diagnosisData.cardiovascularRisk?.tenYearRisk || '--' }}</span>
                <el-tag :type="getCVRiskTagType(diagnosisData.cardiovascularRisk?.level)" size="small">
                  {{ diagnosisData.cardiovascularRisk?.level || '--' }}
                </el-tag>
              </div>
              <p class="cv-risk-desc">10年心脑血管事件风险预测</p>
            </div>
            <div class="doctor-section" v-if="diagnosisData.attendingDoctor">
              <label>主治医生</label>
              <div class="doctor-name">
                <el-icon><User /></el-icon>
                <span>{{ diagnosisData.attendingDoctor }}</span>
              </div>
            </div>
            <div class="ai-summary-section" v-if="diagnosisData.aiSummary">
              <label>AI建议摘要</label>
              <p class="ai-summary-text">{{ diagnosisData.aiSummary }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 趋势图区域 -->
      <div class="charts-section">
        <!-- 血压趋势图 -->
        <div class="chart-card">
          <div class="card-header">
            <h3><el-icon><TrendCharts /></el-icon> 血压趋势图</h3>
<el-radio-group v-model="bpDays" size="small" @change="loadBPTrend">
              <el-radio-button :value="1">1天</el-radio-button>
              <el-radio-button :value="7">7天</el-radio-button>
              <el-radio-button :value="30">30天</el-radio-button>
              <el-radio-button :value="60">60天</el-radio-button>
              <el-radio-button :value="90">90天</el-radio-button>
            </el-radio-group>
          </div>
          <div class="chart-body">
            <div ref="bpChartRef" class="chart-container" v-loading="bpLoading"></div>
            <div class="chart-stats">
              <div class="stat-item">
                <label>平均收缩压</label>
                <span class="value">{{ bpData.statistics?.systolic_avg || '--' }}</span>
                <span class="unit">mmHg</span>
              </div>
              <div class="stat-item">
                <label>平均舒张压</label>
                <span class="value">{{ bpData.statistics?.diastolic_avg || '--' }}</span>
                <span class="unit">mmHg</span>
              </div>
              <div class="stat-item">
                <label>达标率</label>
                <span class="value highlight">{{ bpData.statistics?.control_rate || 0 }}</span>
                <span class="unit">%</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 血糖趋势图 -->
        <div class="chart-card">
          <div class="card-header">
            <h3><el-icon><Sugar /></el-icon> 血糖趋势图</h3>
            <el-radio-group v-model="bsDays" size="small" @change="loadBSTrend">
              <el-radio-button :value="1">1天</el-radio-button>
              <el-radio-button :value="7">7天</el-radio-button>
              <el-radio-button :value="30">30天</el-radio-button>
              <el-radio-button :value="60">60天</el-radio-button>
              <el-radio-button :value="90">90天</el-radio-button>
            </el-radio-group>
          </div>
          <div class="chart-body">
            <div ref="bsChartRef" class="chart-container" v-loading="bsLoading"></div>
            <div class="chart-stats">
              <div class="stat-item">
                <label>平均血糖</label>
                <span class="value">{{ bsData.statistics?.avg || '--' }}</span>
                <span class="unit">mmol/L</span>
              </div>
              <div class="stat-item">
                <label>TIR达标率</label>
                <span class="value highlight">{{ bsData.statistics?.tir || 0 }}</span>
                <span class="unit">%</span>
              </div>
              <div class="stat-item" v-if="bsData.low_sugar_events?.length">
                <label>低血糖事件</label>
                <span class="value danger">{{ bsData.low_sugar_events?.length || 0 }}</span>
                <span class="unit">次</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 体重/BMI趋势图 -->
        <div class="chart-card">
          <div class="card-header">
            <h3><el-icon><DataLine /></el-icon> 体重/BMI趋势图</h3>
            <el-radio-group v-model="weightDays" size="small" @change="loadWeightTrend">
              <el-radio-button :value="7">7天</el-radio-button>
              <el-radio-button :value="30">30天</el-radio-button>
              <el-radio-button :value="90">90天</el-radio-button>
            </el-radio-group>
          </div>
          <div class="chart-body">
            <div ref="weightChartRef" class="chart-container" v-loading="weightLoading"></div>
            <div class="chart-stats">
              <div class="stat-item">
                <label>当前体重</label>
                <span class="value">{{ weightData.statistics?.weight_avg || '--' }}</span>
                <span class="unit">kg</span>
              </div>
              <div class="stat-item">
                <label>当前BMI</label>
                <span class="value" :class="getBMIClass(weightData.statistics?.bmi_latest)">
                  {{ weightData.statistics?.bmi_latest || '--' }}
                </span>
                <span class="unit">kg/m²</span>
              </div>
              <div class="stat-item">
                <label>体重变化</label>
                <span class="value" :class="weightData.statistics?.weight_change > 0 ? 'danger' : 'success'">
                  {{ weightData.statistics?.weight_change > 0 ? '+' : '' }}{{ weightData.statistics?.weight_change || 0 }}
                </span>
                <span class="unit">kg</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 详细指标分析表 -->
      <div class="indicators-card">
        <div class="card-header">
          <h3><el-icon><List /></el-icon> 详细指标分析表</h3>
        </div>
        <el-table :data="indicatorsData.indicators" style="width: 100%" stripe>
          <el-table-column prop="name" label="指标" width="120" />
          <el-table-column label="最新值" width="120">
            <template #default="{ row }">
              <span :class="'status-' + row.status_class">{{ row.value }}</span>
              <span class="unit">{{ row.unit }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="reference_range" label="参考范围" width="120" />
          <el-table-column prop="trend" label="趋势" width="80" align="center">
            <template #default="{ row }">
              <span :class="'trend-' + row.trend">{{ row.trend }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="status" label="评价" width="100">
            <template #default="{ row }">
              <el-tag :type="getStatusTagType(row.status_class)" size="small">
                {{ row.status }}
              </el-tag>
            </template>
          </el-table-column>
        </el-table>
      </div>

      <!-- 智能建议 -->
      <div class="recommendations-card">
        <div class="card-header">
          <h3><el-icon><MagicStick /></el-icon> 智能建议</h3>
        </div>

        <div class="recommendations-content">
          <!-- 用药调整建议 -->
          <div class="recommendation-section" v-if="recommendations.medication?.length">
            <h4><el-icon><FirstAidKit /></el-icon> 用药调整建议</h4>
            <div class="advice-list">
              <div v-for="(item, index) in recommendations.medication" :key="index" class="advice-item">
                <el-tag :type="getAdviceTagType(item.type)" size="small">{{ item.type }}</el-tag>
                <div class="advice-content">
                  <p class="advice-title">{{ item.content }}</p>
                  <p class="advice-detail">{{ item.detail }}</p>
                </div>
              </div>
            </div>
          </div>

          <!-- 生活方式建议 -->
          <div class="recommendation-section" v-if="recommendations.lifestyle?.length">
            <h4><el-icon><Apple /></el-icon> 生活方式建议</h4>
            <div class="advice-list">
              <div v-for="(item, index) in recommendations.lifestyle" :key="index" class="advice-item">
                <el-tag type="info" size="small">{{ item.category }}</el-tag>
                <div class="advice-content">
                  <p class="advice-title">{{ item.content }}</p>
                  <p class="advice-detail">{{ item.detail }}</p>
                </div>
              </div>
            </div>
          </div>

          <!-- 检查建议 -->
          <div class="recommendation-section" v-if="recommendations.examination?.length">
            <h4><el-icon><Calendar /></el-icon> 检查建议</h4>
            <div class="examination-list">
              <div v-for="(item, index) in recommendations.examination" :key="index" class="examination-item">
                <span class="urgency" :class="'urgency-' + item.urgency">{{ item.urgency }}</span>
                <span class="exam-name">{{ item.content }}</span>
                <span class="exam-reason">{{ item.reason }}</span>
              </div>
            </div>
          </div>

          <!-- 随访计划 -->
          <div class="recommendation-section" v-if="recommendations.followup">
            <h4><el-icon><Clock /></el-icon> 随访计划</h4>
            <div class="followup-plan">
              <div class="followup-item">
                <label>下次复诊时间</label>
                <span class="followup-value">{{ recommendations.followup.next_visit }}</span>
              </div>
              <div class="followup-item">
                <label>复诊频率</label>
                <span class="followup-value">{{ recommendations.followup.frequency }}</span>
              </div>
              <div class="followup-item">
                <label>监测项目</label>
                <div class="monitoring-list">
                  <el-tag v-for="m in recommendations.followup.monitoring" :key="m" size="small" type="warning">
                    {{ m }}
                  </el-tag>
                </div>
              </div>
              <div class="followup-alert" v-if="recommendations.followup.alert">
                <el-icon><Warning /></el-icon>
                {{ recommendations.followup.alert }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 深度分析区域 -->
      <div class="deep-analysis-section">
        <h2 class="section-title"><el-icon><DataAnalysis /></el-icon> 深度分析</h2>

        <div class="deep-analysis-grid">
          <!-- 血压变异性分析（箱线图） -->
          <div class="analysis-card">
            <div class="card-header">
              <h3><el-icon><DataBoard /></el-icon> 血压变异性分析</h3>
            </div>
            <div class="chart-body">
              <div ref="boxplotChartRef" class="chart-container" v-loading="boxplotLoading"></div>
              <div class="variability-stats" v-if="bpVariability.variability">
                <div class="stat-item">
                  <label>标准差</label>
                  <span class="value">{{ bpVariability.variability.std }}</span>
                </div>
                <div class="stat-item">
                  <label>变异系数</label>
                  <span class="value">{{ bpVariability.variability.cv }}%</span>
                </div>
                <div class="stat-item">
                  <label>评估</label>
                  <span class="value" :class="bpVariability.variability.assessment?.includes('大') ? 'danger' : 'success'">
                    {{ bpVariability.variability.assessment }}
                  </span>
                </div>
              </div>
            </div>
          </div>

          <!-- 心血管风险评估（雷达图） -->
          <div class="analysis-card">
            <div class="card-header">
              <h3><el-icon><Aim /></el-icon> 心血管风险评估</h3>
              <el-tag :type="getRiskTagType(cvRadar.overallRisk)" size="small">
                {{ cvRadar.overallRisk || '--' }}
              </el-tag>
            </div>
            <div class="chart-body">
              <div ref="radarChartRef" class="chart-container" v-loading="radarLoading"></div>
              <div class="radar-dimensions">
                <div v-for="d in cvRadar.dimensions" :key="d.name" class="dimension-item">
                  <span class="dim-name">{{ d.name }}</span>
                  <el-progress :percentage="d.score" :stroke-width="8" :show-text="false"
                    :color="d.score >= 60 ? '#DC2626' : d.score >= 40 ? '#F59E0B' : '#10B981'" />
                  <el-tag :type="d.status === '危险' ? 'danger' : d.status === '注意' ? 'warning' : 'success'" size="small">
                    {{ d.status }}
                  </el-tag>
                </div>
              </div>
            </div>
          </div>

          <!-- 指标相关性热力图 -->
          <div class="analysis-card full-width">
            <div class="card-header">
              <h3><el-icon><DataAnalysis /></el-icon> 指标相关性热力图</h3>
              <span class="card-subtitle">Pearson相关系数矩阵</span>
            </div>
            <div class="chart-body">
              <div ref="corrChartRef" class="chart-container" v-loading="corrLoading" style="height: 360px;"></div>
              <div class="chart-stats" v-if="corrPairs.length > 0">
                <div class="stat-item" v-for="pair in corrPairs.slice(0, 3)" :key="pair.metric1 + pair.metric2"
                  :class="'corr-' + pair.direction">
                  <label>{{ pair.metric1 }} ↔ {{ pair.metric2 }}</label>
                  <span class="value" :class="Math.abs(pair.correlation) > 0.5 ? 'highlight' : ''">
                    {{ pair.correlation > 0 ? '+' : '' }}{{ pair.correlation }}
                  </span>
                  <el-tag :type="pair.strength === '强' ? 'danger' : pair.strength === '中' ? 'warning' : 'info'" size="small">
                    {{ pair.strength }}·{{ pair.direction }}
                  </el-tag>
                </div>
              </div>
            </div>
          </div>

          <!-- 并发症风险矩阵 -->
          <div class="analysis-card full-width">
            <div class="card-header">
              <h3><el-icon><Grid /></el-icon> 并发症风险矩阵</h3>
            </div>
            <div class="matrix-container">
              <table class="risk-matrix-table">
                <thead>
                  <tr>
                    <th>并发症</th>
                    <th v-for="factor in complicationMatrix.risk_factors" :key="factor">{{ factor }}</th>
                    <th>风险等级</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="row in complicationMatrix.risk_matrix" :key="row.complication">
                    <td class="complication-name">{{ row.complication }}</td>
                    <td v-for="factor in complicationMatrix.risk_factors" :key="factor"
                        :class="'risk-level-' + row.risks[factor]">
                      {{ row.risks[factor] || 0 }}
                    </td>
                    <td>
                      <el-tag :type="row.riskLevel === '高危' ? 'danger' : row.riskLevel === '中危' ? 'warning' : 'success'" size="small">
                        {{ row.riskLevel }}
                      </el-tag>
                    </td>
                  </tr>
                </tbody>
              </table>
              <div class="matrix-legend">
                <span class="legend-item"><span class="legend-box risk-level-0"></span> 无风险</span>
                <span class="legend-item"><span class="legend-box risk-level-1"></span> 低风险</span>
                <span class="legend-item"><span class="legend-box risk-level-2"></span> 中风险</span>
                <span class="legend-item"><span class="legend-box risk-level-3"></span> 高风险</span>
              </div>
            </div>
          </div>

          <!-- 治疗效果追踪 -->
          <div class="analysis-card full-width">
            <div class="card-header">
              <h3><el-icon><TrendCharts /></el-icon> 治疗效果追踪</h3>
              <el-tag type="info" size="small">对比近3个月数据</el-tag>
            </div>
            <div class="tracking-content">
              <div class="overall-evaluation">
                <el-icon :class="treatmentTracking.overall_evaluation?.includes('改善') ? 'success-icon' : 'warning-icon'">
                  <component :is="treatmentTracking.overall_evaluation?.includes('改善') ? 'CircleCheck' : 'Warning'" />
                </el-icon>
                <span>{{ treatmentTracking.overall_evaluation || '暂无数据' }}</span>
              </div>
              <el-table :data="treatmentTracking.indicators_tracking" style="width: 100%" stripe size="small">
                <el-table-column prop="name" label="指标" width="100" />
                <el-table-column label="当前值" width="120">
                  <template #default="{ row }">
                    <span :class="row.achieved ? 'success' : 'danger'">{{ row.current }}</span>
                  </template>
                </el-table-column>
                <el-table-column prop="previous" label="3个月前" width="100" />
                <el-table-column label="变化" width="100">
                  <template #default="{ row }">
                    <span :class="row.change < 0 ? 'success' : row.change > 0 ? 'danger' : ''">
                      {{ row.change > 0 ? '+' : '' }}{{ row.change }}
                    </span>
                  </template>
                </el-table-column>
                <el-table-column prop="trend" label="趋势" width="80">
                  <template #default="{ row }">
                    <span :class="'trend-' + row.trend">{{ row.trend }}</span>
                  </template>
                </el-table-column>
                <el-table-column label="达标" width="80">
                  <template #default="{ row }">
                    <el-tag :type="row.achieved ? 'success' : 'danger'" size="small">
                      {{ row.achieved ? '达标' : '未达标' }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="evaluation" label="评价">
                  <template #default="{ row }">
                    <el-tag :type="row.evaluation === '改善' ? 'success' : row.evaluation === '恶化' ? 'danger' : 'info'" size="small">
                      {{ row.evaluation }}
                    </el-tag>
                  </template>
                </el-table-column>
              </el-table>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useStore } from 'vuex'
import { getCurrentInstance } from 'vue'
import * as echarts from 'echarts'
import {
  Refresh, Document, DocumentChecked, TrendCharts, Sugar, DataLine,
  List, MagicStick, FirstAidKit, Apple, Calendar, Clock, Warning,
  DataAnalysis, DataBoard, Aim, Grid, CircleCheck
} from '@element-plus/icons-vue'

const router = useRouter()
const store = useStore()
const context = getCurrentInstance()?.appContext.config.globalProperties

// 返回看板
const goBack = () => {
  if (fromGeren.value) {
    router.push('/index/gerenjiankangxinxiList')
  } else {
    router.push('/index/doctorDashboard')
  }
}
const route = useRoute()

// 患者ID
const patientId = computed(() => route.query.patientId || route.query.patient_id || route.query.huanzhe || route.query.id)

// 是否从个人健康信息列表进入
const fromGeren = computed(() => {
  const role = localStorage.getItem('frontRole')
  return role !== 'yisheng' && role !== '医生'
})

// 加载状态
const pageLoading = ref(true)
const loading = ref(false)
const bpLoading = ref(false)
const bsLoading = ref(false)
const weightLoading = ref(false)
const aiLoading = ref(false)

// 患者信息
const patientInfo = ref({})

// 监听患者ID变化（点击上一位/下一位时刷新数据）
watch(patientId, async (newId) => {
  if (newId) {
    pageLoading.value = true
    try {
      await Promise.all([
        loadDiagnosis(),
        loadBPTrend(),
        loadBSTrend(),
        loadWeightTrend(),
        loadIndicators(),
        loadAIRecommendations(),
        loadBPVariability(),
        loadCVRadar(),
        loadComplicationMatrix(),
        loadTreatmentTracking()
      ])
    } finally {
      pageLoading.value = false
    }
  }
})

// 诊断数据
const diagnosisData = ref({
  diagnosis: {},
  risk: {},
  cardiovascular_risk: {}
})

// 趋势图天数选择
const bpDays = ref(1)
const bsDays = ref(1)
const weightDays = ref(7)

// 血压数据
const bpData = ref({ statistics: {} })
const bpChartRef = ref(null)
let bpChart = null

// 血糖数据
const bsData = ref({ statistics: {} })
const bsChartRef = ref(null)
let bsChart = null

// 体重数据
const weightData = ref({ statistics: {} })
const weightChartRef = ref(null)
let weightChart = null

// 指标数据
const indicatorsData = ref({ indicators: [] })

// AI建议
const recommendations = ref({
  medication: [],
  lifestyle: [],
  examination: [],
  followup: null,
  ai_summary: ''
})

// ============== 深度分析数据 ==============
const boxplotLoading = ref(false)
const radarLoading = ref(false)

// 血压变异性数据
const bpVariability = ref({ variability: {} })
const boxplotChartRef = ref(null)
let boxplotChart = null

// 心血管雷达图数据
const cvRadar = ref({ dimensions: [] })
const radarChartRef = ref(null)
let radarChart = null

// 指标相关性热力图
const corrLoading = ref(false)
const corrData = ref({ indicators: [], correlationMatrix: [], correlationPairs: [] })
const corrPairs = computed(() => corrData.value.correlationPairs || corrData.value.correlation_pairs || [])
const corrChartRef = ref(null)
let corrChart = null

// 并发症风险矩阵
const complicationMatrix = ref({
  risk_matrix: [],
  risk_factors: [],
  complications: []
})

// 治疗效果追踪
const treatmentTracking = ref({
  indicators_tracking: [],
  overall_evaluation: ''
})

// 加载诊断数据
const loadDiagnosis = async () => {
  try {
    const res = await context?.$http({
      url: 'patient_analysis/diagnosis',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      diagnosisData.value = res.data.data
      patientInfo.value = {
        xingming: res.data.data.patientName,
        xingbie: res.data.data.patientGender,
        huanzhe: res.data.data.patientId
      }
    }
  } catch (error) {
    console.error('加载诊断数据失败:', error)
  }
}

// 加载血压趋势
const loadBPTrend = async () => {
  bpLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/bp_trend',
      method: 'get',
      params: { patient_id: patientId.value, days: bpDays.value, hourly: bpDays.value === 1 ? 'true' : 'false' }
    })
    if (res?.data?.code === 0) {
      const data = res.data.data
      bpData.value = {
        ...data,
        statistics: {
          systolic_avg: data.statistics?.systolicAvg,
          diastolic_avg: data.statistics?.diastolicAvg,
          control_rate: data.statistics?.controlRate
        }
      }
      await nextTick()
      renderBPChart(data)
    }
  } catch (error) {
    console.error('加载血压趋势失败:', error)
  } finally {
    bpLoading.value = false
  }
}

// 渲染血压趋势图
const renderBPChart = (data) => {
  if (!bpChartRef.value) return

  if (!bpChart) {
    bpChart = echarts.init(bpChartRef.value)
  }

  // 数据不足时显示提示
  if (!data?.timeline?.length || !data?.systolicData?.length) {
    bpChart.setOption({
      title: {
        text: '暂无足够数据展示',
        subtext: '请等待收集更多健康数据',
        left: 'center',
        top: 'center',
        textStyle: { color: '#999', fontSize: 14 },
        subtextStyle: { color: '#ccc', fontSize: 12 }
      },
      xAxis: { show: false },
      yAxis: { show: false },
      series: []
    })
    return
  }

  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'cross' }
    },
    legend: {
      data: ['收缩压', '舒张压'],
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
      data: data.timeline,
      axisLabel: {
        formatter: (value) => value ? value.substring(5, 10) : ''
      }
    },
    yAxis: [
      {
        type: 'value',
        name: '收缩压(mmHg)',
        min: 60,
        max: 200,
        axisLine: { show: true, lineStyle: { color: '#DC2626' } }
      },
      {
        type: 'value',
        name: '舒张压(mmHg)',
        min: 40,
        max: 140,
        axisLine: { show: true, lineStyle: { color: '#3B82F6' } }
      }
    ],
    series: [
      {
        name: '收缩压',
        type: 'line',
        yAxisIndex: 0,
        data: data.systolicData,
        lineStyle: { color: '#DC2626', width: 2 },
        itemStyle: { color: '#DC2626' },
        markLine: {
          silent: true,
          data: [
            { yAxis: 140, lineStyle: { color: '#F59E0B', type: 'dashed' }, label: { formatter: '正常上限' } },
            { yAxis: 180, lineStyle: { color: '#DC2626', type: 'dashed' }, label: { formatter: '警戒线' } }
          ]
        },
        markArea: {
          silent: true,
          data: [[
            { yAxis: 90 },
            { yAxis: 140 }
          ]],
          itemStyle: { color: 'rgba(16, 185, 129, 0.1)' }
        }
      },
      {
        name: '舒张压',
        type: 'line',
        yAxisIndex: 1,
        data: data.diastolicData,
        lineStyle: { color: '#3B82F6', width: 2 },
        itemStyle: { color: '#3B82F6' },
        markLine: {
          silent: true,
          data: [
            { yAxis: 90, lineStyle: { color: '#F59E0B', type: 'dashed' }, label: { formatter: '正常上限' } }
          ]
        }
      }
    ]
  }

  bpChart.setOption(option)
}

// 加载血糖趋势
const loadBSTrend = async () => {
  bsLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/bs_trend',
      method: 'get',
      params: { patient_id: patientId.value, days: bsDays.value, hourly: bsDays.value === 1 ? 'true' : 'false' }
    })
    if (res?.data?.code === 0) {
      const data = res.data.data
      bsData.value = {
        ...data,
        statistics: {
          avg: data.statistics?.avg,
          tir: data.statistics?.tir
        },
        low_sugar_events: data.low_sugar_events || []
      }
      await nextTick()
      renderBSChart(data)
    }
  } catch (error) {
    console.error('加载血糖趋势失败:', error)
  } finally {
    bsLoading.value = false
  }
}

// 渲染血糖趋势图
const renderBSChart = (data) => {
  console.log('renderBSChart called, data:', data)
  if (!bsChartRef.value) {
    console.log('bsChartRef is null, returning')
    return
  }

  if (!bsChart) {
    console.log('Initializing bsChart')
    bsChart = echarts.init(bsChartRef.value)
  }

  // 数据不足时显示提示
  if (!data?.timeline?.length || !data?.bloodSugarData?.length) {
    console.log('Data insufficient, timeline:', data?.timeline?.length, 'bloodSugarData:', data?.bloodSugarData?.length)
    bsChart.setOption({
      title: {
        text: '暂无足够数据展示',
        subtext: '请等待收集更多健康数据',
        left: 'center',
        top: 'center',
        textStyle: { color: '#999', fontSize: 14 },
        subtextStyle: { color: '#ccc', fontSize: 12 }
      },
      xAxis: { show: false },
      yAxis: { show: false },
      series: []
    })
    return
  }

  console.log('Data looks good, preparing chart...')
  console.log('  timeline sample:', data.timeline.slice(0, 3))
  console.log('  bloodSugarData sample:', data.bloodSugarData.slice(0, 3))

  const option = {
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['血糖'],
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
      data: data.timeline,
      show: true,
      axisLabel: {
        show: true,
        formatter: (value) => value ? value.substring(5, 10) : ''
      }
    },
    yAxis: {
      type: 'value',
      name: '血糖(mmol/L)',
      show: true,
      min: 0,
      max: 15
    },
    series: [
      {
        name: '血糖',
        type: 'line',
        data: data.bloodSugarData,
        lineStyle: { color: '#8B5CF6', width: 2 },
        itemStyle: { color: '#8B5CF6' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(139, 92, 246, 0.3)' },
            { offset: 1, color: 'rgba(139, 92, 246, 0.05)' }
          ])
        },
        markLine: {
          silent: true,
          data: [
            { yAxis: 3.9, lineStyle: { color: '#F59E0B', type: 'dashed' }, label: { formatter: '低血糖' } },
            { yAxis: 6.1, lineStyle: { color: '#10B981', type: 'dashed' }, label: { formatter: '正常上限' } },
            { yAxis: 7.0, lineStyle: { color: '#DC2626', type: 'dashed' }, label: { formatter: '糖尿病阈值' } }
          ]
        },
        markArea: {
          silent: true,
          data: [[
            { yAxis: 3.9 },
            { yAxis: 6.1 }
          ]],
          itemStyle: { color: 'rgba(16, 185, 129, 0.15)' }
        }
      }
    ]
  }

  // 标记低血糖事件
  if (data.low_sugar_events?.length) {
    const markPoints = data.low_sugar_events.map(e => ({
      coord: [e.index, e.value],
      name: '低血糖',
      itemStyle: { color: '#DC2626' }
    }))
    option.series[0].markPoint = {
      data: markPoints,
      symbol: 'triangle',
      symbolSize: 15
    }
  }

  bsChart.setOption(option)
}

// 加载体重趋势
const loadWeightTrend = async () => {
  weightLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/weight_trend',
      method: 'get',
      params: { patient_id: patientId.value, days: weightDays.value }
    })
    if (res?.data?.code === 0) {
      const data = res.data.data
      weightData.value = {
        ...data,
        statistics: {
          weight_avg: data.statistics?.weightAvg,
          weight_change: data.statistics?.weightChange,
          bmi_latest: data.statistics?.bmiLatest
        }
      }
      await nextTick()
      renderWeightChart(data)
    }
  } catch (error) {
    console.error('加载体重趋势失败:', error)
  } finally {
    weightLoading.value = false
  }
}

// 渲染体重趋势图
const renderWeightChart = (data) => {
  if (!weightChartRef.value) return

  if (!weightChart) {
    weightChart = echarts.init(weightChartRef.value)
  }

  // 数据不足时显示提示
  if (!data?.timeline?.length || !data?.weightData?.length) {
    weightChart.setOption({
      title: {
        text: '暂无足够数据展示',
        subtext: '请等待收集更多健康数据',
        left: 'center',
        top: 'center',
        textStyle: { color: '#999', fontSize: 14 },
        subtextStyle: { color: '#ccc', fontSize: 12 }
      },
      xAxis: { show: false },
      yAxis: { show: false },
      series: []
    })
    return
  }

  const option = {
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['体重', 'BMI'],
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
      data: data.timeline,
      axisLabel: {
        formatter: (value) => value ? value.substring(5, 10) : ''
      }
    },
    yAxis: [
      {
        type: 'value',
        name: '体重(kg)',
        position: 'left'
      },
      {
        type: 'value',
        name: 'BMI',
        position: 'right',
        min: 15,
        max: 35
      }
    ],
    series: [
      {
        name: '体重',
        type: 'line',
        yAxisIndex: 0,
        data: data.weightData,
        lineStyle: { color: '#2563EB', width: 2 },
        itemStyle: { color: '#2563EB' }
      },
      {
        name: 'BMI',
        type: 'line',
        yAxisIndex: 1,
        data: data.bmiData,
        lineStyle: { color: '#10B981', width: 2, type: 'dashed' },
        itemStyle: { color: '#10B981' },
        markLine: {
          silent: true,
          data: [
            { yAxis: 18.5, lineStyle: { color: '#3B82F6', type: 'dotted' } },
            { yAxis: 24, lineStyle: { color: '#F59E0B', type: 'dotted' } },
            { yAxis: 28, lineStyle: { color: '#DC2626', type: 'dotted' } }
          ]
        }
      }
    ]
  }

  weightChart.setOption(option)
}

// 加载指标分析
const loadIndicators = async () => {
  try {
    const res = await context?.$http({
      url: 'patient_analysis/indicators',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      indicatorsData.value = res.data.data
    }
  } catch (error) {
    console.error('加载指标分析失败:', error)
  }
}

// 加载AI建议
const loadAIRecommendations = async () => {
  aiLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/ai_recommendations',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      const data = res.data.data
      recommendations.value = {
        medication: data.medicationAdvice || [],
        lifestyle: data.lifestyleAdvice || [],
        examination: data.examinationAdvice || [],
        followup: data.followupPlan || null,
        ai_summary: data.aiSummary || ''
      }
    }
  } catch (error) {
    console.error('加载AI建议失败:', error)
  } finally {
    aiLoading.value = false
  }
}

// 刷新所有数据
const refreshData = async () => {
  loading.value = true
  try {
    await Promise.all([
      loadDiagnosis(),
      loadBPTrend(),
      loadBSTrend(),
      loadWeightTrend(),
      loadIndicators(),
      loadAIRecommendations(),
      loadBPVariability(),
      loadCVRadar(),
      loadCorrData(),
      loadComplicationMatrix(),
      loadTreatmentTracking()
    ])
  } finally {
    loading.value = false
  }
}

// ============== 深度分析方法 ==============

// 加载血压变异性分析
const loadBPVariability = async () => {
  boxplotLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/bp_variability',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      bpVariability.value = res.data.data
      await nextTick()
      renderBoxplotChart(res.data.data)
    }
  } catch (error) {
    console.error('加载血压变异性分析失败:', error)
  } finally {
    boxplotLoading.value = false
  }
}

// 渲染箱线图
const renderBoxplotChart = (data) => {
  if (!boxplotChartRef.value) return

  if (!boxplotChart) {
    boxplotChart = echarts.init(boxplotChartRef.value)
  }

  // 准备箱线图数据
  const periods = ['近7天', '近30天', '近90天', '全部']
  const systolicData = []
  const diastolicData = []
  const xAxisData = []

  periods.forEach(period => {
    const sysItem = data.boxplotData?.find(d => d.period === period && d.metric === '收缩压')
    const diaItem = data.boxplotData?.find(d => d.period === period && d.metric === '舒张压')

    if (sysItem) {
      xAxisData.push(period)
      systolicData.push([sysItem.min, sysItem.q1, sysItem.median, sysItem.q3, sysItem.max])
      diastolicData.push(diaItem ? [diaItem.min, diaItem.q1, diaItem.median, diaItem.q3, diaItem.max] : [])
    }
  })

  const option = {
    tooltip: {
      trigger: 'item',
      formatter: (params) => {
        const data = params.data
        return `${params.name}<br/>
          最小值: ${data[1]}<br/>
          Q1: ${data[2]}<br/>
          中位数: ${data[3]}<br/>
          Q3: ${data[4]}<br/>
          最大值: ${data[5]}`
      }
    },
    legend: {
      data: ['收缩压', '舒张压'],
      bottom: 0
    },
    grid: {
      left: '10%',
      right: '10%',
      bottom: '18%',
      top: '10%'
    },
    xAxis: {
      type: 'category',
      axisLabel: { margin: 12 },
      data: xAxisData
    },
    yAxis: {
      type: 'value',
      name: 'mmHg',
      min: 40,
      max: 200
    },
    series: [
      {
        name: '收缩压',
        type: 'boxplot',
        data: systolicData,
        itemStyle: { color: '#DC2626', borderColor: '#DC2626' }
      },
      {
        name: '舒张压',
        type: 'boxplot',
        data: diastolicData,
        itemStyle: { color: '#3B82F6', borderColor: '#3B82F6' }
      }
    ]
  }

  boxplotChart.setOption(option)
}

// 加载心血管风险评估
const loadCVRadar = async () => {
  radarLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/cv_radar',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      cvRadar.value = res.data.data
      await nextTick()
      renderRadarChart(res.data.data)
    }
  } catch (error) {
    console.error('加载心血管风险评估失败:', error)
  } finally {
    radarLoading.value = false
  }
}

// 渲染雷达图
const renderRadarChart = (data) => {
  if (!radarChartRef.value) return

  if (!radarChart) {
    radarChart = echarts.init(radarChartRef.value)
  }

  const indicator = data.dimensions?.map(d => ({
    name: d.name,
    max: 100
  }))

  const option = {
    tooltip: {},
    radar: {
      indicator: indicator,
      radius: '65%'
    },
    series: [{
      type: 'radar',
      data: [{
        value: data.dimensions?.map(d => d.score),
        name: '风险评分',
        areaStyle: {
          color: 'rgba(220, 38, 38, 0.3)'
        },
        lineStyle: {
          color: '#DC2626'
        },
        itemStyle: {
          color: '#DC2626'
        }
      }]
    }]
  }

  radarChart.setOption(option)
}

// 加载指标相关性热力图
const loadCorrData = async () => {
  corrLoading.value = true
  try {
    const res = await context?.$http({
      url: 'patient_analysis/correlation',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      corrData.value = res.data.data
      await nextTick()
      renderCorrChart(res.data.data)
    }
  } catch (error) {
    console.error('加载相关性热力图失败:', error)
  } finally {
    corrLoading.value = false
  }
}

const renderCorrChart = (data) => {
  if (!corrChartRef.value) return
  if (!corrChart) {
    corrChart = echarts.init(corrChartRef.value)
  }
  const indicators = data.indicators || []
  const matrix = data.correlationMatrix || data.correlation_matrix || []
  if (indicators.length === 0 || matrix.length === 0) return

  // 构建热力图数据: [col, row, value]
  const heatData = []
  const xAxis = indicators
  const yAxis = [...indicators].reverse()
  for (let i = 0; i < indicators.length; i++) {
    for (let j = 0; j < indicators.length; j++) {
      heatData.push([j, indicators.length - 1 - i, matrix[i][j]])
    }
  }

  const option = {
    tooltip: {
      formatter: function(p) {
        return xAxis[p.value[0]] + ' × ' + yAxis[p.value[1]] +
          '<br/>Pearson r = ' + p.value[2].toFixed(3)
      }
    },
    grid: { left: 70, right: 40, top: 10, bottom: 50 },
    xAxis: {
      type: 'category',
      data: xAxis,
      axisLabel: { rotate: 30, fontSize: 10, color: '#374151' },
      position: 'bottom'
    },
    yAxis: {
      type: 'category',
      data: yAxis,
      axisLabel: { fontSize: 10, color: '#374151' }
    },
    visualMap: {
      min: -1,
      max: 1,
      calculable: true,
      orient: 'vertical',
      right: 5,
      top: 'center',
      text: ['1', '0', '-1'],
      textStyle: { fontSize: 9 },
      inRange: {
        color: ['#2563EB', '#DBEAFE', '#FFFFFF', '#FEE2E2', '#DC2626']
      }
    },
    series: [{
      type: 'heatmap',
      data: heatData,
      label: {
        show: true,
        fontSize: 10,
        formatter: function(p) { return p.value[2].toFixed(2) }
      },
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowColor: 'rgba(0,0,0,0.3)'
        }
      },
      itemStyle: {
        borderColor: '#fff',
        borderWidth: 2
      }
    }]
  }
  corrChart.setOption(option, true)
}

// 加载并发症风险矩阵
const loadComplicationMatrix = async () => {
  try {
    const res = await context?.$http({
      url: 'patient_analysis/complication_matrix',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      const data = res.data.data
      complicationMatrix.value = {
        risk_matrix: data.riskMatrix || [],
        risk_factors: data.riskFactors || [],
        complications: data.complications || []
      }
    }
  } catch (error) {
    console.error('加载并发症风险矩阵失败:', error)
  }
}

// 加载治疗效果追踪
const loadTreatmentTracking = async () => {
  try {
    const res = await context?.$http({
      url: 'patient_analysis/treatment_tracking',
      method: 'get',
      params: { patient_id: patientId.value }
    })
    if (res?.data?.code === 0) {
      const data = res.data.data
      treatmentTracking.value = {
        indicators_tracking: data.indicatorsTracking || [],
        overall_evaluation: data.overallEvaluation || ''
      }
    }
  } catch (error) {
    console.error('加载治疗效果追踪失败:', error)
  }
}

// 生成报告
const generateReport = async () => {
  if (!patientId.value) {
    context?.$toolUtil.message('缺少患者ID', 'error')
    return
  }

  try {
    // 先获取患者信息
    const patientRes = await context?.$http({
      url: 'yonghu/info/' + patientId.value,
      method: 'get'
    })

    let patientAccount = patientId.value
    if (patientRes?.data?.code === 0 && patientRes.data.data?.yonghuzhanghao) {
      patientAccount = patientRes.data.data.yonghuzhanghao
    }

    const res = await context?.$http({
      url: 'smartreport/generate',
      method: 'post',
      data: {
        patient_id: patientAccount,
        format: 'html',
        include_history: true
      }
    })
    if (res?.data?.code === 0) {
      context?.$toolUtil.message('报告生成成功', 'success')
      if (res.data.data.downloadUrl) {
        window.open(res.data.data.downloadUrl, '_blank')
      }
    } else {
      context?.$toolUtil.message(res.data?.msg || '报告生成失败', 'error')
    }
  } catch (error) {
    console.error('生成报告失败:', error)
    context?.$toolUtil.message('报告生成失败', 'error')
  }
}

// 工具函数
const getRiskTagType = (level) => {
  switch (level) {
    case '高危': return 'danger'
    case '中危': return 'warning'
    default: return 'success'
  }
}

const getRiskProgressStatus = (level) => {
  switch (level) {
    case '高危': return 'exception'
    case '中危': return 'warning'
    default: return 'success'
  }
}

const getCVRiskTagType = (level) => {
  switch (level) {
    case '高风险': return 'danger'
    case '中风险': return 'warning'
    default: return 'success'
  }
}

const getBMIClass = (bmi) => {
  if (!bmi) return ''
  if (bmi >= 28) return 'danger'
  if (bmi >= 24) return 'warning'
  return 'success'
}

const getStatusTagType = (status) => {
  switch (status) {
    case 'danger': return 'danger'
    case 'warning': return 'warning'
    default: return 'success'
  }
}

const getAdviceTagType = (type) => {
  switch (type) {
    case '紧急': return 'danger'
    case '重要': return 'warning'
    default: return 'info'
  }
}

// 窗口大小变化处理
const handleResize = () => {
  bpChart?.resize()
  bsChart?.resize()
  weightChart?.resize()
  boxplotChart?.resize()
  radarChart?.resize()
}

// 初始化
onMounted(async () => {
  if (!patientId.value) {
    context?.$toolUtil.message('缺少患者ID', 'error')
    router.back()
    return
  }

  pageLoading.value = true
  try {
    await Promise.all([
      loadDiagnosis(),
      loadBPTrend(),
      loadBSTrend(),
      loadWeightTrend(),
      loadIndicators(),
      loadAIRecommendations(),
      loadBPVariability(),
      loadCVRadar(),
      loadCorrData(),
      loadComplicationMatrix(),
      loadTreatmentTracking()
    ])
  } finally {
    pageLoading.value = false
  }

  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  bpChart?.dispose()
  bsChart?.dispose()
  weightChart?.dispose()
  boxplotChart?.dispose()
  radarChart?.dispose()
  corrChart?.dispose()
})
</script>

<style lang="scss" scoped>
.patient-detail-page {
  padding: 20px;
  background: #F5F7FA;
  min-height: calc(100vh - 120px);
}

.loading-container {
  padding: 40px;
  max-width: 1200px;
  margin: 0 auto;
}

.content-container {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
  background: #fff;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);

  .header-left {
    .page-title {
      margin: 10px 0 0;
      font-size: 22px;
      font-weight: 600;
      color: #1F2937;

      .patient-meta {
        font-size: 14px;
        font-weight: normal;
        color: #666;
        margin-left: 10px;
      }
    }
  }

  .header-right {
    display: flex;
    align-items: center;
    gap: 15px;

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
      color: #6B7280;
      font-size: 14px;
    }
  }
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;

  h3 {
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 0;
    font-size: 18px;
    font-weight: 600;
    color: #1F2937;
  }
}

// 智能诊断摘要卡片
.diagnosis-summary-card {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);

  .summary-content {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 30px;
  }

  .summary-left, .summary-right {
    label {
      display: block;
      font-size: 14px;
      color: #6B7280;
      margin-bottom: 8px;
    }
  }

  .diagnosis-value {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;

    .diagnosis-tag {
      margin: 0;
    }
  }

  .risk-score-container {
    display: flex;
    align-items: center;
    gap: 15px;

    .el-progress {
      flex: 1;
    }

    .score-text {
      font-size: 18px;
      font-weight: 600;
      color: #1F2937;
    }
  }

  .factors-list {
    margin: 0;
    padding-left: 0;
    list-style: none;

    li {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 6px 0;
      color: #DC2626;
      font-size: 14px;

      .el-icon {
        font-size: 16px;
      }
    }
  }

  .cv-risk-section {
    margin-bottom: 20px;

    .cv-risk-value {
      display: flex;
      align-items: center;
      gap: 10px;

      .risk-percent {
        font-size: 32px;
        font-weight: 700;
        color: #1F2937;
      }
    }

    .cv-risk-desc {
      margin: 8px 0 0;
      font-size: 12px;
      color: #9CA3AF;
    }
  }

  .doctor-section {
    margin-bottom: 20px;

    .doctor-name {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 18px;
      font-weight: 600;
      color: #374151;
      margin-top: 8px;
    }
  }

  .ai-summary-text {
    background: #F0FDF4;
    border-left: 4px solid #10B981;
    padding: 12px 16px;
    border-radius: 0 8px 8px 0;
    font-size: 14px;
    color: #065F46;
    line-height: 1.6;
    margin: 0;
  }
}

// 趋势图区域
.charts-section {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 20px;
}

.chart-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);

  .chart-container {
    height: 280px;
    width: 100%;
  }

  .chart-stats {
    display: flex;
    justify-content: space-around;
    margin-top: 15px;
    padding-top: 15px;
    border-top: 1px solid #E5E7EB;

    .stat-item {
      text-align: center;

      label {
        display: block;
        font-size: 12px;
        color: #6B7280;
        margin-bottom: 4px;
      }

      .value {
        font-size: 20px;
        font-weight: 600;
        color: #1F2937;

        &.highlight {
          color: #2563EB;
        }

        &.danger {
          color: #DC2626;
        }

        &.success {
          color: #10B981;
        }
      }

      .unit {
        font-size: 12px;
        color: #9CA3AF;
        margin-left: 2px;
      }
    }
  }
}

// 详细指标分析表
.indicators-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);

  .status-normal { color: #10B981; }
  .status-warning { color: #F59E0B; }
  .status-danger { color: #DC2626; }

  .trend-↑ { color: #DC2626; font-weight: bold; }
  .trend-↓ { color: #10B981; font-weight: bold; }
  .trend-→ { color: #6B7280; }

  .unit {
    color: #9CA3AF;
    font-size: 12px;
    margin-left: 4px;
  }
}

// AI智能建议
.recommendations-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);

  .recommendations-content {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 30px;
  }

  .recommendation-section {
    h4 {
      display: flex;
      align-items: center;
      gap: 8px;
      margin: 0 0 15px;
      font-size: 16px;
      font-weight: 600;
      color: #1F2937;
    }
  }

  .advice-list {
    .advice-item {
      display: flex;
      gap: 12px;
      padding: 12px;
      background: #F9FAFB;
      border-radius: 8px;
      margin-bottom: 10px;

      .advice-content {
        flex: 1;

        .advice-title {
          margin: 0 0 4px;
          font-weight: 500;
          color: #1F2937;
        }

        .advice-detail {
          margin: 0;
          font-size: 13px;
          color: #6B7280;
        }
      }
    }
  }

  .examination-list {
    .examination-item {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 10px 0;
      border-bottom: 1px dashed #E5E7EB;

      &:last-child {
        border-bottom: none;
      }

      .urgency {
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 12px;
        font-weight: 500;

        &.urgency-立即 { background: #FEE2E2; color: #DC2626; }
        &.urgency-1个月内 { background: #FEF3C7; color: #D97706; }
        &.urgency-3个月内 { background: #DBEAFE; color: #2563EB; }
        &.urgency-建议 { background: #F3F4F6; color: #6B7280; }
      }

      .exam-name {
        flex: 1;
        font-weight: 500;
        color: #1F2937;
      }

      .exam-reason {
        font-size: 13px;
        color: #6B7280;
      }
    }
  }

  .followup-plan {
    .followup-item {
      display: flex;
      align-items: center;
      margin-bottom: 12px;

      label {
        width: 100px;
        font-size: 14px;
        color: #6B7280;
      }

      .followup-value {
        font-weight: 500;
        color: #1F2937;
      }

      .monitoring-list {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
      }
    }

    .followup-alert {
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 12px;
      background: #FEF3C7;
      border-radius: 8px;
      margin-top: 15px;
      color: #92400E;
      font-size: 14px;
    }
  }
}

// 深度分析区域
.deep-analysis-section {
  margin-top: 30px;

  .section-title {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 20px;
    font-weight: 600;
    color: #1F2937;
    margin-bottom: 20px;
    padding-bottom: 10px;
    border-bottom: 2px solid #E5E7EB;
  }

  .deep-analysis-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
  }

  .analysis-card {
    background: #fff;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);

    &.full-width {
      grid-column: 1 / -1;
    }

    .chart-container {
      height: 250px;
      width: 100%;
    }

    .variability-stats {
      display: flex;
      justify-content: space-around;
      margin-top: 15px;
      padding-top: 15px;
      border-top: 1px solid #E5E7EB;

      .stat-item {
        text-align: center;

        label {
          display: block;
          font-size: 12px;
          color: #6B7280;
          margin-bottom: 4px;
        }

        .value {
          font-size: 18px;
          font-weight: 600;
          color: #1F2937;

          &.danger { color: #DC2626; }
          &.success { color: #10B981; }
        }
      }
    }

    .radar-dimensions {
      margin-top: 15px;

      .dimension-item {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 10px;

        .dim-name {
          width: 60px;
          font-size: 13px;
          color: #6B7280;
        }

        .el-progress {
          flex: 1;
        }
      }
    }
  }

  // 并发症风险矩阵
  .matrix-container {
    .risk-matrix-table {
      width: 100%;
      border-collapse: collapse;

      th, td {
        padding: 12px 16px;
        text-align: center;
        border: 1px solid #E5E7EB;
      }

      th {
        background: #F9FAFB;
        font-weight: 600;
        color: #374151;
      }

      .complication-name {
        font-weight: 500;
        text-align: left;
        color: #1F2937;
      }

      .risk-level-0 { background: #F3F4F6; color: #6B7280; }
      .risk-level-1 { background: #FEF3C7; color: #D97706; }
      .risk-level-2 { background: #FED7AA; color: #C2410C; }
      .risk-level-3 { background: #FEE2E2; color: #DC2626; }
    }

    .matrix-legend {
      display: flex;
      gap: 20px;
      margin-top: 15px;
      justify-content: center;

      .legend-item {
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 13px;
        color: #6B7280;

        .legend-box {
          width: 20px;
          height: 20px;
          border-radius: 4px;
        }
      }
    }
  }

  // 治疗效果追踪
  .tracking-content {
    .overall-evaluation {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 15px;
      background: #F0FDF4;
      border-radius: 8px;
      margin-bottom: 20px;
      font-size: 16px;
      font-weight: 500;
      color: #065F46;

      .success-icon { color: #10B981; font-size: 24px; }
      .warning-icon { color: #F59E0B; font-size: 24px; }
    }

    .success { color: #10B981; font-weight: 600; }
    .danger { color: #DC2626; font-weight: 600; }
    .trend-下降 { color: #10B981; }
    .trend-上升 { color: #DC2626; }
    .trend-稳定 { color: #6B7280; }
  }
}

  // 相关性热力图
  .card-subtitle {
    color: #9CA3AF;
    font-size: 12px;
    margin-left: 8px;
  }
  .corr-正相关 .value { color: #DC2626; }
  .corr-负相关 .value { color: #2563EB; }

// 响应式
@media (max-width: 1200px) {
  .charts-section {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 900px) {
  .diagnosis-summary-card .summary-content {
    grid-template-columns: 1fr;
  }

  .charts-section {
    grid-template-columns: 1fr;
  }

  .recommendations-card .recommendations-content {
    grid-template-columns: 1fr;
  }
}
</style>
