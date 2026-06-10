<template>
    <div class="patient-detail-analysis-page">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item :to="{ path: '/index/yonghuList' }">患者管理</el-breadcrumb-item>
                    <el-breadcrumb-item>患者详情分析</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
        </div>

        <!-- 页面加载骨架屏 -->
        <div v-if="pageLoading" class="page-skeleton">
            <el-skeleton :rows="10" animated class="skeleton-card">
                <template #template>
                    <!-- 患者基本信息骨架 -->
                    <el-skeleton-item variant="rect" style="width: 100%; height: 180px; margin-bottom: 20px;" />

                    <!-- 健康指标汇总骨架 -->
                    <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; margin-bottom: 20px;">
                        <el-skeleton-item variant="rect" style="height: 160px;" />
                        <el-skeleton-item variant="rect" style="height: 160px;" />
                        <el-skeleton-item variant="rect" style="height: 160px;" />
                        <el-skeleton-item variant="rect" style="height: 160px;" />
                    </div>

                    <!-- 趋势分析骨架 -->
                    <el-skeleton-item variant="rect" style="width: 100%; height: 400px; margin-bottom: 20px;" />

                    <!-- 异常记录骨架 -->
                    <el-skeleton-item variant="rect" style="width: 100%; height: 300px; margin-bottom: 20px;" />

                    <!-- AI建议骨架 -->
                    <el-skeleton-item variant="rect" style="width: 100%; height: 250px;" />
                </template>
            </el-skeleton>
        </div>

        <!-- 实际内容区域 -->
        <div v-else class="content-area fade-in">

        <!-- 患者基础信息卡片 -->
        <el-card class="patient-basic-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">患者基本信息</span>
                    <el-tag :type="getRiskTagType(patientRiskLevel)" effect="dark">
                        {{ patientRiskLevel || '未评估' }}
                    </el-tag>
                </div>
            </template>

            <el-descriptions :column="4" border size="medium">
                <el-descriptions-item label="患者账号">{{ patientInfo.yonghuzhanghao || '--' }}</el-descriptions-item>
                <el-descriptions-item label="姓名">{{ patientInfo.xingming || '--' }}</el-descriptions-item>
                <el-descriptions-item label="性别">{{ patientInfo.xingbie || '--' }}</el-descriptions-item>
                <el-descriptions-item label="年龄">{{ patientInfo.nianling || '--' }}</el-descriptions-item>
                <el-descriptions-item label="身高">{{ patientInfo.shengao || '--' }} cm</el-descriptions-item>
                <el-descriptions-item label="体重">{{ patientInfo.tizhong || '--' }} kg</el-descriptions-item>
                <el-descriptions-item label="BMI">{{ patientBmi || '--' }}</el-descriptions-item>
                <el-descriptions-item label="最近更新">
                    {{ latestUpdateTime || '无记录' }}
                </el-descriptions-item>
            </el-descriptions>
        </el-card>

        <!-- 健康指标汇总 -->
        <el-card class="health-metrics-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">健康指标汇总</span>
                    <el-tooltip content="显示患者最新的健康指标数据，包括血压、血糖、血脂、心率等关键指标。绿色表示正常，黄色表示警告，红色表示异常。" placement="top">
                        <el-icon class="help-icon"><InfoFilled /></el-icon>
                    </el-tooltip>
                    <div class="header-actions">
                        <el-tooltip content="刷新当前患者的健康指标数据" placement="top">
                            <el-button type="primary" size="small" @click="refreshMetrics">刷新数据</el-button>
                        </el-tooltip>
                        <el-tooltip content="快速生成患者健康摘要报告（PDF格式）" placement="top">
                            <el-button type="success" size="small" @click="generateQuickReport">快速生成报告</el-button>
                        </el-tooltip>
                    </div>
                </div>
            </template>

            <div class="metrics-grid">
                <!-- 血压指标 -->
                <div class="metric-card" :class="getMetricStatusClass('blood_pressure')">
                    <div class="metric-header">
                        <el-icon class="metric-icon"><TrendCharts /></el-icon>
                        <span class="metric-title">血压</span>
                        <el-tag :type="getMetricTagType('blood_pressure')" size="small">
                            {{ getMetricStatusText('blood_pressure') }}
                        </el-tag>
                    </div>
                    <div class="metric-content">
                        <div class="metric-value">
                            <span class="value">{{ bloodPressureValue || '--' }}</span>
                            <span class="unit">mmHg</span>
                        </div>
                        <div class="metric-details">
                            <div>收缩压: {{ systolicPressure || '--' }} mmHg</div>
                            <div>舒张压: {{ diastolicPressure || '--' }} mmHg</div>
                            <div>正常范围: 90-140/60-90 mmHg</div>
                        </div>
                    </div>
                </div>

                <!-- 血糖指标 -->
                <div class="metric-card" :class="getMetricStatusClass('blood_sugar')">
                    <div class="metric-header">
                        <el-icon class="metric-icon"><Sugar /></el-icon>
                        <span class="metric-title">血糖</span>
                        <el-tag :type="getMetricTagType('blood_sugar')" size="small">
                            {{ getMetricStatusText('blood_sugar') }}
                        </el-tag>
                    </div>
                    <div class="metric-content">
                        <div class="metric-value">
                            <span class="value">{{ bloodSugarValue || '--' }}</span>
                            <span class="unit">mmol/L</span>
                        </div>
                        <div class="metric-details">
                            <div>测量类型: {{ bloodSugarType || '--' }}</div>
                            <div>正常范围: 3.9-6.1 mmol/L</div>
                            <div>测量时间: {{ bloodSugarTime || '--' }}</div>
                        </div>
                    </div>
                </div>

                <!-- 血脂指标 -->
                <div class="metric-card" :class="getMetricStatusClass('blood_lipid')">
                    <div class="metric-header">
                        <el-icon class="metric-icon"><DataLine /></el-icon>
                        <span class="metric-title">血脂</span>
                        <el-tag :type="getMetricTagType('blood_lipid')" size="small">
                            {{ getMetricStatusText('blood_lipid') }}
                        </el-tag>
                    </div>
                    <div class="metric-content">
                        <div class="metric-details">
                            <div>总胆固醇: {{ cholesterolTotal || '--' }} mg/dL</div>
                            <div>甘油三酯: {{ triglyceride || '--' }} mg/dL</div>
                            <div>高密度脂蛋白: {{ hdl || '--' }} mg/dL</div>
                            <div>低密度脂蛋白: {{ ldl || '--' }} mg/dL</div>
                            <div>正常范围: 根据年龄调整</div>
                        </div>
                    </div>
                </div>

                <!-- 心率指标 -->
                <div class="metric-card" :class="getMetricStatusClass('heart_rate')">
                    <div class="metric-header">
                        <el-icon class="metric-icon"><Monitor /></el-icon>
                        <span class="metric-title">心率</span>
                        <el-tag :type="getMetricTagType('heart_rate')" size="small">
                            {{ getMetricStatusText('heart_rate') }}
                        </el-tag>
                    </div>
                    <div class="metric-content">
                        <div class="metric-value">
                            <span class="value">{{ heartRateValue || '--' }}</span>
                            <span class="unit">次/分钟</span>
                        </div>
                        <div class="metric-details">
                            <div>正常范围: 60-100 次/分钟</div>
                            <div>测量时间: {{ heartRateTime || '--' }}</div>
                        </div>
                    </div>
                </div>
            </div>
        </el-card>

        <!-- 趋势分析 -->
        <el-card class="trend-analysis-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">健康趋势分析</span>
                    <div class="time-range-selector">
                        <el-radio-group v-model="trendTimeRange" size="small" @change="loadTrendData">
                            <el-radio-button label="7d">近7天</el-radio-button>
                            <el-radio-button label="30d">近30天</el-radio-button>
                            <el-radio-button label="90d">近90天</el-radio-button>
                            <el-radio-button label="all">全部</el-radio-button>
                        </el-radio-group>
                        <el-select v-model="selectedMetric" placeholder="选择指标" size="small" style="width: 140px; margin-left: 10px;" @change="loadTrendData">
                            <el-option label="血压" value="blood_pressure"></el-option>
                            <el-option label="血糖" value="blood_sugar"></el-option>
                            <el-option label="心率" value="heart_rate"></el-option>
                            <el-option label="体重" value="weight"></el-option>
                            <el-option label="BMI" value="bmi"></el-option>
                            <el-option label="总胆固醇" value="cholesterol"></el-option>
                            <el-option label="收缩压" value="systolic"></el-option>
                            <el-option label="舒张压" value="diastolic"></el-option>
                        </el-select>
                    </div>
                </div>
            </template>

            <div class="trend-chart-container">
                <TrendAnalysisChart
                    ref="trendChartRef"
                    :data="trendChartData"
                    :metric="selectedMetric"
                    data-type="time_series"
                    :loading="trendLoading"
                    :title="`${getMetricName(selectedMetric)}趋势分析`"
                    :show-normal-range="true"
                    :show-average-line="true"
                    :show-data-zoom="true"
                    :smooth="true"
                    :area-style="false"
                    :auto-resize="true"
                    :height="400"
                    @trend-change="handleTrendChange"
                    @anomaly-detected="handleAnomalyDetected"
                    @data-point-click="handleDataPointClick"
                />
                <div v-if="trendAnalysis" class="trend-summary">
                    <el-descriptions :column="2" border size="small">
                        <el-descriptions-item label="趋势方向">
                            <el-tag :type="trendAnalysis.direction === '上升' ? 'danger' : trendAnalysis.direction === '下降' ? 'success' : 'info'">
                                {{ trendAnalysis.direction || '--' }}
                            </el-tag>
                        </el-descriptions-item>
                        <el-descriptions-item label="变化幅度">{{ trendAnalysis.change_percent || '--' }}%</el-descriptions-item>
                        <el-descriptions-item label="平均数值">{{ trendAnalysis.mean_value || '--' }}</el-descriptions-item>
                        <el-descriptions-item label="预测趋势">{{ trendAnalysis.prediction || '--' }}</el-descriptions-item>
                    </el-descriptions>
                </div>
                <div v-else class="no-data">
                    <el-empty description="暂无趋势数据"></el-empty>
                </div>
            </div>
        </el-card>

        <!-- 异常记录 -->
        <el-card class="anomaly-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">异常记录与预警</span>
                    <el-badge :value="anomalyCount" :max="99" class="badge">
                        <el-button type="warning" size="small" @click="viewAllAnomalies">查看全部</el-button>
                    </el-badge>
                </div>
            </template>

            <el-table :data="anomalyList" style="width: 100%" stripe>
                <el-table-column prop="metric" label="指标" width="120">
                    <template #default="{ row }">
                        <div class="metric-cell">
                            <el-icon :class="getMetricIconClass(row.metric)">
                                <component :is="getMetricIcon(row.metric)" />
                            </el-icon>
                            <span>{{ row.metric_name }}</span>
                        </div>
                    </template>
                </el-table-column>
                <el-table-column prop="value" label="测量值" width="120">
                    <template #default="{ row }">
                        <span :class="getValueClass(row.severity)">{{ row.value }} {{ row.unit }}</span>
                    </template>
                </el-table-column>
                <el-table-column prop="normal_range" label="正常范围" width="150"></el-table-column>
                <el-table-column prop="severity" label="异常等级" width="100">
                    <template #default="{ row }">
                        <el-tag :type="getSeverityTagType(row.severity)" size="small">
                            {{ getSeverityText(row.severity) }}
                        </el-tag>
                    </template>
                </el-table-column>
                <el-table-column prop="time" label="测量时间" width="180"></el-table-column>
                <el-table-column prop="suggestion" label="建议" min-width="200"></el-table-column>
                <el-table-column label="操作" width="100" fixed="right">
                    <template #default="{ row }">
                        <el-button type="primary" link @click="viewAnomalyDetail(row)">详情</el-button>
                    </template>
                </el-table-column>
            </el-table>

            <div v-if="anomalyList.length === 0" class="no-anomaly">
                <el-empty description="暂无异常记录，患者健康状态良好"></el-empty>
            </div>
        </el-card>

        <!-- 高级分析与对比 -->
        <el-card class="advanced-analysis-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">高级分析与对比</span>
                    <div class="header-actions">
                        <el-select v-model="advancedAnalysisType" placeholder="分析类型" size="small" style="width: 140px; margin-right: 10px;" @change="loadAdvancedAnalysis">
                            <el-option label="数据分布" value="distribution"></el-option>
                            <el-option label="多维评估" value="multidimensional"></el-option>
                            <el-option label="指标相关性" value="correlation"></el-option>
                        </el-select>
                        <el-tooltip content="刷新高级分析数据" placement="top">
                            <el-button type="primary" size="small" @click="loadAdvancedAnalysis">刷新</el-button>
                        </el-tooltip>
                    </div>
                </div>
            </template>

            <!-- 分布分析（箱线图） -->
            <div v-if="advancedAnalysisType === 'distribution'" class="distribution-analysis">
                <div class="analysis-section-header">
                    <h4>关键指标分布分析</h4>
                    <el-select v-model="distributionMetric" placeholder="选择指标" size="small" style="width: 150px;" @change="loadDistributionData">
                        <el-option label="血压分布" value="blood_pressure"></el-option>
                        <el-option label="血糖分布" value="blood_sugar"></el-option>
                        <el-option label="心率分布" value="heart_rate"></el-option>
                        <el-option label="BMI分布" value="bmi"></el-option>
                    </el-select>
                </div>
                <BoxplotChart
                    ref="boxplotChartRef"
                    :data="distributionData"
                    :metric="distributionMetric"
                    :loading="distributionLoading"
                    :title="`${getMetricName(distributionMetric)}分布分析`"
                    :show-normal-range="true"
                    :show-statistics="true"
                    :show-outliers="true"
                    :height="350"
                    @outlier-detected="handleDistributionOutliers"
                    @statistics-calculated="handleDistributionStats"
                    @box-click="handleBoxClick"
                />
            </div>

            <!-- 多维评估（雷达图） -->
            <div v-if="advancedAnalysisType === 'multidimensional'" class="multidimensional-analysis">
                <div class="analysis-section-header">
                    <h4>多维度健康评估</h4>
                    <el-select v-model="radarMetrics" multiple placeholder="选择评估维度" size="small" style="width: 200px;" @change="loadRadarData">
                        <el-option label="血压" value="blood_pressure"></el-option>
                        <el-option label="血糖" value="blood_sugar"></el-option>
                        <el-option label="心率" value="heart_rate"></el-option>
                        <el-option label="血脂" value="blood_lipid"></el-option>
                        <el-option label="BMI" value="bmi"></el-option>
                    </el-select>
                </div>
                <RadarChart
                    ref="radarChartRef"
                    :data="radarData"
                    :dimensions="radarMetrics"
                    :loading="radarLoading"
                    :title="`多维度健康评估雷达图`"
                    :height="350"
                    @dimension-change="handleRadarDimensionChange"
                />
            </div>

            <!-- 指标相关性（热力图） -->
            <div v-if="advancedAnalysisType === 'correlation'" class="correlation-analysis">
                <div class="analysis-section-header">
                    <h4>指标相关性分析</h4>
                    <el-select v-model="correlationMetrics" multiple placeholder="选择指标" size="small" style="width: 200px;" @change="loadCorrelationData">
                        <el-option label="收缩压" value="systolic"></el-option>
                        <el-option label="舒张压" value="diastolic"></el-option>
                        <el-option label="血糖" value="blood_sugar"></el-option>
                        <el-option label="心率" value="heart_rate"></el-option>
                        <el-option label="总胆固醇" value="cholesterol"></el-option>
                        <el-option label="BMI" value="bmi"></el-option>
                    </el-select>
                </div>
                <HeatmapChart
                    ref="heatmapChartRef"
                    :data="correlationData"
                    :metrics="correlationMetrics"
                    :loading="correlationLoading"
                    :title="`健康指标相关性分析`"
                    :height="350"
                    @correlation-insight="handleCorrelationInsight"
                />
            </div>

            <div v-if="!advancedAnalysisLoaded" class="no-advanced-data">
                <el-empty description="请选择分析类型并加载数据"></el-empty>
            </div>
        </el-card>

        <!-- 智能建议与一键分析 -->
        <el-card class="ai-suggestions-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">智能建议与一键分析</span>
                    <div class="header-actions">
                        <el-button type="primary" :loading="analyzing" @click="runSmartAnalysis">
                            <el-icon v-if="!analyzing"><MagicStick /></el-icon>
                            一键智能分析
                        </el-button>
                        <el-button type="success" @click="generateReport">生成完整报告</el-button>
                        <el-button type="info" @click="editSuggestions">编辑建议</el-button>
                    </div>
                </div>
            </template>

            <div v-if="aiSuggestions" class="suggestions-content">
                <div class="risk-assessment">
                    <h4>健康风险评估</h4>
                    <el-progress
                        :percentage="aiSuggestions.risk_score || 0"
                        :status="getRiskProgressStatus(aiSuggestions.risk_level)"
                        :stroke-width="16"
                        :text-inside="true"
                    />
                    <div class="risk-details">
                        <el-tag :type="getRiskTagType(aiSuggestions.risk_level)" size="large">
                            {{ aiSuggestions.risk_level || '未评估' }}
                        </el-tag>
                        <span class="risk-reason">{{ aiSuggestions.risk_reason || '' }}</span>
                    </div>
                </div>

                <div class="suggestions-list">
                    <h4>健康建议</h4>
                    <div v-if="aiSuggestions.suggestions && aiSuggestions.suggestions.length > 0">
                        <div v-for="(suggestion, index) in aiSuggestions.suggestions" :key="index" class="suggestion-item">
                            <el-alert
                                :title="suggestion.title"
                                :type="suggestion.type || 'info'"
                                :closable="false"
                                show-icon
                            >
                                {{ suggestion.content }}
                            </el-alert>
                        </div>
                    </div>
                    <div v-else class="no-suggestions">
                        <el-empty description="暂无智能建议，请点击一键分析生成"></el-empty>
                    </div>
                </div>

                <div class="action-buttons">
                    <el-button type="primary" plain @click="saveSuggestions">保存建议</el-button>
                    <el-button type="success" plain @click="exportAnalysis">导出分析结果</el-button>
                    <el-button type="warning" plain @click="scheduleFollowup">安排随访</el-button>
                </div>
            </div>
            <div v-else class="no-analysis">
                <el-empty description="尚未进行分析，点击一键智能分析开始">
                    <template #image>
                        <el-icon size="60"><MagicStick /></el-icon>
                    </template>
                </el-empty>
            </div>
        </el-card>
    </div>
    </div>
</template>

<script setup>
import { ref, getCurrentInstance, onMounted, onUnmounted, nextTick, computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useStore } from 'vuex';
import { TrendAnalysisChart, BoxplotChart, RadarChart, HeatmapChart } from '@/components/charts';

// 图标组件引入
import {
    TrendCharts,
    Sugar,
    DataLine,
    Monitor,
    MagicStick,
    Warning,
    SuccessFilled,
    InfoFilled
} from '@element-plus/icons-vue';

const store = useStore();
const context = getCurrentInstance()?.appContext.config.globalProperties;
const route = useRoute();
const router = useRouter();
const baseUrl = ref(context?.$config?.url || '');

// 基础数据
const patientId = ref(route.query.patientId || route.query.id || '');
const patientInfo = ref({});
const patientRiskLevel = ref('');
const patientBmi = ref('');
const latestUpdateTime = ref('');

// 健康指标数据
const bloodPressureValue = ref('');
const systolicPressure = ref('');
const diastolicPressure = ref('');
const bloodSugarValue = ref('');
const bloodSugarType = ref('');
const bloodSugarTime = ref('');
const cholesterolTotal = ref('');
const triglyceride = ref('');
const hdl = ref('');
const ldl = ref('');
const heartRateValue = ref('');
const heartRateTime = ref('');

// 健康指标状态
const bloodPressureStatus = ref('');
const bloodSugarStatus = ref('');
const bloodLipidStatus = ref('');
const heartRateStatus = ref('');
const bmiStatus = ref('');

// 趋势分析
const trendTimeRange = ref('30d');
const selectedMetric = ref('blood_pressure');
const trendAnalysis = ref(null);
const trendChartData = ref([]);
const trendChartLoading = ref(false);

// 高级分析与对比
const advancedAnalysisType = ref('distribution');
const advancedAnalysisLoaded = ref(false);

// 分布分析（箱线图）
const distributionMetric = ref('blood_pressure');
const distributionData = ref([]);
const distributionLoading = ref(false);

// 多维评估（雷达图）
const radarMetrics = ref(['blood_pressure', 'blood_sugar', 'heart_rate', 'bmi']);
const radarData = ref({});
const radarLoading = ref(false);

// 相关性分析（热力图）
const correlationMetrics = ref(['systolic', 'diastolic', 'blood_sugar', 'heart_rate']);
const correlationData = ref({});
const correlationLoading = ref(false);

// 图表联动状态
const chartInteraction = ref({
    selectedMetric: null, // 当前选中的指标
    selectedTimeRange: null, // 当前选中的时间范围
    selectedDataPoint: null, // 当前选中的数据点
    highlightedCategories: [], // 高亮的分类
    filterEnabled: false, // 是否启用筛选
});

// 图表引用
const trendChartRef = ref(null);
const boxplotChartRef = ref(null);
const radarChartRef = ref(null);
const heatmapChartRef = ref(null);

// 异常记录
const anomalyList = ref([]);
const anomalyCount = computed(() => anomalyList.value.length);

// AI建议
const aiSuggestions = ref(null);
const analyzing = ref(false);

// 加载状态
const pageLoading = ref(true); // 页面整体加载状态
const patientInfoLoading = ref(false); // 患者信息加载状态
const metricsLoading = ref(false); // 健康指标加载状态
const trendLoading = ref(false); // 趋势数据加载状态
const anomaliesLoading = ref(false); // 异常记录加载状态

// 初始化
const init = async () => {
    if (!patientId.value) {
        context?.$toolUtil.message('缺少患者ID参数', 'error');
        router.back();
        return;
    }

    pageLoading.value = true;

    try {
        // 并行加载所有数据
        await Promise.all([
            loadPatientInfo(),
            loadHealthMetrics(),
            loadTrendData(),
            loadAnomalies(),
            loadDistributionData()  // 加载默认的分布分析数据
        ]);

        // 所有数据加载完成
        context?.$toolUtil.message('数据加载完成', 'success', 1000);
    } catch (error) {
        console.error('初始化失败:', error);
        context?.$toolUtil.message('数据加载失败，请刷新重试', 'error');
    } finally {
        pageLoading.value = false;
    }
};

// 加载患者信息
const loadPatientInfo = async () => {
    patientInfoLoading.value = true;
    try {
        const res = await context?.$http({
            url: `yonghu/detail/${patientId.value}`,
            method: 'get'
        });

        if (res.data.code === 200) {
            patientInfo.value = res.data.data;
            calculateBMI();
        } else {
            context?.$toolUtil.message('加载患者信息失败', 'error');
        }
    } catch (error) {
        console.error('加载患者信息失败:', error);
        context?.$toolUtil.message('加载患者信息失败', 'error');
    } finally {
        patientInfoLoading.value = false;
    }
};

// 计算BMI
const calculateBMI = () => {
    const height = parseFloat(patientInfo.value.shengao);
    const weight = parseFloat(patientInfo.value.tizhong);

    if (height && weight && height > 0) {
        const heightInM = height / 100;
        const bmi = weight / (heightInM * heightInM);
        patientBmi.value = bmi.toFixed(1);
    }
};

// 加载健康指标
const loadHealthMetrics = async () => {
    metricsLoading.value = true;
    try {
        const res = await context?.$http({
            url: 'health_visualization/patient_metrics',
            method: 'post',
            data: { patient_id: patientId.value }
        });

        if (res.data.code === 200) {
            updateMetricsFromResponse(res.data.data);
        }
    } catch (error) {
        console.error('加载健康指标失败:', error);
        // 降级方案：从健康数据列表获取
        await loadHealthDataFallback();
    } finally {
        metricsLoading.value = false;
    }
};

// 更新指标数据
const updateMetricsFromResponse = (data) => {
    // 血压指标
    if (data.blood_pressure) {
        systolicPressure.value = data.blood_pressure.systolic;
        diastolicPressure.value = data.blood_pressure.diastolic;
        bloodPressureValue.value = `${systolicPressure.value}/${diastolicPressure.value}`;
        bloodPressureStatus.value = data.blood_pressure.status || '正常';
    }

    // 血糖指标
    if (data.blood_sugar) {
        bloodSugarValue.value = data.blood_sugar.value;
        bloodSugarType.value = data.blood_sugar.type || '空腹血糖';
        bloodSugarTime.value = data.blood_sugar.time;
        bloodSugarStatus.value = data.blood_sugar.status || '正常';
    }

    // 血脂指标
    if (data.blood_lipid) {
        cholesterolTotal.value = data.blood_lipid.total_cholesterol;
        triglyceride.value = data.blood_lipid.triglyceride;
        hdl.value = data.blood_lipid.hdl;
        ldl.value = data.blood_lipid.ldl;
        bloodLipidStatus.value = data.blood_lipid.status || '正常';
    }

    // 心率指标
    if (data.heart_rate) {
        heartRateValue.value = data.heart_rate.value;
        heartRateTime.value = data.heart_rate.time;
        heartRateStatus.value = data.heart_rate.status || '正常';
    }

    // BMI指标
    if (data.bmi) {
        patientBmi.value = data.bmi.value;
        bmiStatus.value = data.bmi.status || '正常';
    }

    // 风险等级
    if (data.risk_level) {
        patientRiskLevel.value = data.risk_level;
    }

    latestUpdateTime.value = data.latest_update || '';
};

// 降级方案：从健康数据列表获取
const loadHealthDataFallback = async () => {
    try {
        const res = await context?.$http({
            url: 'jiankangshuju/list',
            method: 'post',
            data: {
                page: 1,
                limit: 1,
                sort: 'addtime',
                order: 'desc',
                yonghuzhanghao: patientId.value
            }
        });

        if (res.data.code === 200 && res.data.data.list.length > 0) {
            const latestData = res.data.data.list[0];
            updateMetricsFromRawData(latestData);
        }
    } catch (error) {
        console.error('降级方案失败:', error);
    }
};

// 从原始数据更新指标
const updateMetricsFromRawData = (data) => {
    systolicPressure.value = data.xueyashousuoya;
    diastolicPressure.value = data.xueyashuzhangya;
    bloodPressureValue.value = `${systolicPressure.value}/${diastolicPressure.value}`;

    bloodSugarValue.value = data.xuetangzhi;
    bloodSugarTime.value = data.addtime;

    heartRateValue.value = data.xinlv;
    heartRateTime.value = data.addtime;

    latestUpdateTime.value = data.addtime;
};

// 加载趋势数据
const loadTrendData = async () => {
    trendLoading.value = true;
    try {
        const res = await context?.$http({
            url: 'health_visualization/patient_trends',
            method: 'post',
            data: {
                patient_id: patientId.value,
                timeframe: trendTimeRange.value,
                metrics: selectedMetric.value,
                granularity: 'day'
            }
        });

        if (res.data.code === 200) {
            const data = res.data.data;
            trendAnalysis.value = data.trend_analysis?.[selectedMetric.value];

            // 转换数据为趋势图表组件格式
            const timeline = data.timeline || [];
            const values = data.trend_analysis?.[selectedMetric.value]?.values || [];

            trendChartData.value = timeline.map((time, index) => ({
                timestamp: time,
                value: values[index],
                metric: selectedMetric.value
            }));
        }
    } catch (error) {
        console.error('加载趋势数据失败:', error);
        trendAnalysis.value = null;
        trendChartData.value = [];
    } finally {
        trendLoading.value = false;
    }
};


// 加载异常数据
const loadAnomalies = async () => {
    anomaliesLoading.value = true;
    try {
        const res = await context?.$http({
            url: 'health_analytics/anomalies',
            method: 'post',
            data: { patient_id: patientId.value }
        });

        if (res.data.code === 200) {
            anomalyList.value = res.data.data.anomalies || [];
        } else {
            anomalyList.value = [];
        }
    } catch (error) {
        console.error('加载异常数据失败:', error);
        anomalyList.value = [];
    } finally {
        anomaliesLoading.value = false;
    }
};

// 加载高级分析数据
const loadAdvancedAnalysis = async () => {
    advancedAnalysisLoaded.value = false;

    try {
        switch (advancedAnalysisType.value) {
            case 'distribution':
                await loadDistributionData();
                break;
            case 'multidimensional':
                await loadRadarData();
                break;
            case 'correlation':
                await loadCorrelationData();
                break;
        }
        advancedAnalysisLoaded.value = true;
        context?.$toolUtil.message('高级分析数据加载完成', 'success');
    } catch (error) {
        console.error('加载高级分析数据失败:', error);
        context?.$toolUtil.message('加载高级分析数据失败', 'error');
    }
};

// 加载分布分析数据
const loadDistributionData = async () => {
    distributionLoading.value = true;
    try {
        // 模拟数据 - 实际项目中应调用API
        const mockDistributionData = [
            { category: '本周', value: 125, metric: distributionMetric.value },
            { category: '上周', value: 130, metric: distributionMetric.value },
            { category: '本月', value: 128, metric: distributionMetric.value },
            { category: '上月', value: 132, metric: distributionMetric.value },
            { category: '本年', value: 135, metric: distributionMetric.value }
        ];
        distributionData.value = mockDistributionData;

        // 实际API调用示例（注释掉）
        /*
        const res = await context?.$http({
            url: 'health_analytics/distribution',
            method: 'post',
            data: {
                patient_id: patientId.value,
                metric: distributionMetric.value
            }
        });

        if (res.data.code === 200) {
            distributionData.value = res.data.data;
        }
        */
    } catch (error) {
        console.error('加载分布数据失败:', error);
        distributionData.value = [];
    } finally {
        distributionLoading.value = false;
    }
};

// 加载雷达图数据
const loadRadarData = async () => {
    radarLoading.value = true;
    try {
        // 模拟数据
        const mockRadarData = {
            radarData: [{
                name: '当前状态',
                value: radarMetrics.value.map(() => Math.random() * 100)
            }]
        };
        radarData.value = mockRadarData;

        // 实际API调用示例
        /*
        const res = await context?.$http({
            url: 'health_analytics/multidimensional',
            method: 'post',
            data: {
                patient_id: patientId.value,
                metrics: radarMetrics.value
            }
        });

        if (res.data.code === 200) {
            radarData.value = res.data.data;
        }
        */
    } catch (error) {
        console.error('加载雷达图数据失败:', error);
        radarData.value = {};
    } finally {
        radarLoading.value = false;
    }
};

// 加载相关性数据
const loadCorrelationData = async () => {
    correlationLoading.value = true;
    try {
        // 模拟相关性矩阵
        const metrics = correlationMetrics.value;
        const n = metrics.length;
        const correlationMatrix = [];

        for (let i = 0; i < n; i++) {
            const row = [];
            for (let j = 0; j < n; j++) {
                if (i === j) {
                    row.push(1.0); // 对角线为1
                } else {
                    // 模拟相关性系数(-0.8到0.8)
                    row.push((Math.random() * 1.6 - 0.8).toFixed(2));
                }
            }
            correlationMatrix.push(row);
        }

        correlationData.value = {
            correlationMatrix: correlationMatrix,
            metrics: metrics
        };

        // 实际API调用示例
        /*
        const res = await context?.$http({
            url: 'health_analytics/correlation',
            method: 'post',
            data: {
                patient_id: patientId.value,
                metrics: correlationMetrics.value
            }
        });

        if (res.data.code === 200) {
            correlationData.value = res.data.data;
        }
        */
    } catch (error) {
        console.error('加载相关性数据失败:', error);
        correlationData.value = {};
    } finally {
        correlationLoading.value = false;
    }
};

// 加载AI建议
const loadAISuggestions = async () => {
    try {
        const res = await context?.$http({
            url: 'ai_assistant/recommendations',
            method: 'post',
            data: { patient_id: patientId.value }
        });

        if (res.data.code === 200) {
            aiSuggestions.value = res.data.data;
        }
    } catch (error) {
        console.error('加载AI建议失败:', error);
    }
};

// 一键智能分析
const runSmartAnalysis = async () => {
    analyzing.value = true;
    try {
        const res = await context?.$http({
            url: 'health_analytics/smart_analysis',
            method: 'post',
            data: { patient_id: patientId.value }
        });

        if (res.data.code === 200) {
            context?.$toolUtil.message('智能分析完成', 'success');
            const data = res.data.data;

            // 转换健康指标数据供 updateMetricsFromResponse 使用
            const metricsData = {
                blood_pressure: data.health_metrics?.calculated_metrics?.blood_pressure,
                blood_sugar: data.health_metrics?.calculated_metrics?.blood_sugar,
                blood_lipid: data.health_metrics?.calculated_metrics?.blood_lipid,
                heart_rate: data.health_metrics?.calculated_metrics?.heart_rate,
                bmi: data.health_metrics?.calculated_metrics?.bmi,
                risk_level: data.risk_assessment?.risk_level,
                latest_update: data.analysis_time
            };

            // 更新指标数据
            updateMetricsFromResponse(metricsData);

            // 更新趋势分析
            trendAnalysis.value = data.trend_analysis?.[selectedMetric.value];

            // 更新异常记录
            anomalyList.value = data.anomalies || [];

            // 处理AI建议数据（扁平化风险评估字段）
            const aiSuggestionsData = data.ai_suggestions || {};
            if (aiSuggestionsData.risk_assessment) {
                // 将 risk_assessment 中的字段提升到顶层
                aiSuggestions.value = {
                    ...aiSuggestionsData,
                    risk_score: aiSuggestionsData.risk_assessment.risk_score,
                    risk_level: aiSuggestionsData.risk_assessment.risk_level,
                    risk_reason: aiSuggestionsData.risk_assessment.risk_reason,
                    suggestions: aiSuggestionsData.suggestions || []
                };
            } else {
                aiSuggestions.value = aiSuggestionsData;
            }

            // 重新渲染图表
            if (trendChartRef.value) {
                renderTrendChart(data);
            }
        } else {
            context?.$toolUtil.message('分析失败: ' + res.data.msg, 'error');
        }
    } catch (error) {
        console.error('智能分析失败:', error);
        context?.$toolUtil.message('分析失败，请重试', 'error');
    } finally {
        analyzing.value = false;
    }
};

// 生成报告
const generateReport = async () => {
    try {
        const res = await context?.$http({
            url: 'smart_report/generate',
            method: 'post',
            data: {
                patient_id: patientId.value,
                format: 'word',
                include_history: true
            }
        });

        if (res.data.code === 200) {
            context?.$toolUtil.message('报告生成成功', 'success');
            // 这里可以添加下载逻辑
        } else {
            context?.$toolUtil.message('报告生成失败: ' + res.data.msg, 'error');
        }
    } catch (error) {
        console.error('生成报告失败:', error);
        context?.$toolUtil.message('生成报告失败', 'error');
    }
};

// 快速生成报告
const generateQuickReport = () => {
    context?.$toolUtil.message('快速报告功能开发中', 'info');
};

// 刷新数据
const refreshMetrics = () => {
    loadPatientInfo();
    loadHealthMetrics();
    loadTrendData();
    loadAnomalies();
    context?.$toolUtil.message('数据已刷新', 'success');
};

// 查看全部异常
const viewAllAnomalies = () => {
    // 可以跳转到专门的异常记录页面
    context?.$toolUtil.message('查看全部异常功能开发中', 'info');
};

// 查看异常详情
const viewAnomalyDetail = (row) => {
    // 显示异常详情弹窗
    context?.$toolUtil.message(`查看异常详情: ${row.metric_name}`, 'info');
};

// 编辑建议
const editSuggestions = () => {
    context?.$toolUtil.message('编辑建议功能开发中', 'info');
};

// 保存建议
const saveSuggestions = () => {
    context?.$toolUtil.message('保存建议功能开发中', 'info');
};

// 导出分析结果
const exportAnalysis = () => {
    context?.$toolUtil.message('导出分析结果功能开发中', 'info');
};

// 安排随访
const scheduleFollowup = () => {
    context?.$toolUtil.message('安排随访功能开发中', 'info');
};

// 返回
const backClick = () => {
    router.go(-1);
};

// 高级分析事件处理
const handleDistributionOutliers = (outlierData) => {
    console.log('分布异常检测:', outlierData);
    if (outlierData.totalOutliers > 0) {
        context?.$toolUtil.message(`检测到${outlierData.totalOutliers}个分布异常值`, 'warning');
    }
};

const handleDistributionStats = (statsData) => {
    console.log('分布统计信息:', statsData);
    // 可以在这里更新UI显示统计信息
};

const handleBoxClick = (boxData) => {
    console.log('箱线图点击:', boxData);

    // 更新联动状态
    chartInteraction.value = {
        ...chartInteraction.value,
        highlightedCategories: [boxData.category],
        filterEnabled: true
    };

    // 显示详情
    showBoxplotDetail(boxData);

    // 联动其他图表
    syncChartsWithSelectedCategory(boxData.category);

    context?.$toolUtil.message(`选中分类: ${boxData.category}, 中位数: ${boxData.statistics.median.toFixed(1)}`, 'info');
};

const handleRadarDimensionChange = (dimensionData) => {
    console.log('雷达图维度变化:', dimensionData);
    // 可以在这里处理维度选择变化
};

const handleCorrelationInsight = (correlationData) => {
    console.log('相关性洞察:', correlationData);
    // 可以在这里显示相关性分析结果
    showCorrelationInsight(correlationData);
};

// 图表联动辅助函数
const showDataPointDetail = (pointData) => {
    const detail = pointData.pointData;
    const message = `
        <div style="text-align: left;">
            <strong>${getMetricName(pointData.metric)} 数据点详情</strong><br/>
            时间: ${detail.time}<br/>
            数值: ${detail.value} ${getMetricUnit(pointData.metric)}<br/>
            指标: ${getMetricName(pointData.metric)}<br/>
            ${detail.rawValue ? `原始值: ${detail.rawValue}` : ''}
        </div>
    `;
    context?.$toolUtil.messageHtml(message, 'info');
}

const showBoxplotDetail = (boxData) => {
    const stats = boxData.statistics;
    const message = `
        <div style="text-align: left;">
            <strong>${boxData.category} 统计详情</strong><br/>
            最小值: ${stats.min.toFixed(1)}<br/>
            下四分位数(Q1): ${stats.q1.toFixed(1)}<br/>
            中位数: ${stats.median.toFixed(1)}<br/>
            上四分位数(Q3): ${stats.q3.toFixed(1)}<br/>
            最大值: ${stats.max.toFixed(1)}<br/>
            IQR: ${stats.iqr.toFixed(1)}<br/>
            ${boxData.outliers.length > 0 ? `异常值: ${boxData.outliers.length}个` : '无异常值'}
        </div>
    `;
    context?.$toolUtil.messageHtml(message, 'info');
}

const updateAnomalyListFromDetection = (anomalyData) => {
    // 将检测到的异常值添加到异常列表
    if (anomalyData.anomalies && anomalyData.anomalies.length > 0) {
        const newAnomalies = anomalyData.anomalies.map(anomaly => ({
            metric: anomalyData.metric,
            metric_name: getMetricName(anomalyData.metric),
            value: anomaly.value,
            unit: getMetricUnit(anomalyData.metric),
            normal_range: `${anomaly.normalRange?.min || '--'}-${anomaly.normalRange?.max || '--'}`,
            severity: anomaly.severity === '偏高' ? '中度' : '轻微',
            time: anomaly.time,
            suggestion: anomaly.severity === '偏高' ? '该值偏高，建议关注' : '该值偏低，建议关注'
        }));

        // 避免重复添加
        newAnomalies.forEach(newAnomaly => {
            const exists = anomalyList.value.some(existing =>
                existing.metric === newAnomaly.metric &&
                existing.time === newAnomaly.time
            );
            if (!exists) {
                anomalyList.value.push(newAnomaly);
            }
        });
    }
}

const syncChartsWithSelectedPoint = (pointData) => {
    // 更新趋势分析的选择指标
    if (selectedMetric.value !== pointData.metric) {
        selectedMetric.value = pointData.metric;
        loadTrendData();
    }

    // 更新分布分析的选择指标
    if (distributionMetric.value !== pointData.metric) {
        distributionMetric.value = pointData.metric;
        loadDistributionData();
    }

    // 如果雷达图不包含该指标，添加它
    if (!radarMetrics.value.includes(pointData.metric)) {
        radarMetrics.value = [...radarMetrics.value, pointData.metric];
        loadRadarData();
    }

    // 如果相关性分析不包含该指标，添加它
    if (!correlationMetrics.value.includes(pointData.metric)) {
        correlationMetrics.value = [...correlationMetrics.value, pointData.metric];
        loadCorrelationData();
    }
}

const syncChartsWithSelectedCategory = (category) => {
    // 在这里可以实现基于分类筛选其他图表数据
    // 例如，如果分类是时间范围，可以筛选趋势图数据
    console.log('基于分类同步图表:', category);

    // 示例：如果分类是时间范围（如"本周"），可以重新加载对应时间段的趋势数据
    if (category.includes('周') || category.includes('月') || category.includes('年')) {
        // 这里可以设置对应的时间范围并重新加载数据
        context?.$toolUtil.message(`已筛选: ${category}`, 'info');
    }
}

const showCorrelationInsight = (correlationData) => {
    // 显示相关性分析的详细洞察
    const insight = correlationData;
    const message = `
        <div style="text-align: left;">
            <strong>相关性分析洞察</strong><br/>
            已检测到 ${Object.keys(insight).length} 个相关性模式<br/>
            ${insight.strongCorrelations ? `强相关性: ${insight.strongCorrelations.length}个` : ''}<br/>
            ${insight.interestingPatterns ? `有趣模式: ${insight.interestingPatterns.length}个` : ''}
        </div>
    `;
    context?.$toolUtil.messageHtml(message, 'info');
}

// 图表控制方法
const highlightMetricInCharts = (metric) => {
    // 高亮所有图表中指定的指标
    console.log(`高亮指标: ${metric}`);

    // 如果趋势图表存在，可以高亮对应的线条
    if (trendChartRef.value && selectedMetric.value === metric) {
        // 这里可以调用趋势图表的内部方法来高亮
        // trendChartRef.value.highlightSeries(metric);
    }

    // 如果分布分析图表存在且包含该指标，可以高亮
    if (boxplotChartRef.value && distributionMetric.value === metric) {
        // boxplotChartRef.value.highlightMetric(metric);
    }

    // 如果雷达图存在且包含该指标，可以高亮对应的维度
    if (radarChartRef.value && radarMetrics.value.includes(metric)) {
        // radarChartRef.value.highlightDimension(metric);
    }

    // 如果热力图存在且包含该指标，可以高亮对应的行和列
    if (heatmapChartRef.value && correlationMetrics.value.includes(metric)) {
        // heatmapChartRef.value.highlightMetric(metric);
    }

    context?.$toolUtil.message(`已高亮指标: ${getMetricName(metric)}`, 'info');
}

const refreshAllCharts = () => {
    // 刷新所有图表
    console.log('刷新所有图表');

    if (trendChartRef.value) {
        trendChartRef.value.refresh();
    }

    if (boxplotChartRef.value) {
        boxplotChartRef.value.refresh();
    }

    if (radarChartRef.value) {
        radarChartRef.value.refresh();
    }

    if (heatmapChartRef.value) {
        heatmapChartRef.value.refresh();
    }

    context?.$toolUtil.message('所有图表已刷新', 'success');
}

const exportDashboard = () => {
    // 导出仪表板为图片
    console.log('导出仪表板');

    // 这里可以实现将整个仪表板导出为图片的功能
    // 可以调用每个图表的导出方法，然后组合成一个图片
    context?.$toolUtil.message('仪表板导出功能开发中', 'info');
}

const resetChartInteractions = () => {
    // 重置所有图表交互状态
    chartInteraction.value = {
        selectedMetric: null,
        selectedTimeRange: null,
        selectedDataPoint: null,
        highlightedCategories: [],
        filterEnabled: false
    };

    // 可以调用图表的reset方法来清除高亮状态
    // if (trendChartRef.value) trendChartRef.value.resetHighlight();
    // if (boxplotChartRef.value) boxplotChartRef.value.resetHighlight();
    // if (radarChartRef.value) radarChartRef.value.resetHighlight();
    // if (heatmapChartRef.value) heatmapChartRef.value.resetHighlight();

    context?.$toolUtil.message('图表交互已重置', 'info');
}

// 工具函数
// 获取指标状态值
const getMetricStatus = (metric) => {
    switch (metric) {
        case 'blood_pressure': return bloodPressureStatus.value;
        case 'blood_sugar': return bloodSugarStatus.value;
        case 'blood_lipid': return bloodLipidStatus.value;
        case 'heart_rate': return heartRateStatus.value;
        case 'bmi': return bmiStatus.value;
        default: return '正常';
    }
};

const getMetricStatusClass = (metric) => {
    // 根据指标状态返回CSS类
    const status = getMetricStatus(metric);
    if (status === '异常') return 'metric-abnormal';
    if (status === '警告') return 'metric-warning';
    return 'metric-normal';
};

const getMetricTagType = (metric) => {
    // 根据指标状态返回标签类型
    const status = getMetricStatus(metric);
    if (status === '异常') return 'danger';
    if (status === '警告') return 'warning';
    return 'success';
};

const getMetricStatusText = (metric) => {
    // 根据指标状态返回文本
    return getMetricStatus(metric) || '正常';
};


const getRiskTagType = (riskLevel) => {
    switch (riskLevel) {
        case '高风险': return 'danger';
        case '中风险': return 'warning';
        case '低风险': return 'success';
        default: return 'info';
    }
};

const getMetricIcon = (metric) => {
    switch (metric) {
        case 'blood_pressure': return TrendCharts;
        case 'systolic': return TrendCharts;
        case 'diastolic': return TrendCharts;
        case 'blood_sugar': return Sugar;
        case 'heart_rate': return Monitor;
        case 'bmi': return DataLine;
        case 'cholesterol': return DataLine;
        case 'weight': return DataLine;
        default: return DataLine;
    }
};

const getMetricIconClass = (metric) => {
    return `metric-icon-${metric}`;
};

const getValueClass = (severity) => {
    switch (severity) {
        case '严重': return 'value-severe';
        case '中度': return 'value-moderate';
        case '轻微': return 'value-mild';
        default: return '';
    }
};

const getSeverityTagType = (severity) => {
    switch (severity) {
        case '严重': return 'danger';
        case '中度': return 'warning';
        case '轻微': return 'info';
        default: return '';
    }
};

const getSeverityText = (severity) => {
    return severity || '未知';
};

const getRiskProgressStatus = (riskLevel) => {
    switch (riskLevel) {
        case '高风险': return 'exception';
        case '中风险': return 'warning';
        case '低风险': return 'success';
        default: return '';
    }
};

const getMetricName = (metric) => {
    switch (metric) {
        case 'blood_pressure': return '血压';
        case 'systolic': return '收缩压';
        case 'diastolic': return '舒张压';
        case 'blood_sugar': return '血糖';
        case 'heart_rate': return '心率';
        case 'weight': return '体重';
        case 'bmi': return 'BMI';
        case 'cholesterol': return '总胆固醇';
        default: return metric;
    }
};

const getMetricUnit = (metric) => {
    switch (metric) {
        case 'blood_pressure': return 'mmHg';
        case 'systolic': return 'mmHg';
        case 'diastolic': return 'mmHg';
        case 'blood_sugar': return 'mmol/L';
        case 'heart_rate': return '次/分钟';
        case 'weight': return 'kg';
        case 'bmi': return 'kg/m²';
        case 'cholesterol': return 'mg/dL';
        default: return '';
    }
};

const getNormalRangeMin = (metric) => {
    switch (metric) {
        case 'blood_pressure': return 90; // 收缩压正常下限
        case 'systolic': return 90;
        case 'diastolic': return 60;
        case 'blood_sugar': return 3.9;
        case 'heart_rate': return 60;
        case 'weight': return 40; // 合理最低体重
        case 'bmi': return 18.5;
        case 'cholesterol': return 0; // 无下限
        default: return 0;
    }
};

const getNormalRangeMax = (metric) => {
    switch (metric) {
        case 'blood_pressure': return 140; // 收缩压正常上限
        case 'systolic': return 140;
        case 'diastolic': return 90;
        case 'blood_sugar': return 6.1;
        case 'heart_rate': return 100;
        case 'weight': return 120; // 合理最高体重
        case 'bmi': return 24;
        case 'cholesterol': return 200; // 正常上限
        default: return 100;
    }
};

// 趋势分析图事件处理
const handleTrendChange = (trendData) => {
    console.log('趋势变化:', trendData)
    // 更新趋势分析数据
    trendAnalysis.value = {
        direction: trendData.trend,
        change_percent: trendData.changePercent?.toFixed(1) + '%',
        mean_value: trendData.avgSecond?.toFixed(1),
        prediction: trendData.trend === '上升' ? '需关注上升趋势' : trendData.trend === '下降' ? '趋势向好' : '趋势稳定'
    }
}

const handleAnomalyDetected = (anomalyData) => {
    console.log('异常检测:', anomalyData)
    if (anomalyData.anomalies && anomalyData.anomalies.length > 0) {
        // 可以显示通知或更新异常列表
        context?.$toolUtil.message(`检测到${anomalyData.total}个异常值`, 'warning')
        // 更新异常列表
        updateAnomalyListFromDetection(anomalyData)
    }
}

const handleDataPointClick = (pointData) => {
    console.log('趋势图数据点点击:', pointData)

    // 更新联动状态
    chartInteraction.value = {
        ...chartInteraction.value,
        selectedMetric: pointData.metric,
        selectedDataPoint: pointData.pointData,
        selectedTimeRange: {
            start: pointData.pointData.time,
            end: pointData.pointData.time
        }
    }

    // 显示数据点详情
    showDataPointDetail(pointData)

    // 联动其他图表
    syncChartsWithSelectedPoint(pointData)
}

// 生命周期
onMounted(() => {
    init();
});

onUnmounted(() => {
    // 清理图表
    if (trendChartRef.value) {
        trendChartRef.value.dispose();
        trendChartRef.value = null;
    }
    // 移除事件监听
    window.removeEventListener('resize', handleChartResize);
});
</script>

<style lang="scss" scoped>
.patient-detail-analysis-page {
    padding: 20px;
    max-width: 1400px;
    margin: 0 auto;

    .breadcrumb-wrapper {
        margin-bottom: 20px;
    }

    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;

        .card-title {
            font-size: 18px;
            font-weight: bold;
        }

        .header-actions {
            display: flex;
            gap: 10px;
        }

        .time-range-selector {
            display: flex;
            align-items: center;
        }
    }

    .patient-basic-card,
    .health-metrics-card,
    .trend-analysis-card,
    .anomaly-card,
    .advanced-analysis-card,
    .ai-suggestions-card {
        margin-bottom: 20px;
    }

    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 20px;
        margin-top: 15px;

        .metric-card {
            border: 1px solid #e4e7ed;
            border-radius: 8px;
            padding: 15px;
            transition: all 0.3s;

            &:hover {
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
                transform: translateY(-2px);
            }

            &.metric-normal {
                border-left: 4px solid #67c23a;
            }

            &.metric-warning {
                border-left: 4px solid #e6a23c;
            }

            &.metric-danger {
                border-left: 4px solid #f56c6c;
            }

            .metric-header {
                display: flex;
                align-items: center;
                margin-bottom: 15px;

                .metric-icon {
                    font-size: 20px;
                    margin-right: 10px;
                    color: #409eff;
                }

                .metric-title {
                    font-size: 16px;
                    font-weight: bold;
                    flex-grow: 1;
                }
            }

            .metric-content {
                .metric-value {
                    display: flex;
                    align-items: baseline;
                    margin-bottom: 10px;

                    .value {
                        font-size: 24px;
                        font-weight: bold;
                        margin-right: 5px;
                    }

                    .unit {
                        font-size: 14px;
                        color: #909399;
                    }
                }

                .metric-details {
                    font-size: 14px;
                    color: #606266;

                    div {
                        margin-bottom: 5px;
                    }
                }
            }
        }
    }

    .trend-chart-container {
        margin-top: 15px;

        .trend-chart {
            margin-bottom: 20px;
        }

        .trend-summary {
            margin-top: 20px;
        }

        .no-data {
            text-align: center;
            padding: 40px 0;
            color: #909399;
        }
    }

    .anomaly-card {
        .badge {
            margin-right: 10px;
        }

        .metric-cell {
            display: flex;
            align-items: center;

            .metric-icon {
                margin-right: 8px;
                font-size: 16px;
            }
        }

        .value-severe {
            color: #f56c6c;
            font-weight: bold;
        }

        .value-moderate {
            color: #e6a23c;
            font-weight: bold;
        }

        .value-mild {
            color: #409eff;
            font-weight: bold;
        }

        .no-anomaly {
            padding: 40px 0;
            text-align: center;
        }
    }

    .advanced-analysis-card {
        .analysis-section-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;

            h4 {
                margin: 0;
                font-size: 16px;
                font-weight: bold;
                color: #303133;
            }
        }

        .distribution-analysis,
        .multidimensional-analysis,
        .correlation-analysis {
            margin-top: 10px;
        }

        .no-advanced-data {
            padding: 60px 0;
            text-align: center;
            color: #909399;
        }

        // 图表容器样式
        ::v-deep(.base-chart) {
            border-radius: 8px;
            overflow: hidden;
        }

        // 图表加载状态
        ::v-deep(.chart-loading) {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }

        // 图表错误状态
        ::v-deep(.chart-error) {
            background: linear-gradient(135deg, #ffeaea 0%, #ffcccc 100%);
        }
    }

    .ai-suggestions-card {
        .suggestions-content {
            .risk-assessment {
                margin-bottom: 30px;

                h4 {
                    margin-bottom: 15px;
                    color: #303133;
                }

                .risk-details {
                    display: flex;
                    align-items: center;
                    margin-top: 15px;
                    gap: 15px;

                    .risk-reason {
                        color: #606266;
                        font-size: 14px;
                    }
                }
            }

            .suggestions-list {
                h4 {
                    margin-bottom: 15px;
                    color: #303133;
                }

                .suggestion-item {
                    margin-bottom: 15px;
                }

                .no-suggestions {
                    padding: 30px 0;
                    text-align: center;
                }
            }

            .action-buttons {
                display: flex;
                justify-content: center;
                gap: 15px;
                margin-top: 30px;
            }
        }

        .no-analysis {
            padding: 60px 0;
            text-align: center;
        }
    }
}
</style>