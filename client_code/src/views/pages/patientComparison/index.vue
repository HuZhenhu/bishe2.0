<template>
    <div class="patient-comparison-page">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item :to="{ path: '/index/yonghuList' }">患者管理</el-breadcrumb-item>
                    <el-breadcrumb-item>患者对比分析</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
        </div>

        <!-- 对比配置面板 -->
        <el-card class="config-card" shadow="hover">
            <template #header>
                <div class="card-header">
                    <span class="card-title">对比分析配置</span>
                    <el-button type="primary" :loading="analyzing" @click="runComparison">
                        <el-icon><Search /></el-icon>
                        开始对比分析
                    </el-button>
                </div>
            </template>

            <div class="config-content">
                <!-- 对比模式选择 -->
                <div class="config-section">
                    <h4>对比模式</h4>
                    <el-radio-group v-model="comparisonMode" @change="handleModeChange">
                        <el-radio-button label="cross_patient">多患者对比</el-radio-button>
                        <el-radio-button label="cross_time">单患者多时间段对比</el-radio-button>
                    </el-radio-group>
                </div>

                <!-- 多患者对比配置 -->
                <div v-if="comparisonMode === 'cross_patient'" class="config-section">
                    <h4>选择患者（最多5名）</h4>
                    <div class="patient-selection">
                        <el-select
                            v-model="selectedPatientIds"
                            multiple
                            filterable
                            placeholder="选择要对比的患者"
                            style="width: 100%;"
                            :max="5"
                            @change="handlePatientSelectionChange"
                        >
                            <el-option
                                v-for="patient in patientList"
                                :key="patient.yonghuzhanghao"
                                :label="`${patient.xingming} (${patient.yonghuzhanghao})`"
                                :value="patient.yonghuzhanghao"
                            />
                        </el-select>
                        <div class="selected-patients">
                            <div v-for="patientId in selectedPatientIds" :key="patientId" class="patient-tag">
                                <el-tag closable @close="removePatient(patientId)">
                                    {{ getPatientName(patientId) }}
                                </el-tag>
                            </div>
                            <div v-if="selectedPatientIds.length === 0" class="empty-hint">
                                请选择1-5名患者进行对比
                            </div>
                        </div>
                    </div>

                    <div class="timeframe-section">
                        <h4>时间范围</h4>
                        <el-radio-group v-model="timeframe" size="small">
                            <el-radio-button label="7d">近7天</el-radio-button>
                            <el-radio-button label="30d">近30天</el-radio-button>
                            <el-radio-button label="90d">近90天</el-radio-button>
                            <el-radio-button label="all">全部数据</el-radio-button>
                        </el-radio-group>
                    </div>
                </div>

                <!-- 单患者多时间段对比配置 -->
                <div v-if="comparisonMode === 'cross_time'" class="config-section">
                    <h4>选择患者</h4>
                    <el-select
                        v-model="singlePatientId"
                        filterable
                        placeholder="选择患者"
                        style="width: 100%;"
                        @change="handleSinglePatientChange"
                    >
                        <el-option
                            v-for="patient in patientList"
                            :key="patient.yonghuzhanghao"
                            :label="`${patient.xingming} (${patient.yonghuzhanghao})`"
                            :value="patient.yonghuzhanghao"
                        />
                    </el-select>

                    <div class="timeframe-comparison">
                        <h4>对比时间段</h4>
                        <div class="timeframe-pair">
                            <div class="timeframe-item">
                                <label>时间段1：</label>
                                <el-select v-model="timeframe1" size="small" style="width: 120px;">
                                    <el-option label="近7天" value="7d"></el-option>
                                    <el-option label="近30天" value="30d"></el-option>
                                    <el-option label="近90天" value="90d"></el-option>
                                    <el-option label="全部数据" value="all"></el-option>
                                </el-select>
                            </div>
                            <div class="timeframe-item">
                                <label>时间段2：</label>
                                <el-select v-model="timeframe2" size="small" style="width: 120px;">
                                    <el-option label="近7天" value="7d"></el-option>
                                    <el-option label="近30天" value="30d"></el-option>
                                    <el-option label="近90天" value="90d"></el-option>
                                    <el-option label="全部数据" value="all"></el-option>
                                </el-select>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- 指标选择 -->
                <div class="config-section">
                    <h4>对比指标</h4>
                    <el-checkbox-group v-model="selectedMetrics">
                        <el-checkbox label="blood_pressure">血压</el-checkbox>
                        <el-checkbox label="blood_sugar">血糖</el-checkbox>
                        <el-checkbox label="weight">体重</el-checkbox>
                        <el-checkbox label="bmi">BMI</el-checkbox>
                        <el-checkbox label="heart_rate">心率</el-checkbox>
                        <el-checkbox label="cholesterol">胆固醇</el-checkbox>
                    </el-checkbox-group>
                </div>

                <!-- 图表类型 -->
                <div class="config-section">
                    <h4>图表类型</h4>
                    <el-radio-group v-model="chartType" size="small">
                        <el-radio-button label="bar">柱状图</el-radio-button>
                        <el-radio-button label="line">折线图</el-radio-button>
                    </el-radio-group>
                </div>
            </div>
        </el-card>

        <!-- 对比结果展示 -->
        <div v-if="comparisonResult" class="results-section">
            <!-- 图表展示 -->
            <el-card class="chart-card" shadow="hover">
                <template #header>
                    <div class="card-header">
                        <span class="card-title">对比图表</span>
                        <div class="chart-actions">
                            <el-button size="small" @click="downloadChart">下载图表</el-button>
                            <el-button size="small" @click="toggleFullscreen">全屏查看</el-button>
                        </div>
                    </div>
                </template>

                <div class="chart-container">
                    <div ref="chartRef" class="comparison-chart" style="width: 100%; height: 500px;"></div>
                </div>
            </el-card>

            <!-- 数据表格 -->
            <el-card class="data-card" shadow="hover">
                <template #header>
                    <div class="card-header">
                        <span class="card-title">对比数据详情</span>
                        <el-button size="small" @click="exportData">导出数据</el-button>
                    </div>
                </template>

                <div v-if="comparisonMode === 'cross_patient'" class="data-content">
                    <el-table :data="patientTableData" border stripe style="width: 100%">
                        <el-table-column prop="patient" label="患者" width="150" fixed>
                            <template #default="{ row }">
                                <div class="patient-cell">
                                    <span class="patient-name">{{ row.patient_name }}</span>
                                    <span class="patient-id">({{ row.patient_id }})</span>
                                </div>
                            </template>
                        </el-table-column>
                        <el-table-column prop="age" label="年龄" width="80"></el-table-column>
                        <el-table-column prop="gender" label="性别" width="80"></el-table-column>
                        <el-table-column v-for="metric in selectedMetrics" :key="metric" :label="getMetricLabel(metric)">
                            <template #default="{ row }">
                                <div v-if="row.metrics[metric]" class="metric-cell">
                                    <div v-if="metric === 'blood_pressure'">
                                        <div class="metric-value">{{ row.metrics[metric].value }}</div>
                                        <div class="metric-category" :class="getCategoryClass(row.metrics[metric].category)">
                                            {{ row.metrics[metric].category || '--' }}
                                        </div>
                                    </div>
                                    <div v-else>
                                        <div class="metric-value">{{ row.metrics[metric].value }} {{ getMetricUnit(metric) }}</div>
                                        <div v-if="row.metrics[metric].category" class="metric-category" :class="getCategoryClass(row.metrics[metric].category)">
                                            {{ row.metrics[metric].category }}
                                        </div>
                                    </div>
                                </div>
                                <div v-else class="no-data">--</div>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <div v-if="comparisonMode === 'cross_time'" class="data-content">
                    <el-table :data="timeframeTableData" border stripe style="width: 100%">
                        <el-table-column prop="timeframe" label="时间段" width="150" fixed></el-table-column>
                        <el-table-column prop="record_count" label="数据记录数" width="120"></el-table-column>
                        <el-table-column v-for="metric in selectedMetrics" :key="metric" :label="getMetricLabel(metric)">
                            <template #default="{ row }">
                                <div v-if="row.metrics[metric]" class="metric-cell">
                                    <div v-if="metric === 'blood_pressure'">
                                        <div class="metric-value">{{ row.metrics[metric].value }}</div>
                                        <div class="metric-category">{{ row.metrics[metric].category || '--' }}</div>
                                    </div>
                                    <div v-else>
                                        <div class="metric-value">{{ row.metrics[metric].value }} {{ getMetricUnit(metric) }}</div>
                                        <div v-if="row.metrics[metric].category" class="metric-category">
                                            {{ row.metrics[metric].category }}
                                        </div>
                                    </div>
                                </div>
                                <div v-else class="no-data">--</div>
                            </template>
                        </el-table-column>
                    </el-table>

                    <!-- 时间段变化分析 -->
                    <div v-if="timeframeComparison" class="timeframe-analysis">
                        <h4>时间段变化分析</h4>
                        <el-table :data="timeframeChangeData" border stripe style="width: 100%; margin-top: 10px;">
                            <el-table-column prop="metric" label="指标" width="150"></el-table-column>
                            <el-table-column prop="timeframe1_value" :label="`${timeframe1Label}数值`" width="120">
                                <template #default="{ row }">
                                    {{ row.timeframe1_value }} {{ getMetricUnit(row.metric) }}
                                </template>
                            </el-table-column>
                            <el-table-column prop="timeframe2_value" :label="`${timeframe2Label}数值`" width="120">
                                <template #default="{ row }">
                                    {{ row.timeframe2_value }} {{ getMetricUnit(row.metric) }}
                                </template>
                            </el-table-column>
                            <el-table-column prop="change" label="变化量" width="120">
                                <template #default="{ row }">
                                    <span :class="getChangeClass(row.change)">
                                        {{ row.change > 0 ? '+' : '' }}{{ row.change.toFixed(2) }} {{ getMetricUnit(row.metric) }}
                                    </span>
                                </template>
                            </el-table-column>
                            <el-table-column prop="change_percent" label="变化百分比" width="120">
                                <template #default="{ row }">
                                    <span :class="getChangeClass(row.change)">
                                        {{ row.change > 0 ? '+' : '' }}{{ row.change_percent.toFixed(1) }}%
                                    </span>
                                </template>
                            </el-table-column>
                            <el-table-column prop="trend" label="趋势" width="100">
                                <template #default="{ row }">
                                    <el-tag :type="getTrendTagType(row.trend)" size="small">
                                        {{ row.trend }}
                                    </el-tag>
                                </template>
                            </el-table-column>
                            <el-table-column prop="significance" label="显著性" width="100">
                                <template #default="{ row }">
                                    <el-tag :type="getSignificanceTagType(row.significance)" size="small">
                                        {{ row.significance }}
                                    </el-tag>
                                </template>
                            </el-table-column>
                        </el-table>
                    </div>
                </div>
            </el-card>

            <!-- 分析摘要 -->
            <el-card class="summary-card" shadow="hover">
                <template #header>
                    <div class="card-header">
                        <span class="card-title">分析摘要</span>
                    </div>
                </template>

                <div class="summary-content">
                    <div class="summary-text">{{ comparisonResult.summary }}</div>
                    <div v-if="comparisonAnalysis" class="analysis-details">
                        <h4>关键发现：</h4>
                        <ul>
                            <li v-for="(finding, index) in keyFindings" :key="index">{{ finding }}</li>
                        </ul>
                    </div>
                </div>
            </el-card>

            <!-- 操作按钮 -->
            <div class="action-buttons">
                <el-button type="primary" @click="generateReport">生成对比报告</el-button>
                <el-button type="success" @click="saveComparison">保存对比结果</el-button>
                <el-button @click="resetComparison">重新配置</el-button>
            </div>
        </div>

        <!-- 空状态 -->
        <div v-else class="empty-state">
            <el-empty description="请配置对比参数并开始分析">
                <template #image>
                    <el-icon size="60"><DataAnalysis /></el-icon>
                </template>
            </el-empty>
        </div>
    </div>
</template>

<script setup>
import { ref, getCurrentInstance, onMounted, onUnmounted, nextTick, computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useStore } from 'vuex';
import * as echarts from 'echarts';

// 图标组件引入
import {
    Search,
    DataAnalysis
} from '@element-plus/icons-vue';

const store = useStore();
const context = getCurrentInstance()?.appContext.config.globalProperties;
const route = useRoute();
const router = useRouter();
const baseUrl = ref(context?.$config?.url || '');

// 配置数据
const comparisonMode = ref('cross_patient'); // cross_patient, cross_time
const selectedPatientIds = ref([]);
const singlePatientId = ref('');
const patientList = ref([]);
const selectedMetrics = ref(['blood_pressure', 'blood_sugar', 'weight', 'bmi', 'heart_rate']);
const timeframe = ref('30d');
const timeframe1 = ref('30d');
const timeframe2 = ref('90d');
const chartType = ref('bar');

// 分析状态
const analyzing = ref(false);
const comparisonResult = ref(null);
const comparisonAnalysis = ref(null);
const timeframeComparison = ref(null);
const chartRef = ref(null);
const chartInstance = ref(null);

// 计算属性
const patientTableData = computed(() => {
    if (!comparisonResult.value || comparisonMode.value !== 'cross_patient') return [];

    return comparisonResult.value.patients.map(patient => ({
        patient_id: patient.patient_id,
        patient_name: patient.patient_name,
        age: patient.age,
        gender: patient.gender,
        metrics: patient.metrics || {}
    }));
});

const timeframeTableData = computed(() => {
    if (!comparisonResult.value || comparisonMode.value !== 'cross_time') return [];

    return comparisonResult.value.timeframe_results.map((result, index) => ({
        timeframe: `时间段${index + 1} (${result.timeframe})`,
        record_count: result.record_count,
        metrics: result.metrics || {}
    }));
});

const timeframeChangeData = computed(() => {
    if (!timeframeComparison.value) return [];

    return Object.entries(timeframeComparison.value).map(([metric, analysis]) => ({
        metric,
        metric_label: getMetricLabel(metric),
        timeframe1_value: analysis.timeframe1_value,
        timeframe2_value: analysis.timeframe2_value,
        change: analysis.change,
        change_percent: analysis.change_percent,
        trend: analysis.trend,
        significance: analysis.significance
    }));
});

const keyFindings = computed(() => {
    const findings = [];

    if (comparisonMode.value === 'cross_patient' && comparisonAnalysis.value) {
        Object.entries(comparisonAnalysis.value).forEach(([metric, analysis]) => {
            if (analysis.range > 0) {
                const metricLabel = getMetricLabel(metric);
                findings.push(`${metricLabel}差异明显，范围: ${analysis.min.toFixed(1)}-${analysis.max.toFixed(1)}${getMetricUnit(metric)}`);
            }
        });
    } else if (comparisonMode.value === 'cross_time' && timeframeComparison.value) {
        Object.entries(timeframeComparison.value).forEach(([metric, analysis]) => {
            if (analysis.significance === '显著') {
                const metricLabel = getMetricLabel(metric);
                const trend = analysis.trend === '上升' ? '升高' : '降低';
                findings.push(`${metricLabel}${trend}${Math.abs(analysis.change_percent).toFixed(1)}%，变化显著`);
            }
        });
    }

    return findings.length > 0 ? findings : ['各项指标变化平稳，无显著差异'];
});

const timeframe1Label = computed(() => {
    const labels = { '7d': '近7天', '30d': '近30天', '90d': '近90天', 'all': '全部数据' };
    return labels[timeframe1.value] || timeframe1.value;
});

const timeframe2Label = computed(() => {
    const labels = { '7d': '近7天', '30d': '近30天', '90d': '近90天', 'all': '全部数据' };
    return labels[timeframe2.value] || timeframe2.value;
});

// 生命周期
onMounted(() => {
    loadPatientList();
    // 如果有URL参数，初始化配置
    if (route.query.patientIds) {
        selectedPatientIds.value = route.query.patientIds.split(',');
    }
    if (route.query.metrics) {
        selectedMetrics.value = route.query.metrics.split(',');
    }
});

onUnmounted(() => {
    // 清理图表
    if (chartInstance.value) {
        chartInstance.value.dispose();
        chartInstance.value = null;
    }
});

// 方法
const loadPatientList = async () => {
    try {
        const res = await context?.$http({
            url: 'yonghu/list',
            method: 'post',
            data: {
                page: 1,
                limit: 100,
                sort: 'addtime',
                order: 'desc'
            }
        });

        if (res.data.code === 200) {
            patientList.value = res.data.data.list || [];
        }
    } catch (error) {
        console.error('加载患者列表失败:', error);
        context?.$toolUtil.message('加载患者列表失败', 'error');
    }
};

const getPatientName = (patientId) => {
    const patient = patientList.value.find(p => p.yonghuzhanghao === patientId);
    return patient ? `${patient.xingming} (${patient.yonghuzhanghao})` : patientId;
};

const handleModeChange = (mode) => {
    // 切换模式时清空结果
    comparisonResult.value = null;
    comparisonAnalysis.value = null;
    timeframeComparison.value = null;
    if (chartInstance.value) {
        chartInstance.value.dispose();
        chartInstance.value = null;
    }
};

const handlePatientSelectionChange = (value) => {
    // 限制最多选择5个患者
    if (value.length > 5) {
        selectedPatientIds.value = value.slice(0, 5);
        context?.$toolUtil.message('最多只能选择5名患者', 'warning');
    }
};

const removePatient = (patientId) => {
    selectedPatientIds.value = selectedPatientIds.value.filter(id => id !== patientId);
};

const handleSinglePatientChange = (value) => {
    // 清空结果
    comparisonResult.value = null;
};

const getMetricLabel = (metric) => {
    const labels = {
        'blood_pressure': '血压',
        'blood_sugar': '血糖',
        'weight': '体重',
        'bmi': 'BMI',
        'heart_rate': '心率',
        'cholesterol': '胆固醇'
    };
    return labels[metric] || metric;
};

const getMetricUnit = (metric) => {
    const units = {
        'blood_pressure': 'mmHg',
        'blood_sugar': 'mmol/L',
        'weight': 'kg',
        'bmi': 'kg/m²',
        'heart_rate': '次/分钟',
        'cholesterol': 'mg/dL'
    };
    return units[metric] || '';
};

const getCategoryClass = (category) => {
    if (!category) return '';

    if (category.includes('正常') || category.includes('良好')) return 'category-normal';
    if (category.includes('异常') || category.includes('高') || category.includes('危险')) return 'category-abnormal';
    if (category.includes('警告') || category.includes('注意')) return 'category-warning';
    return '';
};

const getChangeClass = (change) => {
    if (change > 0) return 'change-positive';
    if (change < 0) return 'change-negative';
    return 'change-neutral';
};

const getTrendTagType = (trend) => {
    if (trend === '上升') return 'danger';
    if (trend === '下降') return 'success';
    return 'info';
};

const getSignificanceTagType = (significance) => {
    if (significance === '显著') return 'warning';
    if (significance === '轻微') return 'info';
    return '';
};

const runComparison = async () => {
    // 验证配置
    if (comparisonMode.value === 'cross_patient') {
        if (selectedPatientIds.value.length < 1) {
            context?.$toolUtil.message('请至少选择1名患者', 'warning');
            return;
        }
    } else if (comparisonMode.value === 'cross_time') {
        if (!singlePatientId.value) {
            context?.$toolUtil.message('请选择患者', 'warning');
            return;
        }
    }

    if (selectedMetrics.value.length === 0) {
        context?.$toolUtil.message('请至少选择1个对比指标', 'warning');
        return;
    }

    analyzing.value = true;

    try {
        const params = {
            metrics: selectedMetrics.value.join(','),
            comparison_mode: comparisonMode.value,
            chart_type: chartType.value
        };

        if (comparisonMode.value === 'cross_patient') {
            params.patient_ids = selectedPatientIds.value.join(',');
            params.timeframe = timeframe.value;
        } else {
            params.patient_id = singlePatientId.value;
            params.timeframe1 = timeframe1.value;
            params.timeframe2 = timeframe2.value;
        }

        const res = await context?.$http({
            url: 'health_visualization/comparison',
            method: 'post',
            data: params
        });

        if (res.data.code === 200) {
            comparisonResult.value = res.data.data;

            if (comparisonMode.value === 'cross_patient') {
                comparisonAnalysis.value = res.data.data.comparison_analysis;
            } else {
                timeframeComparison.value = res.data.data.timeframe_comparison;
            }

            // 渲染图表
            nextTick(() => {
                renderChart();
            });

            context?.$toolUtil.message('对比分析完成', 'success');
        } else {
            context?.$toolUtil.message(`分析失败: ${res.data.msg}`, 'error');
        }
    } catch (error) {
        console.error('对比分析失败:', error);
        context?.$toolUtil.message('分析失败，请重试', 'error');
    } finally {
        analyzing.value = false;
    }
};

const renderChart = () => {
    if (!comparisonResult.value || !comparisonResult.value.chart_data) return;

    if (!chartRef.value) return;

    // 销毁旧图表
    if (chartInstance.value) {
        chartInstance.value.dispose();
    }

    // 创建新图表
    chartInstance.value = echarts.init(chartRef.value);

    const chartData = comparisonResult.value.chart_data;
    const isBarChart = chartType.value === 'bar';

    const series = chartData.datasets.map(dataset => ({
        name: getMetricLabel(dataset.label),
        type: isBarChart ? 'bar' : 'line',
        data: dataset.data,
        itemStyle: {
            color: isBarChart ? null : '#409EFF'
        },
        lineStyle: {
            width: 3
        },
        smooth: true,
        showSymbol: true
    }));

    const option = {
        title: {
            text: comparisonMode.value === 'cross_patient' ? '多患者健康指标对比' : '单患者多时间段健康指标对比',
            left: 'center'
        },
        tooltip: {
            trigger: 'axis',
            axisPointer: {
                type: 'shadow'
            },
            formatter: function(params) {
                let result = params[0].name + '<br/>';
                params.forEach(function(item) {
                    const metricLabel = getMetricLabel(item.seriesName);
                    const unit = getMetricUnit(item.seriesName);
                    result += item.marker + metricLabel + ': ' + item.value + ' ' + unit + '<br/>';
                });
                return result;
            }
        },
        legend: {
            data: chartData.datasets.map(d => getMetricLabel(d.label)),
            top: 30
        },
        grid: {
            left: '3%',
            right: '4%',
            bottom: '3%',
            containLabel: true
        },
        xAxis: {
            type: 'category',
            data: chartData.labels,
            axisLabel: {
                rotate: comparisonMode.value === 'cross_patient' && selectedPatientIds.value.length > 3 ? 45 : 0
            }
        },
        yAxis: {
            type: 'value'
        },
        series: series
    };

    chartInstance.value.setOption(option);

    // 响应窗口大小变化
    window.addEventListener('resize', handleChartResize);
};

const handleChartResize = () => {
    if (chartInstance.value) {
        chartInstance.value.resize();
    }
};

const downloadChart = () => {
    if (!chartInstance.value) {
        context?.$toolUtil.message('图表未生成', 'warning');
        return;
    }

    const url = chartInstance.value.getDataURL({
        type: 'png',
        pixelRatio: 2,
        backgroundColor: '#fff'
    });

    const link = document.createElement('a');
    link.href = url;
    link.download = `患者对比图表_${new Date().getTime()}.png`;
    link.click();
};

const toggleFullscreen = () => {
    if (!chartRef.value) {
        context?.$toolUtil.message('图表未生成', 'warning');
        return;
    }

    const chartElement = chartRef.value;
    if (!document.fullscreenElement) {
        if (chartElement.requestFullscreen) {
            chartElement.requestFullscreen();
        } else if (chartElement.webkitRequestFullscreen) {
            chartElement.webkitRequestFullscreen();
        } else if (chartElement.msRequestFullscreen) {
            chartElement.msRequestFullscreen();
        }
        context?.$toolUtil.message('已进入全屏模式，按ESC退出', 'success');
    } else {
        if (document.exitFullscreen) {
            document.exitFullscreen();
        } else if (document.webkitExitFullscreen) {
            document.webkitExitFullscreen();
        } else if (document.msExitFullscreen) {
            document.msExitFullscreen();
        }
        context?.$toolUtil.message('已退出全屏模式', 'info');
    }
};

const exportData = async () => {
    if (!comparisonResult.value) {
        context?.$toolUtil.message('没有对比数据可供导出', 'warning');
        return;
    }

    try {
        let csvContent = "data:text/csv;charset=utf-8,\uFEFF";

        if (comparisonMode.value === 'cross_patient') {
            // 多患者对比数据导出
            const headers = ['患者', '患者ID', '年龄', '性别'];
            selectedMetrics.value.forEach(metric => {
                headers.push(getMetricLabel(metric));
                headers.push(`${getMetricLabel(metric)}-状态`);
            });

            csvContent += headers.join(',') + '\n';

            patientTableData.value.forEach(row => {
                const rowData = [
                    `"${row.patient_name}"`,
                    `"${row.patient_id}"`,
                    row.age || '',
                    row.gender || ''
                ];

                selectedMetrics.value.forEach(metric => {
                    if (row.metrics[metric]) {
                        if (metric === 'blood_pressure') {
                            rowData.push(`"${row.metrics[metric].value}"`);
                            rowData.push(`"${row.metrics[metric].category || ''}"`);
                        } else {
                            rowData.push(row.metrics[metric].value || '');
                            rowData.push(`"${row.metrics[metric].category || ''}"`);
                        }
                    } else {
                        rowData.push('');
                        rowData.push('');
                    }
                });

                csvContent += rowData.join(',') + '\n';
            });
        } else {
            // 单患者多时间段对比数据导出
            const headers = ['时间段', '数据记录数'];
            selectedMetrics.value.forEach(metric => {
                headers.push(getMetricLabel(metric));
            });

            csvContent += headers.join(',') + '\n';

            timeframeTableData.value.forEach(row => {
                const rowData = [
                    `"${row.timeframe}"`,
                    row.record_count || 0
                ];

                selectedMetrics.value.forEach(metric => {
                    if (row.metrics[metric]) {
                        if (metric === 'blood_pressure') {
                            rowData.push(`"${row.metrics[metric].value}"`);
                        } else {
                            rowData.push(row.metrics[metric].value || '');
                        }
                    } else {
                        rowData.push('');
                    }
                });

                csvContent += rowData.join(',') + '\n';
            });

            // 添加变化分析数据
            if (timeframeChangeData.value.length > 0) {
                csvContent += '\n时间段变化分析\n';
                const analysisHeaders = ['指标', `${timeframe1Label.value}数值`, `${timeframe2Label.value}数值`, '变化量', '变化百分比', '趋势', '显著性'];
                csvContent += analysisHeaders.join(',') + '\n';

                timeframeChangeData.value.forEach(row => {
                    const rowData = [
                        `"${row.metric_label}"`,
                        row.timeframe1_value || '',
                        row.timeframe2_value || '',
                        row.change || 0,
                        row.change_percent || 0,
                        `"${row.trend}"`,
                        `"${row.significance}"`
                    ];
                    csvContent += rowData.join(',') + '\n';
                });
            }
        }

        // 创建下载链接
        const encodedUri = encodeURI(csvContent);
        const link = document.createElement('a');
        link.href = encodedUri;
        link.download = `患者对比数据_${new Date().getTime()}.csv`;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);

        context?.$toolUtil.message('数据导出成功', 'success');
    } catch (error) {
        console.error('导出数据失败:', error);
        context?.$toolUtil.message('导出数据失败', 'error');
    }
};

const generateReport = async () => {
    if (!comparisonResult.value) {
        context?.$toolUtil.message('没有对比数据可供生成报告', 'warning');
        return;
    }

    try {
        const params = {
            report_type: 'comparison',
            comparison_data: JSON.stringify(comparisonResult.value),
            comparison_mode: comparisonMode.value,
            metrics: selectedMetrics.value.join(','),
            timeframe: timeframe.value
        };

        if (comparisonMode.value === 'cross_patient') {
            params.patient_ids = selectedPatientIds.value.join(',');
        } else {
            params.patient_id = singlePatientId.value;
            params.timeframe1 = timeframe1.value;
            params.timeframe2 = timeframe2.value;
        }

        const res = await context?.$http({
            url: 'smartreport/generate_comparison',
            method: 'post',
            data: params,
            responseType: 'blob' // 接收二进制数据
        });

        if (res.data instanceof Blob) {
            // 创建下载链接
            const url = window.URL.createObjectURL(res.data);
            const link = document.createElement('a');
            link.href = url;
            link.download = `患者对比报告_${new Date().getTime()}.pdf`;
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            window.URL.revokeObjectURL(url);

            context?.$toolUtil.message('报告生成成功，开始下载', 'success');
        } else {
            // 如果不是Blob，可能是错误响应
            const reader = new FileReader();
            reader.onload = function() {
                try {
                    const result = JSON.parse(reader.result);
                    if (result.code !== 200) {
                        context?.$toolUtil.message(`生成报告失败: ${result.msg}`, 'error');
                    }
                } catch (e) {
                    context?.$toolUtil.message('生成报告失败', 'error');
                }
            };
            reader.readAsText(res.data);
        }
    } catch (error) {
        console.error('生成报告失败:', error);
        context?.$toolUtil.message('生成报告失败，请重试', 'error');
    }
};

const saveComparison = async () => {
    if (!comparisonResult.value) {
        context?.$toolUtil.message('没有对比结果可供保存', 'warning');
        return;
    }

    try {
        const saveData = {
            comparison_result: comparisonResult.value,
            comparison_mode: comparisonMode.value,
            selected_metrics: selectedMetrics.value,
            timeframe: timeframe.value,
            chart_type: chartType.value,
            save_time: new Date().toISOString()
        };

        if (comparisonMode.value === 'cross_patient') {
            saveData.patient_ids = selectedPatientIds.value;
            saveData.patient_count = selectedPatientIds.value.length;
        } else {
            saveData.patient_id = singlePatientId.value;
            saveData.timeframe1 = timeframe1.value;
            saveData.timeframe2 = timeframe2.value;
        }

        // 这里可以调用后端API保存对比结果
        // 暂时先保存到本地存储
        const savedComparisons = JSON.parse(localStorage.getItem('saved_patient_comparisons') || '[]');
        savedComparisons.push({
            id: Date.now(),
            ...saveData
        });
        localStorage.setItem('saved_patient_comparisons', JSON.stringify(savedComparisons));

        context?.$toolUtil.message('对比结果已保存到本地', 'success');

        // 如果后端有API，可以调用保存到数据库
        // const res = await context?.$http({
        //     url: 'health_visualization/save_comparison',
        //     method: 'post',
        //     data: saveData
        // });
        // if (res.data.code === 200) {
        //     context?.$toolUtil.message('对比结果已保存', 'success');
        // } else {
        //     context?.$toolUtil.message(`保存失败: ${res.data.msg}`, 'error');
        // }
    } catch (error) {
        console.error('保存对比结果失败:', error);
        context?.$toolUtil.message('保存对比结果失败', 'error');
    }
};

const resetComparison = () => {
    comparisonResult.value = null;
    comparisonAnalysis.value = null;
    timeframeComparison.value = null;
    if (chartInstance.value) {
        chartInstance.value.dispose();
        chartInstance.value = null;
    }

    if (comparisonMode.value === 'cross_patient') {
        selectedPatientIds.value = [];
    } else {
        singlePatientId.value = '';
    }
};

const backClick = () => {
    router.go(-1);
};
</script>

<style lang="scss" scoped>
.patient-comparison-page {
    padding: 20px;
    max-width: 1400px;
    margin: 0 auto;

    .breadcrumb-wrapper {
        margin-bottom: 20px;
    }

    .config-card {
        margin-bottom: 20px;

        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;

            .card-title {
                font-size: 18px;
                font-weight: bold;
            }
        }

        .config-content {
            .config-section {
                margin-bottom: 25px;

                h4 {
                    margin-bottom: 10px;
                    color: #303133;
                    font-size: 16px;
                }

                .patient-selection {
                    .selected-patients {
                        margin-top: 10px;
                        display: flex;
                        flex-wrap: wrap;
                        gap: 8px;

                        .patient-tag {
                            :deep(.el-tag) {
                                font-size: 14px;
                            }
                        }

                        .empty-hint {
                            color: #909399;
                            font-size: 14px;
                        }
                    }
                }

                .timeframe-section,
                .timeframe-comparison {
                    margin-top: 15px;

                    .timeframe-pair {
                        display: flex;
                        gap: 20px;
                        margin-top: 10px;

                        .timeframe-item {
                            display: flex;
                            align-items: center;
                            gap: 8px;

                            label {
                                font-size: 14px;
                                color: #606266;
                                white-space: nowrap;
                            }
                        }
                    }
                }

                :deep(.el-checkbox-group) {
                    display: flex;
                    flex-wrap: wrap;
                    gap: 15px;

                    .el-checkbox {
                        margin-right: 0;
                    }
                }
            }
        }
    }

    .results-section {
        .chart-card {
            margin-bottom: 20px;

            .card-header {
                display: flex;
                justify-content: space-between;
                align-items: center;

                .chart-actions {
                    display: flex;
                    gap: 10px;
                }
            }

            .chart-container {
                .comparison-chart {
                    margin-top: 10px;
                }
            }
        }

        .data-card {
            margin-bottom: 20px;

            .data-content {
                .patient-cell {
                    .patient-name {
                        font-weight: bold;
                    }

                    .patient-id {
                        font-size: 12px;
                        color: #909399;
                        margin-left: 5px;
                    }
                }

                .metric-cell {
                    .metric-value {
                        font-weight: bold;
                        font-size: 14px;
                    }

                    .metric-category {
                        font-size: 12px;
                        margin-top: 2px;

                        &.category-normal {
                            color: #67c23a;
                        }

                        &.category-abnormal {
                            color: #f56c6c;
                        }

                        &.category-warning {
                            color: #e6a23c;
                        }
                    }
                }

                .no-data {
                    color: #909399;
                    font-style: italic;
                }

                .timeframe-analysis {
                    margin-top: 30px;

                    h4 {
                        margin-bottom: 15px;
                        color: #303133;
                    }

                    .change-positive {
                        color: #f56c6c;
                        font-weight: bold;
                    }

                    .change-negative {
                        color: #67c23a;
                        font-weight: bold;
                    }

                    .change-neutral {
                        color: #909399;
                    }
                }
            }
        }

        .summary-card {
            margin-bottom: 20px;

            .summary-content {
                .summary-text {
                    font-size: 16px;
                    line-height: 1.6;
                    color: #303133;
                    margin-bottom: 15px;
                }

                .analysis-details {
                    h4 {
                        margin-bottom: 10px;
                        color: #303133;
                    }

                    ul {
                        margin-left: 20px;

                        li {
                            margin-bottom: 5px;
                            color: #606266;
                            line-height: 1.5;
                        }
                    }
                }
            }
        }

        .action-buttons {
            display: flex;
            justify-content: center;
            gap: 15px;
            margin-top: 30px;
            margin-bottom: 20px;
        }
    }

    .empty-state {
        text-align: center;
        padding: 60px 0;
    }
}
</style>