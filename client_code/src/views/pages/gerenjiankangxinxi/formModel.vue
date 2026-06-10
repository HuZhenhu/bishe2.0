<template>
	<div class="detail-page">
        <div class="breadcrumb-wrapper">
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

        <!-- 详情卡片 -->
		<div class="detail-card">
            <!-- 头部信息 -->
            <div class="card-header">
                <div class="patient-info">
                    <div class="avatar">
                        <i class="el-icon-user-solid"></i>
                    </div>
                    <div class="info">
                        <h2 class="patient-name">{{detail.yonghuxingming || '未填写'}}</h2>
                        <p class="patient-meta">
                            <span v-if="detail.xingbie">{{detail.xingbie}}</span>
                            <span v-if="detail.nianling">{{detail.nianling}}岁</span>
                            <span v-if="detail.yonghuzhanghao" class="patient-id">账号: {{detail.yonghuzhanghao}}</span>
                        </p>
                    </div>
                </div>
                <div class="record-time">
                    <i class="el-icon-time"></i>
                    <span>{{detail.jilushijian || detail.addtime}}</span>
                </div>
            </div>

            <!-- 核心指标卡片 -->
            <div class="key-indicators">
                <div class="indicator-box bp" :class="getBpClass()">
                    <div class="indicator-icon">血压</div>
                    <div class="indicator-content">
                        <div class="indicator-value">
                            <span v-if="detail.xueya">{{detail.xueya}}</span>
                            <span v-else class="no-data">--</span>
                        </div>
                        <div class="indicator-unit">mmHg</div>
                    </div>
                    <div class="indicator-status" v-if="detail.xueya">
                        {{getBpStatus()}}
                    </div>
                </div>

                <div class="indicator-box bs" :class="getBsClass()">
                    <div class="indicator-icon">血糖</div>
                    <div class="indicator-content">
                        <div class="indicator-value">
                            <span v-if="detail.xuetang">{{detail.xuetang}}</span>
                            <span v-else class="no-data">--</span>
                        </div>
                        <div class="indicator-unit">mmol/L</div>
                    </div>
                    <div class="indicator-status" v-if="detail.xuetang">
                        {{getBsStatus()}}
                    </div>
                </div>

                <div class="indicator-box weight" :class="getWeightClass()">
                    <div class="indicator-icon">体重</div>
                    <div class="indicator-content">
                        <div class="indicator-value">
                            <span v-if="detail.tizhong">{{detail.tizhong}}</span>
                            <span v-else class="no-data">--</span>
                        </div>
                        <div class="indicator-unit">kg</div>
                    </div>
                </div>

                <div class="indicator-box hr" :class="getHrClass()">
                    <div class="indicator-icon">心率</div>
                    <div class="indicator-content">
                        <div class="indicator-value">
                            <span v-if="detail.xinlv">{{detail.xinlv}}</span>
                            <span v-else class="no-data">--</span>
                        </div>
                        <div class="indicator-unit">次/分</div>
                    </div>
                    <div class="indicator-status" v-if="detail.xinlv">
                        {{getHrStatus()}}
                    </div>
                </div>

                <div class="indicator-box pulse" :class="getPulseClass()">
                    <div class="indicator-icon">脉搏</div>
                    <div class="indicator-content">
                        <div class="indicator-value">
                            <span v-if="detail.maibo">{{detail.maibo}}</span>
                            <span v-else class="no-data">--</span>
                        </div>
                        <div class="indicator-unit">次/分</div>
                    </div>
                    <div class="indicator-status" v-if="detail.maibo">
                        {{getPulseStatus()}}
                    </div>
                </div>
            </div>

            <!-- 基本信息 -->
            <div class="info-section">
                <h3 class="section-title"><i class="el-icon-document"></i> 基本信息</h3>
                <div class="info-grid">
                    <div class="info-item">
                        <span class="info-label">用户账号</span>
                        <span class="info-value">{{detail.yonghuzhanghao || '--'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">用户姓名</span>
                        <span class="info-value">{{detail.yonghuxingming || '--'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">性别</span>
                        <span class="info-value">{{detail.xingbie || '--'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">年龄</span>
                        <span class="info-value">{{detail.nianling ? detail.nianling + ' 岁' : '--'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">记录时间</span>
                        <span class="info-value">{{detail.jilushijian || '--'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">血脂</span>
                        <span class="info-value">{{detail.xuezhi || '--'}}</span>
                    </div>
                </div>
            </div>

            <!-- 生活数据 -->
            <div class="info-section">
                <h3 class="section-title"><i class="el-icon-coffee-cup"></i> 运动与睡眠</h3>
                <div class="info-grid">
                    <div class="info-item">
                        <span class="info-label">步数</span>
                        <span class="info-value">{{detail.bushu ? detail.bushu + ' 步' : '--'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">睡眠时长</span>
                        <span class="info-value">{{detail.shuimianshizhang ? detail.shuimianshizhang + ' 小时/天' : '--'}}</span>
                    </div>
                </div>
            </div>

            <!-- 发布信息 -->
            <div class="info-section">
                <h3 class="section-title"><i class="el-icon-warning-outline"></i> 发布信息</h3>
                <div class="info-grid">
                    <div class="info-item">
                        <span class="info-label">上传账号</span>
                        <span class="info-value">{{detail.zhanghao || '管理员'}}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">发布人姓名</span>
                        <span class="info-value">{{detail.xingming || '--'}}</span>
                    </div>
                </div>
            </div>

            <!-- 操作按钮 -->
            <div class="btn_view" v-if="centerType">
                <el-button class="edit_btn" v-if="btnAuth('gerenjiankangxinxi','修改')" type="primary" @click="editClick">
                    <i class="el-icon-edit"></i> 修改
                </el-button>
                <el-button class="del_btn" v-if="btnAuth('gerenjiankangxinxi','删除')" type="danger" @click="delClick">
                    <i class="el-icon-delete"></i> 删除
                </el-button>
            </div>
		</div>
	</div>
</template>
<script setup>
	import axios from 'axios'
	import { ref, getCurrentInstance, onMounted, computed } from 'vue';
	import { useRoute, useRouter } from 'vue-router';
	import { useStore } from 'vuex';
	const store = useStore()
	const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const route = useRoute()
	const router = useRouter()
	const tableName = 'gerenjiankangxinxi'
	const formName = '个人健康信息'
	const breadList = ref([{ name: formName }])
	const btnAuth = (e,a)=>{
		if(centerType.value){
			return context?.$toolUtil.isBackAuth(e,a)
		}else{
			return context?.$toolUtil.isAuth(e,a)
		}
	}
	const backClick = () =>{ router.go(-1) }
	const detail = ref({})
	const getDetail = () => {
		const id = route.query.id
		if (!id || id === 'undefined') {
			context?.$message.error('无效的记录ID')
			return
		}
		context?.$http({
			url: `${tableName}/detail/${id}`,
			method: 'get'
		}).then(res => {
			if (res.data.code === 0 && res.data.data) {
				detail.value = res.data.data
			} else {
				context?.$message.error('未找到该记录')
			}
		}).catch(err => {
			console.error('获取详情数据失败:', err)
		})
	}
	const centerType = ref(false)
	const init = () => {
		if(route.query.centerType){ centerType.value = true }
		getDetail()
	}
	const editClick = () => { router.push(`/index/${tableName}Add?id=${detail.value.id}&&type=edit`) }
	const delClick = () => {
		ElMessageBox.confirm(`是否删除此${formName}？`, '提示', {
			confirmButtonText: '是', cancelButtonText: '否', type: 'warning',
		}).then(()=>{
			context?.$http({ url: `${tableName}/delete`, method: 'post', data: [detail.value.id] }).then(res=>{
				context?.$toolUtil.message('删除成功','success',()=>{ router.go(-1) })
			})
		}).catch(_ => {})
	}
	onMounted(()=>{ init() })

    // 状态判断方法
    const getBpClass = () => {
        if (!detail.value.xueya) return 'normal'
        const parts = detail.value.xueya.split('/')
        if (parts.length !== 2) return 'normal'
        const sys = parseFloat(parts[0])
        const dia = parseFloat(parts[1])
        if (sys >= 140 || dia >= 90) return 'warning'
        if (sys < 90 || dia < 60) return 'low'
        return 'normal'
    }
    const getBpStatus = () => {
        if (!detail.value.xueya) return ''
        const parts = detail.value.xueya.split('/')
        if (parts.length !== 2) return ''
        const sys = parseFloat(parts[0])
        const dia = parseFloat(parts[1])
        if (sys >= 140 || dia >= 90) return '偏高'
        if (sys < 90 || dia < 60) return '偏低'
        return '正常'
    }
    const getBsClass = () => {
        if (!detail.value.xuetang) return 'normal'
        const bs = parseFloat(detail.value.xuetang)
        if (bs >= 7.0) return 'warning'
        if (bs < 3.9) return 'low'
        return 'normal'
    }
    const getBsStatus = () => {
        if (!detail.value.xuetang) return ''
        const bs = parseFloat(detail.value.xuetang)
        if (bs >= 7.0) return '偏高'
        if (bs < 3.9) return '偏低'
        return '正常'
    }
    const getWeightClass = () => 'normal'
    const getHrClass = () => {
        if (!detail.value.xinlv) return 'normal'
        const hr = parseInt(detail.value.xinlv)
        if (hr > 100) return 'warning'
        if (hr < 60) return 'low'
        return 'normal'
    }
    const getHrStatus = () => {
        if (!detail.value.xinlv) return ''
        const hr = parseInt(detail.value.xinlv)
        if (hr > 100) return '过快'
        if (hr < 60) return '过缓'
        return '正常'
    }
    const getPulseClass = () => {
        if (!detail.value.maibo) return 'normal'
        const p = parseInt(detail.value.maibo)
        if (p > 100) return 'warning'
        if (p < 60) return 'low'
        return 'normal'
    }
    const getPulseStatus = () => {
        if (!detail.value.maibo) return ''
        const p = parseInt(detail.value.maibo)
        if (p > 100) return '偏快'
        if (p < 60) return '偏慢'
        return '正常'
    }
</script>
<style lang="scss" scoped>
.detail-page {
    padding: 20px;
    background: linear-gradient(135deg, #f5f7fa 0%, #e4e8eb 100%);
    min-height: 100vh;
}
.breadcrumb-wrapper {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}
.detail-card {
    background: #fff;
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08);
    max-width: 1400px;
    margin: 0 auto;
    box-sizing: border-box;
    width: 100%;
}

/* 头部 */
.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 24px;
    border-bottom: 1px solid #f0f0f0;
    margin-bottom: 24px;
}
.patient-info {
    display: flex;
    align-items: center;
    gap: 16px;
}
.avatar {
    width: 64px;
    height: 64px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    i { font-size: 32px; color: #fff; }
}
.patient-name {
    margin: 0 0 4px;
    font-size: 24px;
    color: #333;
}
.patient-meta {
    margin: 0;
    display: flex;
    gap: 12px;
    color: #666;
    font-size: 14px;
}
.patient-id { color: #999; }
.record-time {
    display: flex;
    align-items: center;
    gap: 6px;
    color: #999;
    font-size: 14px;
}

/* 指标卡片 */
.key-indicators {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 16px;
    margin-bottom: 30px;
}
.indicator-box {
    border-radius: 16px;
    padding: 20px 16px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    transition: all 0.3s;
    background: #fff;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}
.indicator-box:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 30px rgba(0,0,0,0.12);
}
.indicator-icon {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    font-weight: 600;
    color: #fff;
    margin-bottom: 12px;
}
.bp .indicator-icon { background: linear-gradient(135deg, #DC2626, #EF4444); }
.bs .indicator-icon { background: linear-gradient(135deg, #8B5CF6, #A78BFA); }
.weight .indicator-icon { background: linear-gradient(135deg, #10B981, #34D399); }
.hr .indicator-icon { background: linear-gradient(135deg, #F59E0B, #FBBF24); }
.pulse .indicator-icon { background: linear-gradient(135deg, #EC4899, #F472B6); }
.indicator-label { display: none; }
.indicator-content { display: block; text-align: center; }
.indicator-value { font-size: 24px; font-weight: 700; color: #333; }
.indicator-unit { font-size: 12px; color: #999; margin-top: 4px; }
.indicator-status {
    margin-top: 8px;
    font-size: 12px;
    padding: 2px 10px;
    border-radius: 20px;
    display: inline-block;
}
.normal .indicator-status { background: #d9f7be; color: #52c41a; }
.warning .indicator-status { background: #fff1b8; color: #faad14; }
.low .indicator-status { background: #bae7ff; color: #1890ff; }

/* 信息区块 */
.info-section {
    margin-bottom: 24px;
    padding: 20px;
    background: #fafafa;
    border-radius: 12px;
}
.section-title {
    margin: 0 0 16px;
    font-size: 16px;
    color: #333;
    display: flex;
    align-items: center;
    gap: 8px;
    i { color: #667eea; }
}
.info-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
}
.info-item {
    display: flex;
    flex-direction: column;
    gap: 4px;
}
.info-item.full-width { grid-column: span 3; }
.info-label { font-size: 13px; color: #999; }
.info-value { font-size: 15px; color: #333; font-weight: 500; }

/* 按钮 */
.btn_view {
    display: flex;
    justify-content: center;
    gap: 16px;
    padding-top: 20px;
    border-top: 1px solid #f0f0f0;
    margin-top: 20px;
}
.edit_btn {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}
.edit_btn:hover { opacity: 0.9; }
.del_btn { background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%); border: none; color: #fff; }
.del_btn:hover { opacity: 0.9; }

@media (max-width: 1200px) { .key-indicators { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 992px) {
    .key-indicators { grid-template-columns: repeat(2, 1fr); }
    .info-grid { grid-template-columns: repeat(2, 1fr); }
    .info-item.full-width { grid-column: span 2; }
    .card-header { flex-direction: column; align-items: flex-start; gap: 16px; }
    .record-time { align-self: flex-start; }
}
@media (max-width: 768px) {
    .detail-page { padding: 12px; }
    .detail-card { padding: 16px; border-radius: 12px; }
    .card-header { padding-bottom: 16px; margin-bottom: 16px; }
    .patient-name { font-size: 20px; }
    .avatar { width: 52px; height: 52px; i { font-size: 26px; } }
    .key-indicators { grid-template-columns: repeat(2, 1fr); gap: 12px; margin-bottom: 20px; }
    .indicator-box { padding: 14px 12px; }
    .indicator-icon { width: 40px; height: 40px; font-size: 18px; margin-bottom: 8px; }
    .indicator-value { font-size: 22px; }
    .info-grid { grid-template-columns: 1fr; gap: 12px; }
    .info-item.full-width { grid-column: span 1; }
    .info-section { padding: 14px; }
    .section-title { font-size: 14px; }
    .breadcrumb-wrapper { flex-direction: column; align-items: flex-start; gap: 10px; }
    .btn_view { flex-direction: column; }
    .edit_btn, .del_btn { width: 100%; }
}
@media (max-width: 480px) {
    .key-indicators { grid-template-columns: 1fr; }
    .patient-meta { flex-direction: column; gap: 4px; }
}
</style>
