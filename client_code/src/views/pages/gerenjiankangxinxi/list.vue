<template>
    <div class="list-page">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb" v-for="(item,index) in breadList" :key="index">{{item.name}}</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
        </div>

        <!-- 顶部卡片区域 -->
        <div class="top-row" v-if="!isDoctor">
            <!-- 健康报告卡片 -->
            <div class="report-card" v-loading="reportLoading">
                <div class="report-header">
                    <div class="header-left">
                        <i class="el-icon-data-analysis header-icon"></i>
                        <h3 class="report-title">近30天健康分析</h3>
                    </div>
                    <div class="report-period">
                        <i class="el-icon-calendar"></i>
                        <span v-if="healthReport.date_range">{{ healthReport.date_range.start }} 至 {{ healthReport.date_range.end }}</span>
                        <span v-else>最近30天</span>
                    </div>
                </div>
                <div class="report-content" v-if="healthReport.summary || healthReport.suggestions">
                    <!-- 整体评估 -->
                    <div class="overall-section" v-if="healthReport.overall">
                        <div class="overall-header">
                            <div class="overall-score" :class="'score-' + healthReport.overall.level">
                                <span class="score-num">{{ healthReport.overall.score }}</span>
                                <span class="score-text">健康评分</span>
                            </div>
                            <div class="overall-info">
                                <div class="overall-level" :class="'level-' + healthReport.overall.level">
                                    {{ healthReport.overall.desc }}
                                </div>
                                <p class="overall-summary">{{ healthReport.summary || '暂无健康数据' }}</p>
                            </div>
                        </div>
                    </div>

                    <!-- 健康建议 -->
                    <div class="suggestions-section" v-if="healthReport.suggestions && healthReport.suggestions.length > 0">
                        <div class="section-title">
                            <i class="el-icon-light-rain"></i>
                            <span>健康建议</span>
                        </div>
                        <ul class="suggestions-list">
                            <li v-for="(item, index) in healthReport.suggestions" :key="index" v-html="item"></li>
                        </ul>
                    </div>
                </div>
                <div class="report-empty" v-else>
                    <i class="el-icon-folder-opened"></i>
                    <p>暂无健康报告数据</p>
                </div>
            </div>

            <!-- 搜索卡片 -->
            <div class="search-card">
                <div class="search-header">
                    <i class="el-icon-search"></i>
                    <span>数据筛选</span>
                </div>
                <div class="search-form">
                    <div class="search-item">
                        <label>记录时间</label>
                        <el-date-picker
                            v-model="searchTime"
                            type="daterange"
                            range-separator="至"
                            start-placeholder="开始日期"
                            end-placeholder="结束日期"
                            format="YYYY-MM-DD"
                            value-format="YYYY-MM-DD"
                            class="date-picker"
                            @change="handleSearch"
                        />
                    </div>
                    <div class="search-actions">
                        <el-button class="search-btn" @click="handleSearch">
                            <i class="el-icon-search"></i> 搜索
                        </el-button>
                        <el-button class="reset-btn" @click="handleReset">
                            <i class="el-icon-refresh"></i> 重置
                        </el-button>
                    </div>
                </div>
            </div>
        </div>

        <!-- 医生视图：仅搜索卡片 -->
        <div class="top-row doctor-view" v-else>
            <div class="search-card">
                <div class="search-header">
                    <i class="el-icon-search"></i>
                    <span>数据筛选</span>
                </div>
                <div class="search-form">
                    <div class="search-row">
                        <div class="search-item">
                            <label>患者姓名</label>
                            <el-input
                                v-model="searchQuery.yonghuxingming"
                                placeholder="请输入患者姓名"
                                clearable
                                class="search-inp"
                                @change="handleSearch"
                            />
                        </div>
                        <div class="search-item">
                            <label>记录时间</label>
                            <el-date-picker
                                v-model="searchTime"
                                type="daterange"
                                range-separator="至"
                                start-placeholder="开始日期"
                                end-placeholder="结束日期"
                                format="YYYY-MM-DD"
                                value-format="YYYY-MM-DD"
                                class="date-picker"
                                @change="handleSearch"
                            />
                        </div>
                    </div>
                    <div class="search-actions">
                        <el-button class="search-btn" @click="handleSearch">
                            <i class="el-icon-search"></i> 搜索
                        </el-button>
                        <el-button class="reset-btn" @click="handleReset">
                            <i class="el-icon-refresh"></i> 重置
                        </el-button>
                    </div>
                </div>
            </div>
        </div>

        <!-- 数据记录表格 -->
        <div class="table-card">
            <div class="table-header">
                <h3><i class="el-icon-tickets"></i> 健康数据记录</h3>
                <div class="table-actions">
                    <el-button class="refresh-btn" @click="searchClick" size="small">
                        <i class="el-icon-refresh"></i> 刷新数据
                    </el-button>
                    <el-button class="refresh-btn" @click="router.push('/index/gerenjiankangxinxiAdd')" size="small">
                        <i class="el-icon-plus"></i> 新增个人健康信息
                    </el-button>
                </div>
            </div>
            <div class="table_view">
                <el-table v-loading="listLoading" class="data_table" :data="list" border
                    :row-style="{'cursor':'pointer'}" @row-click="tableDetailClick" :stripe='true'>
                    <el-table-column label="序号" width="70" align="center">
                        <template #default="scope">{{ (listQuery.page-1)*listQuery.limit+scope.$index + 1}}</template>
                    </el-table-column>
                    <el-table-column label="患者账号" v-if="isDoctor" align="center">
                        <template #default="scope"><span class="account-cell">{{scope.row.huanzhe || scope.row.yonghuzhanghao || '-'}}</span></template>
                    </el-table-column>
                    <el-table-column label="患者姓名" v-if="isDoctor" align="center">
                        <template #default="scope"><span class="name-cell">{{scope.row.xingming || scope.row.yonghuxingming || '-'}}</span></template>
                    </el-table-column>
                    <el-table-column label="数据来源" align="center" width="110">
                        <template #default="scope">
                            <el-tag v-if="scope.row._source==='jiankangshuju'" type="primary" size="small">健康数据</el-tag>
                            <el-tag v-else type="success" size="small">个人健康信息</el-tag>
                        </template>
                    </el-table-column>
                    <el-table-column label="血压" align="center">
                        <template #default="scope">
                            <span class="bp-value" v-if="scope.row._xueya">{{scope.row._xueya}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="血糖" align="center">
                        <template #default="scope">
                            <span class="bs-value" v-if="scope.row._xuetang">{{scope.row._xuetang}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="体重" align="center">
                        <template #default="scope">
                            <span v-if="scope.row._tizhong">{{scope.row._tizhong}}kg</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="心率" align="center">
                        <template #default="scope">
                            <span v-if="scope.row._xinlv">{{scope.row._xinlv}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="胆固醇" align="center">
                        <template #default="scope">
                            <span v-if="scope.row._danguchun">{{scope.row._danguchun}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="记录时间" align="center">
                        <template #default="scope">
                            <span class="time-value">{{scope.row._time}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="操作" width="80" align="center">
                        <template #default="scope">
                            <el-button type="text" size="small" class="view-btn" @click.stop="viewDetailClick(scope.row)">查看详情</el-button>
                        </template>
                    </el-table-column>
                </el-table>
            </div>
        </div>
    </div>

    <el-dialog v-model="preViewVisible" :title="'查看大图'" width="40%" destroy-on-close>
        <div style="text-align:center">
            <img :src="preViewUrl" style="max-width: 100%;" alt="">
        </div>
    </el-dialog>
</template>

<script setup>
    import { ref, getCurrentInstance, nextTick, computed, inject } from 'vue';
    const moment = window.moment
    import { useRoute, useRouter } from 'vue-router';
    import { useStore } from 'vuex';
    const store = useStore()
    const user = computed(()=>store.getters['user/session'])
    const context = getCurrentInstance()?.appContext.config.globalProperties;
    const router = useRouter()
    const route = useRoute()
    const baseUrl = ref(context.$config.url)
    const tableName = 'jiankangshuju'
    const formName = '个人健康信息'
    const breadList = ref([{ name: formName }])
    const list = ref([])
    const listQuery = ref({ page: 1, limit: 20 })
    const total = ref(0)
    const listLoading = ref(false)
    const reportLoading = ref(false)
    const centerType = ref(false)
    const isDoctor = computed(()=>localStorage.getItem('frontRole') === 'yisheng' || localStorage.getItem('frontRole') === '医生')
    const searchTime = ref([])
    const searchQuery = ref({})
    const backClick = () => {
        router.push(`/index/${context?.$toolUtil.storageGet('frontSessionTable')}Center`)
    }
    const searchClick = async() => {
        getList()
        getHealthReport()
    }
    const layouts = ref(["total","prev","pager","next","sizes"])
    const sizeChange = (size) => {
        listQuery.value.limit = size
        getList()
    }
    const currentChange = (page) => {
        listQuery.value.page = page
        getList()
    }
    const healthReport = ref({})
    const getHealthReport = () => {
        reportLoading.value = true
        let params = {}
        if (searchTime.value && searchTime.value.length === 2) {
            params.addtime = searchTime.value[0] + ',' + searchTime.value[1]
        }
        context?.$http({
            url: 'health_report/patient',
            method: 'get',
            params: params
        }).then(res => {
            reportLoading.value = false
            if (res.data.code === 0) {
                healthReport.value = res.data.data || {}
            }
        }).catch(() => {
            reportLoading.value = false
        })
    }
    const getList = () => {
        listLoading.value = true
        let params = JSON.parse(JSON.stringify(listQuery.value))
        params['sort'] = 'addtime'
        params['order'] = 'desc'
        params['limit'] = 1000
        if (searchTime.value && searchTime.value.length === 2) {
            params.addtime = searchTime.value[0] + ',' + searchTime.value[1]
        }
        if (isDoctor.value && searchQuery.value.yonghuxingming) {
            params.yonghuxingming = '%' + searchQuery.value.yonghuxingming + '%'
        }
        // 同时请求健康数据和个人健康信息两个表
        const p1 = context?.$http({
            url: 'jiankangshuju/list',
            method: 'get',
            params: params
        }).then(res => {
            let rows = res.data.data.list || []
            // 归一化字段：把jiankangshuju的字段映射到统一格式
            return rows.map(r => ({
                ...r,
                _source: 'jiankangshuju',
                _sourceName: '健康数据',
                _id: r.huanzhe || r.id,
                _xueya: (r.xueyashousuoya && r.xueyashuzhangya) ? r.xueyashousuoya + '/' + r.xueyashuzhangya : '',
                _xuetang: r.xuetangzhi || '',
                _xinlv: r.xinlv || '',
                _tizhong: r.tizhong || '',
                _danguchun: r.danguchun || '',
                _xingming: r.xingming || '',
                _time: r.addtime || ''
            }))
        }).catch(() => [])

        const p2 = context?.$http({
            url: 'gerenjiankangxinxi/list',
            method: 'get',
            params: params
        }).then(res => {
            let rows = res.data.data.list || []
            // 归一化字段：把gerenjiankangxinxi的字段映射到统一格式
            return rows.map(r => ({
                ...r,
                _source: 'gerenjiankangxinxi',
                _sourceName: '个人健康信息',
                _id: r.id,
                _xueya: r.xueya || '',
                _xuetang: r.xuetang || '',
                _xinlv: r.xinlv || '',
                _tizhong: r.tizhong || '',
                _danguchun: '',
                _xingming: r.yonghuxingming || r.xingming || '',
                _time: r.jilushijian || r.addtime || ''
            }))
        }).catch(() => [])

        Promise.all([p1, p2]).then(([list1, list2]) => {
            // 合并两个表的数据，按时间倒序
            let allData = [...list1, ...list2]
            allData.sort((a, b) => {
                let t1 = a._time || ''
                let t2 = b._time || ''
                return t2 > t1 ? 1 : t2 < t1 ? -1 : 0
            })
            listLoading.value = false
            list.value = allData
            total.value = allData.length
        }).catch(() => {
            listLoading.value = false
        })
    }
    const handleSearch = () => {
        listQuery.value.page = 1
        getList()
        getHealthReport()
    }
    const handleReset = () => {
        searchTime.value = []
        searchQuery.value = {}
        listQuery.value.page = 1
        getList()
        getHealthReport()
    }
    const tableDetailClick = (row) => {
        const source = row._source
        const id = row._id || row.id
        if (!id) {
            context?.$message.error('数据加载中，请稍后重试')
            return
        }
        if (isDoctor.value) {
            router.push(`/index/patientAnalysisDetail?patientId=${row.huanzhe || row.yonghuzhanghao}`)
        } else {
            router.push(`/index/${source}Detail?id=` + id + (centerType.value?'&&centerType=1':''))
        }
    }
    const viewDetailClick = (row) => {
        const source = row._source
        const id = row._id || row.id
        if (!id) {
            context?.$message.error('数据加载中，请稍后重试')
            return
        }
        if (isDoctor.value) {
            router.push(`/index/patientAnalysisDetail?patientId=${row.huanzhe || row.yonghuzhanghao}`)
        } else {
            router.push(`/index/${source}Detail?id=` + id)
        }
    }
    const preViewUrl = ref('')
    const preViewVisible = ref(false)
    const init = async() => {
        if(route.query.centerType) centerType.value = true
        if(context.$toolUtil.storageGet('frontToken') && !user.value.id) {
            await store.dispatch("user/getSession")
        }
        getList()
        getHealthReport()
    }
    init()
</script>
<style lang="scss" scoped>
.list-page {
    padding: 20px;
    background: #f5f7fa;
    min-height: 100vh;
    max-width: 1400px;
    margin: 0 auto;
    box-sizing: border-box;
}

/* 顶部卡片区域 */
.top-row {
    display: grid;
    grid-template-columns: 2fr 1fr;
    gap: 20px;
    margin-bottom: 20px;
    width: 100%;
    box-sizing: border-box;
    align-items: stretch;
}

/* 医生视图：单列布局 */
.top-row.doctor-view {
    grid-template-columns: 1fr;
}

/* 报告卡片 */
.report-card {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 50%, #3B82F6 100%);
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 10px 40px rgba(37, 99, 235, 0.3);
    color: #fff;
    box-sizing: border-box;
}

/* 搜索卡片 */
.search-card {
    background: #fff;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08);
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
}
.search-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
    font-size: 16px;
    font-weight: 600;
    color: #333;
    i { color: #2563EB; font-size: 20px; }
}
.search-form {
    display: flex;
    flex-direction: column;
    gap: 20px;
}
.search-row {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
}
.search-item {
    display: flex;
    flex-direction: column;
    gap: 8px;
    label {
        font-size: 14px;
        color: #666;
        font-weight: 500;
    }
    .date-picker {
        width: 100%;
    }
    .search-inp {
        width: 100%;
    }
}
.search-actions {
    display: flex;
    flex-direction: column;
    gap: 10px;
    margin-top: 10px;
    width: 100%;
}
.search-actions .search-btn,
.search-actions .reset-btn {
    width: 100%;
    height: 40px;
    border-radius: 8px;
    display: block;
    margin: 0;
}
.search-actions .search-btn {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 50%, #3B82F6 100%);
    border: none;
    color: #fff;
}
.search-actions .search-btn:hover {
    opacity: 0.9;
}
.search-actions .reset-btn {
    background: #f5f5f5;
    border: none;
    color: #666;
}
.search-actions .reset-btn:hover {
    background: #e8e8e8;
}
.report-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}
.header-left {
    display: flex;
    align-items: center;
    gap: 10px;
}
.header-icon {
    font-size: 28px;
}
.report-title {
    margin: 0;
    font-size: 22px;
    font-weight: 600;
}
.report-period {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 14px;
    opacity: 0.9;
}
.report-period i {
    font-size: 16px;
}

/* 健康分析文字 */
.summary-text {
    background: rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 16px;
}
.summary-text p {
    margin: 0;
    line-height: 1.8;
    font-size: 15px;
    color: #fff;
}

/* 健康建议 */
.suggestions-section {
    background: rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    padding: 20px;
}
.suggestions-header {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
    font-weight: 600;
    font-size: 15px;
    color: #fff;
    i { font-size: 18px; }
}
.suggestions-list {
    margin: 0;
    padding-left: 20px;
    list-style: none;
}
.suggestions-list li {
    line-height: 1.8;
    font-size: 14px;
    color: rgba(255, 255, 255, 0.9);
    padding: 4px 0;
    position: relative;
    padding-left: 16px;
}
.suggestions-list li::before {
    content: '•';
    position: absolute;
    left: 0;
    color: #2563EB;
    font-weight: bold;
}

/* 指标网格 */
.indicator-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 16px;
    margin-bottom: 20px;
}
.indicator-card {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 16px;
    padding: 16px;
    text-align: center;
    transition: transform 0.3s, box-shadow 0.3s;
    position: relative;
    overflow: hidden;
}
.indicator-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}
.indicator-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
}
.indicator-card.card-normal::before { background: linear-gradient(90deg, #2563EB, #3B82F6); }
.indicator-card.card-warning::before { background: linear-gradient(90deg, #faad14, #ffc53d); }
.indicator-card.card-low::before { background: linear-gradient(90deg, #1890ff, #69c0ff); }

.card-icon {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 12px;
    font-size: 24px;
}
.bp-icon { background: linear-gradient(135deg, #ff6b6b, #ee5a5a); color: #fff; }
.bs-icon { background: linear-gradient(135deg, #ffa502, #ffbe76); color: #fff; }
.weight-icon { background: linear-gradient(135deg, #70a1ff, #5352ed); color: #fff; }
.hr-icon { background: linear-gradient(135deg, #70a1ff, #5352ed); color: #fff; }
.chol-icon { background: linear-gradient(135deg, #a29bfe, #6c5ce7); color: #fff; }

.card-body { margin-bottom: 8px; }
.card-label { font-size: 14px; color: #666; margin-bottom: 4px; }
.card-value { font-size: 26px; font-weight: 700; color: #333; }
.card-unit { font-size: 12px; color: #999; }
.card-footer {
    display: flex;
    flex-direction: column;
    gap: 4px;
}
.status-tag {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 500;
}
.tag-normal { background: #dbeafe; color: #2563EB; }
.tag-warning { background: #fff1b8; color: #faad14; }
.tag-low { background: #bae7ff; color: #1890ff; }
.trend-text { font-size: 12px; color: #999; }

/* 整体评估区块 */
.overall-section {
    background: rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 16px;
}
.overall-header {
    display: flex;
    align-items: center;
    gap: 20px;
}
.overall-score {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.overall-score.score-excellent { background: linear-gradient(135deg, #2563EB, #3B82F6); }
.overall-score.score-good { background: linear-gradient(135deg, #1890ff, #69c0ff); }
.overall-score.score-caution { background: linear-gradient(135deg, #faad14, #ffc53d); }
.overall-score.score-warning { background: linear-gradient(135deg, #ff7a45, #ff4d4f); }
.overall-score.score-danger { background: linear-gradient(135deg, #ff4d4f, #cf1322); }
.overall-score.score-unknown { background: rgba(255, 255, 255, 0.3); }

.score-num {
    font-size: 32px;
    font-weight: 700;
    color: #fff;
    line-height: 1;
}
.score-text {
    font-size: 12px;
    color: rgba(255, 255, 255, 0.9);
}
.overall-info {
    flex: 1;
}
.overall-level {
    font-size: 16px;
    font-weight: 600;
    color: #fff;
    margin-bottom: 8px;
}
.overall-summary {
    margin: 0;
    font-size: 14px;
    color: rgba(255, 255, 255, 0.9);
    line-height: 1.6;
}

/* 健康建议区块 */
.suggestions-section {
    background: rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    padding: 16px;
}
.section-title {
    display: flex;
    align-items: center;
    gap: 8px;
    font-weight: 600;
    font-size: 15px;
    color: #fff;
    margin-bottom: 12px;
    i { font-size: 18px; }
}
.suggestions-list {
    margin: 0;
    padding: 0;
    list-style: none;
}
.suggestions-list li {
    line-height: 1.8;
    font-size: 14px;
    color: rgba(255, 255, 255, 0.95);
    padding: 8px 0 8px 20px;
    position: relative;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.suggestions-list li:last-child {
    border-bottom: none;
}
.suggestions-list li::before {
    content: '•';
    position: absolute;
    left: 0;
    color: #2563EB;
    font-weight: bold;
}

.report-empty {
    text-align: center;
    padding: 40px;
}
.report-empty i {
    font-size: 48px;
    opacity: 0.5;
    margin-bottom: 12px;
}
.report-empty p {
    margin: 0;
    opacity: 0.8;
}

/* 表格卡片 */
.table-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    width: 100%;
    box-sizing: border-box;
}
.table-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
}
.table-header h3 {
    margin: 0;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    color: #333;
}
.refresh-btn {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 50%, #3B82F6 100%);
    border: none;
    color: #fff;
}
.refresh-btn:hover {
    opacity: 0.9;
}
.data_table {
    border-radius: 8px;
    overflow: hidden;
}
.bp-value { color: #ff6b6b; font-weight: 600; }
.bs-value { color: #ffa502; font-weight: 600; }
.no-data { color: #ccc; }
.time-value { color: #666; font-size: 13px; }
.view-btn { color: #2563EB; }

/* 响应式 */
@media (max-width: 1200px) {
    .indicator-grid { grid-template-columns: repeat(3, 1fr); }
    .top-row { grid-template-columns: 1fr; }
    .search-card { order: -1; }
}
@media (max-width: 992px) {
    .indicator-grid { grid-template-columns: repeat(3, 1fr); }
    .report-header { flex-direction: column; align-items: flex-start; gap: 10px; }
    .table-header { flex-direction: column; align-items: flex-start; gap: 12px; }
    .breadcrumb-wrapper { flex-direction: column; align-items: flex-start; gap: 10px; }
}
@media (max-width: 768px) {
    .list-page { padding: 12px; }
    .top-row { grid-template-columns: 1fr; gap: 12px; }
    .report-card { padding: 16px; border-radius: 12px; }
    .report-title { font-size: 18px; }
    .overall-section { padding: 14px; }
    .overall-header { flex-direction: column; text-align: center; }
    .overall-score { width: 80px; height: 80px; }
    .score-num { font-size: 28px; }
    .overall-summary { font-size: 13px; }
    .suggestions-section { padding: 12px; }
    .section-title { font-size: 14px; }
    .suggestions-list li { font-size: 13px; }
    .table-card { padding: 14px; border-radius: 12px; }
    .table-header h3 { font-size: 14px; }
    .data_table { font-size: 13px; }
    .search-card { padding: 16px; }
}
@media (max-width: 576px) {
    .indicator-grid { grid-template-columns: 1fr; }
    .header-left { flex-direction: column; align-items: flex-start; gap: 4px; }
    .breadcrumb-wrapper { flex-direction: column; gap: 8px; }
    .report-empty { padding: 24px; }
}
</style>