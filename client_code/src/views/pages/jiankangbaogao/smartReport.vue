<template>
    <div class="smart-report-container">
        <div class="page-header">
            <div class="breadcrumb-wrapper">
                <el-breadcrumb separator="/">
                    <el-breadcrumb-item :to="{ path: '/index' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item :to="{ path: '/index/jiankangbaogaoList' }">健康报告</el-breadcrumb-item>
                    <el-breadcrumb-item>智能报告生成</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
            <div class="back-view">
                <el-button class="back-btn" @click="goBack">返回</el-button>
            </div>
        </div>

        <el-card class="main-card">
            <template #header>
                <div class="card-header">
                    <span class="card-title">智能报告生成</span>
                </div>
            </template>

            <el-form ref="reportFormRef" :model="form" :rules="rules" label-width="140px" class="smart-form">
                <!-- 患者选择 -->
                <el-form-item label="选择患者" prop="patient_id" class="form-item-large">
                    <el-select
                        v-model="form.patient_id"
                        filterable
                        remote
                        reserve-keyword
                        placeholder="请输入患者姓名或账号搜索"
                        :remote-method="searchPatients"
                        :loading="patientLoading"
                        @change="handlePatientChange"
                        class="full-width"
                    >
                        <el-option
                            v-for="patient in patientOptions"
                            :key="patient.id || patient.yonghuzhanghao"
                            :label="`${patient.yonghuxingming} (${patient.yonghuzhanghao})`"
                            :value="patient.yonghuzhanghao"
                        >
                            <div class="patient-option">
                                <span class="patient-name">{{ patient.yonghuxingming }}</span>
                                <span class="patient-info">账号: {{ patient.yonghuzhanghao }}</span>
                                <span class="patient-info">性别: {{ patient.xingbie || '未知' }}</span>
                                <span class="patient-info">年龄: {{ patient.nianling || '未知' }}</span>
                            </div>
                        </el-option>
                    </el-select>

                    <div v-if="selectedPatient" class="patient-details">
                        <el-descriptions :column="2" border size="small">
                            <el-descriptions-item label="姓名">{{ selectedPatient.yonghuxingming }}</el-descriptions-item>
                            <el-descriptions-item label="性别">{{ selectedPatient.xingbie || '未知' }}</el-descriptions-item>
                            <el-descriptions-item label="年龄">{{ selectedPatient.nianling || '未知' }}</el-descriptions-item>
                            <el-descriptions-item label="身高">{{ selectedPatient.shengao || '未记录' }} cm</el-descriptions-item>
                            <el-descriptions-item label="体重">{{ selectedPatient.tizhong || '未记录' }} kg</el-descriptions-item>
                            <el-descriptions-item label="最近记录">
                                {{ latestHealthDate || '无健康数据' }}
                            </el-descriptions-item>
                        </el-descriptions>
                    </div>
                </el-form-item>

                <!-- 报告设置 -->
                <el-divider content-position="left">报告设置</el-divider>

                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="时间范围">
                            <el-select v-model="form.timeframe" class="full-width">
                                <el-option label="全部数据" value="all" />
                                <el-option label="最近7天" value="7d" />
                                <el-option label="最近30天" value="30d" />
                                <el-option label="最近90天" value="90d" />
                            </el-select>
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="报告语言">
                            <el-select v-model="form.language" class="full-width">
                                <el-option label="中文" value="zh-CN" />
                                <el-option label="英文" value="en-US" />
                            </el-select>
                        </el-form-item>
                    </el-col>
                </el-row>

                <!-- 操作按钮 -->
                <el-form-item class="form-actions">
                    <el-button type="primary" @click="analyzeOnly" :loading="analyzing" :disabled="!form.patient_id">
                        仅分析数据
                    </el-button>
                    <el-button type="success" @click="generateReport" :loading="generating" :disabled="!form.patient_id">
                        生成报告
                    </el-button>
                </el-form-item>
            </el-form>
        </el-card>

        <!-- 分析结果预览 -->
        <el-card v-if="analysisResult" class="preview-card">
            <template #header>
                <div class="card-header">
                    <span class="card-title">分析结果预览</span>
                    <el-tag :type="getRiskTagType(analysisResult.risk_assessment?.risk_level)">
                        {{ analysisResult.risk_assessment?.risk_level || '未评估' }}
                    </el-tag>
                </div>
            </template>

            <div v-if="analysisResult">
                <!-- 风险概述 -->
                <div class="risk-overview">
                    <h3>健康风险概述</h3>
                    <div class="risk-level-display">
                        <el-progress
                            :percentage="getRiskPercentage(analysisResult.risk_assessment?.risk_level)"
                            :color="getRiskColor(analysisResult.risk_assessment?.risk_level)"
                            :show-text="false"
                            class="risk-progress"
                        />
                        <div class="risk-text">
                            <span class="risk-label">风险等级: </span>
                            <span :class="['risk-value', getRiskClass(analysisResult.risk_assessment?.risk_level)]">
                                {{ analysisResult.risk_assessment?.risk_level }}
                            </span>
                            <span class="risk-count">
                                (发现 {{ analysisResult.risk_assessment?.risk_count || 0 }} 项风险因素)
                            </span>
                        </div>
                    </div>

                    <!-- 具体风险项 -->
                    <div v-if="analysisResult.risk_assessment?.risks?.length" class="risk-items">
                        <h4>具体风险项:</h4>
                        <el-tag
                            v-for="risk in analysisResult.risk_assessment.risks"
                            :key="risk.type"
                            :type="getRiskTagType(risk.level)"
                            class="risk-tag"
                        >
                            {{ risk.type }} ({{ risk.level }})
                        </el-tag>
                    </div>
                </div>

                <!-- 健康指标 -->
                <div class="health-metrics">
                    <h3>健康指标分析</h3>
                    <el-row :gutter="20">
                        <el-col :span="8" v-if="analysisResult.basic_metrics?.calculated_metrics?.bmi">
                            <div class="metric-card">
                                <div class="metric-title">BMI指数</div>
                                <div class="metric-value">{{ analysisResult.basic_metrics.calculated_metrics.bmi.bmi }}</div>
                                <div class="metric-category">{{ analysisResult.basic_metrics.calculated_metrics.bmi.category_cn }}</div>
                            </div>
                        </el-col>
                        <el-col :span="8" v-if="analysisResult.basic_metrics?.calculated_metrics?.blood_pressure">
                            <div class="metric-card">
                                <div class="metric-title">血压</div>
                                <div class="metric-value">
                                    {{ analysisResult.basic_metrics.calculated_metrics.blood_pressure.systolic }}/{{ analysisResult.basic_metrics.calculated_metrics.blood_pressure.diastolic }}
                                </div>
                                <div class="metric-category">{{ analysisResult.basic_metrics.calculated_metrics.blood_pressure.category_cn }}</div>
                            </div>
                        </el-col>
                        <el-col :span="8" v-if="analysisResult.basic_metrics?.calculated_metrics?.blood_sugar">
                            <div class="metric-card">
                                <div class="metric-title">空腹血糖</div>
                                <div class="metric-value">{{ analysisResult.basic_metrics.calculated_metrics.blood_sugar.glucose }}</div>
                                <div class="metric-category">{{ analysisResult.basic_metrics.calculated_metrics.blood_sugar.category_cn }}</div>
                            </div>
                        </el-col>
                    </el-row>
                </div>

                <!-- 健康建议 -->
                <div v-if="analysisResult.recommendations?.length" class="recommendations">
                    <h3>健康建议</h3>
                    <el-timeline>
                        <el-timeline-item
                            v-for="(rec, index) in analysisResult.recommendations"
                            :key="index"
                            :timestamp="rec.category || '建议'"
                            placement="top"
                        >
                            {{ rec.content }}
                        </el-timeline-item>
                    </el-timeline>
                </div>

                <!-- 分析总结 -->
                <div v-if="analysisResult.analysis_summary" class="analysis-summary">
                    <h3>分析总结</h3>
                    <p>{{ analysisResult.analysis_summary }}</p>
                </div>
            </div>
        </el-card>

        <!-- 报告下载 -->
        <el-card v-if="generationResult && generationResult.download_url" class="download-card">
            <template #header>
                <div class="card-header">
                    <span class="card-title">报告已生成</span>
                </div>
            </template>
            <div class="download-info">
                <el-alert type="success" :closable="false" show-icon>
                    <template #title>
                        报告生成成功！
                    </template>
                </el-alert>
                <div class="download-actions">
                    <el-button type="primary" @click="downloadReport(generationResult.download_url)">
                        下载报告
                    </el-button>
                    <el-button @click="viewInBrowser(generationResult.download_url)">
                        在浏览器中查看
                    </el-button>
                    <el-button type="info" @click="saveToDatabase">
                        保存到数据库
                    </el-button>
                </div>
                <div class="file-path">
                    <span class="label">文件路径：</span>
                    <span class="value">{{ generationResult.download_url }}</span>
                </div>
            </div>
        </el-card>
    </div>
</template>

<script setup>
import { ref, reactive, getCurrentInstance } from 'vue'
import { useRouter } from 'vue-router'

const context = getCurrentInstance()?.appContext.config.globalProperties
const router = useRouter()

// 返回
const goBack = () => {
    router.push('/index/jiankangbaogaoList')
}

// 表单数据
const form = reactive({
    patient_id: '',
    timeframe: 'all',
    language: 'zh-CN'
})

// 表单验证规则
const rules = {
    patient_id: [
        { required: true, message: '请选择患者', trigger: 'change' }
    ]
}

// 响应式数据
const reportFormRef = ref(null)
const patientLoading = ref(false)
const patientOptions = ref([])
const selectedPatient = ref(null)
const latestHealthDate = ref('')
const activeCollapse = ref([])
const generating = ref(false)
const analyzing = ref(false)
const analysisResult = ref(null)
const generationResult = ref(null)

// 搜索患者
const searchPatients = async (query) => {
    if (!query.trim()) {
        patientOptions.value = []
        return
    }

    // 检查是否已登录
    const token = context?.$toolUtil.storageGet('frontToken')
    if (!token) {
        context.$message.warning('请先登录后再搜索患者')
        patientOptions.value = []
        return
    }

    patientLoading.value = true
    try {
        const response = await context?.$http.post('jiankangshuju/search_patients', {
            searchField: 'xingming',
            searchValue: query,
            page: 1,
            limit: 20
        })

        if (response.data.code === 0) {
            patientOptions.value = (response.data.data.list || []).map(item => ({
                ...item,
                yonghuzhanghao: item.huanzhe,
                yonghuxingming: item.xingming
            }))
            if (response.data.data.list?.length === 0) {
                context.$message.warning('未找到匹配的患者，请尝试其他搜索词')
            }
        } else {
            patientOptions.value = []
            context.$message.error(response.data.msg || '搜索患者失败')
        }
    } catch (error) {
        console.error('搜索患者失败:', error)
        context.$message.error('搜索患者失败')
        patientOptions.value = []
    } finally {
        patientLoading.value = false
    }
}

// 患者选择变化
const handlePatientChange = async (patientId) => {
    if (!patientId) {
        selectedPatient.value = null
        return
    }

    // 从患者选项中找到对应的患者信息
    const patient = patientOptions.value.find(p => p.huanzhe === patientId || p.yonghuzhanghao === patientId)
    if (patient) {
        selectedPatient.value = {
            yonghuxingming: patient.xingming,
            xingbie: patient.xingbie,
            nianling: patient.nianling,
            shengao: patient.shengao,
            tizhong: patient.tizhong,
            yonghuzhanghao: patient.huanzhe
        }
    }
    await fetchLatestHealthData(patientId)
}

// 获取最新健康数据
const fetchLatestHealthData = async (patientId) => {
    try {
        const response = await context?.$http.post('jiankangshuju/list', {
            page: 1,
            limit: 1,
            sort: 'addtime',
            order: 'desc',
            huanzhe: patientId
        })

        if (response.data.code === 0 && response.data.data.list?.length > 0) {
            const latestData = response.data.data.list[0]
            latestHealthDate.value = latestData.addtime || '未知时间'
            if (selectedPatient.value && latestData) {
                selectedPatient.value.shengao = latestData.shengao || selectedPatient.value.shengao
                selectedPatient.value.tizhong = latestData.tizhong || selectedPatient.value.tizhong
            }
        } else {
            latestHealthDate.value = '无健康数据'
        }
    } catch (error) {
        console.error('获取健康数据失败:', error)
        latestHealthDate.value = '获取失败'
    }
}

// 生成报告
const generateReport = async () => {
    if (!form.patient_id) {
        context.$message.warning('请先选择患者')
        return
    }

    generating.value = true
    analysisResult.value = null

    try {
        const response = await context?.$http.post('smartreport/generate', {
            patient_id: form.patient_id,
            timeframe: form.timeframe,
            format: form.format || 'word',
            language: form.language
        })

        if (response.data.code === 0) {
            generationResult.value = response.data.data
            analysisResult.value = generationResult.value.analysis_result
            context.$message.success('报告生成成功!')
        } else {
            context.$message.error(response.data.msg || '生成失败')
        }
    } catch (error) {
        console.error('生成报告失败:', error)
        context.$message.error('生成报告失败: ' + (error.message || '未知错误'))
        generating.value = false
    }
}

// 仅分析数据
const analyzeOnly = async () => {
    if (!form.patient_id) {
        context.$message.warning('请先选择患者')
        return
    }

    analyzing.value = true
    analysisResult.value = null

    try {
        const response = await context?.$http.post('smartreport/analyze', {
            patient_id: form.patient_id,
            timeframe: form.timeframe
        })

        if (response.data.code === 0) {
            analysisResult.value = response.data.data
            context.$message.success('数据分析完成')
        } else {
            context.$message.error(response.data.msg || '分析失败')
        }
    } catch (error) {
        console.error('数据分析失败:', error)
        context.$message.error('数据分析失败')
    } finally {
        analyzing.value = false
    }
}

// 下载报告
const downloadReport = (filepath) => {
    if (!filepath) {
        context.$message.error('无效的文件路径')
        return
    }

    let arr = filepath.replace(new RegExp('file/', "g"), "")
    const downloadUrl = `${context?.$config.url}file/download?fileName=${encodeURIComponent(arr)}`
    window.open(downloadUrl, '_blank')
}

// 在浏览器中查看
const viewInBrowser = (filepath) => {
    if (!filepath) {
        context.$message.error('无效的文件路径')
        return
    }

    const viewUrl = `${context?.$config.url}${filepath}`
    window.open(viewUrl, '_blank')
}

// 保存到数据库
const saveToDatabase = async () => {
    if (!generationResult.value?.report_record_id) {
        context.$message.warning('报告记录已自动保存到系统')
        return
    }

    context.$message.success('报告已保存到系统')
}

// 继续生成
const generateAnother = () => {
    form.patient_id = ''
    selectedPatient.value = null
    analysisResult.value = null
    generationResult.value = null
    latestHealthDate.value = ''
    patientOptions.value = []
}

// 风险等级相关函数
const getRiskTagType = (level) => {
    if (!level) return 'info'
    const levelStr = String(level).toLowerCase()
    if (levelStr.includes('高') || levelStr.includes('high')) return 'danger'
    if (levelStr.includes('中') || levelStr.includes('medium')) return 'warning'
    if (levelStr.includes('低') || levelStr.includes('low')) return 'success'
    return 'info'
}

const getRiskPercentage = (level) => {
    if (!level) return 0
    const levelStr = String(level).toLowerCase()
    if (levelStr.includes('高') || levelStr.includes('high')) return 80
    if (levelStr.includes('中') || levelStr.includes('medium')) return 55
    if (levelStr.includes('低') || levelStr.includes('low')) return 25
    return 0
}

const getRiskColor = (level) => {
    if (!level) return '#909399'
    const levelStr = String(level).toLowerCase()
    if (levelStr.includes('高') || levelStr.includes('high')) return '#F56C6C'
    if (levelStr.includes('中') || levelStr.includes('medium')) return '#E6A23C'
    if (levelStr.includes('低') || levelStr.includes('low')) return '#67C23A'
    return '#909399'
}

const getRiskClass = (level) => {
    if (!level) return ''
    const levelStr = String(level).toLowerCase()
    if (levelStr.includes('高') || levelStr.includes('high')) return 'risk-high'
    if (levelStr.includes('中') || levelStr.includes('medium')) return 'risk-medium'
    if (levelStr.includes('低') || levelStr.includes('low')) return 'risk-low'
    return ''
}
</script>

<style scoped>
.smart-report-container {
    padding: 20px;
}

.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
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

.main-card {
    margin-bottom: 20px;
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.card-title {
    font-size: 18px;
    font-weight: bold;
}

.smart-form {
    margin-top: 20px;
}

.form-item-large {
    margin-bottom: 20px;
}

.full-width {
    width: 100%;
}

.patient-option {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 5px 0;
}

.patient-name {
    font-weight: bold;
    min-width: 80px;
}

.patient-info {
    color: #999;
    font-size: 12px;
    margin-left: 10px;
}

.patient-details {
    margin-top: 15px;
    padding: 15px;
    background: #f5f7fa;
    border-radius: 4px;
}

.form-actions {
    margin-top: 30px;
    text-align: center;
}

.preview-card {
    margin-top: 20px;
}

.risk-overview {
    margin-bottom: 30px;
}

.risk-level-display {
    display: flex;
    align-items: center;
    gap: 20px;
    margin: 20px 0;
}

.risk-progress {
    flex: 1;
}

.risk-text {
    min-width: 200px;
}

.risk-label {
    font-weight: bold;
}

.risk-value {
    font-size: 18px;
    font-weight: bold;
}

.risk-high {
    color: #F56C6C;
}

.risk-medium {
    color: #E6A23C;
}

.risk-low {
    color: #67C23A;
}

.risk-count {
    color: #666;
    margin-left: 10px;
}

.risk-items {
    margin-top: 15px;
}

.risk-tag {
    margin-right: 10px;
    margin-bottom: 10px;
}

.health-metrics {
    margin: 30px 0;
}

.metric-card {
    text-align: center;
    padding: 20px;
    background: #f5f7fa;
    border-radius: 8px;
}

.metric-title {
    font-size: 14px;
    color: #666;
    margin-bottom: 10px;
}

.metric-value {
    font-size: 28px;
    font-weight: bold;
    color: #333;
}

.metric-category {
    font-size: 12px;
    color: #999;
    margin-top: 5px;
}

.recommendations {
    margin-top: 30px;
}

.analysis-summary {
    margin-top: 30px;
    padding: 20px;
    background: #f0f9eb;
    border-radius: 8px;
}

.analysis-summary h3 {
    margin-bottom: 10px;
}

.analysis-summary p {
    line-height: 1.8;
    color: #333;
}

.download-card {
    margin-top: 20px;
}

.download-info {
    padding: 20px 0;
}

.download-actions {
    margin: 20px 0;
    display: flex;
    gap: 10px;
}

.file-path {
    margin-top: 15px;
    padding: 10px;
    background: #f5f7fa;
    border-radius: 4px;
    font-size: 14px;
}

.file-path .label {
    font-weight: bold;
    color: #666;
}

.file-path .value {
    color: #333;
    word-break: break-all;
}
</style>
