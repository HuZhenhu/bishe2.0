<template>
	<div class="detail-page">
        <div class="page-header">
            <div class="header-left">
                <el-button class="back-btn" @click="backClick">
                    <el-icon><ArrowLeft /></el-icon>
                    返回列表
                </el-button>
            </div>
            <div class="header-right">
                <span class="page-title">随访计划详情</span>
            </div>
        </div>

        <div class="card-wrapper">
            <div class="main-card">
                <div class="card-header">
                    <div class="header-content">
                        <div class="icon-wrapper">
                            <el-icon><Calendar /></el-icon>
                        </div>
                        <div class="header-text">
                            <h1 class="report-title">{{detail.jihuapinci}}</h1>
                            <div class="report-meta">
                                <span class="meta-item">
                                    <el-icon><User /></el-icon>
                                    {{detail.yonghuxingming}}
                                </span>
                                <span class="meta-divider">•</span>
                                <span class="meta-item">
                                    <el-icon><Clock /></el-icon>
                                    {{detail.jihuashijian}}
                                </span>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="card-body">
                    <div class="info-section">
                        <h3 class="section-title">基本信息</h3>
                        <div class="big-info-grid">
                            <div class="big-info-row">
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper bp">
                                        <el-icon><User /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">用户账号</span>
                                        <span class="big-info-value">{{detail.yonghuzhanghao || '--'}}</span>
                                    </div>
                                </div>
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper bs">
                                        <el-icon><UserFilled /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">用户姓名</span>
                                        <span class="big-info-value">{{detail.yonghuxingming || '--'}}</span>
                                    </div>
                                </div>
                            </div>
                            <div class="big-info-row">
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper hr">
                                        <el-icon><Male v-if="detail.xingbie === '男'" /><Female v-else /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">性别</span>
                                        <span class="big-info-value">{{detail.xingbie || '--'}}</span>
                                    </div>
                                </div>
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper weight">
                                        <el-icon><Timer /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">年龄</span>
                                        <span class="big-info-value">{{detail.nianling || '--'}}</span>
                                    </div>
                                </div>
                            </div>
                            <div class="big-info-row">
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper chol">
                                        <el-icon><Connection /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">随访模式</span>
                                        <span class="big-info-value">{{detail.suifangmoshi || '--'}}</span>
                                    </div>
                                </div>
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper bp">
                                        <el-icon><Calendar /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">计划时间</span>
                                        <span class="big-info-value">{{detail.jihuashijian || '--'}}</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="divider"></div>

                    <div class="info-section">
                        <h3 class="section-title">发布信息</h3>
                        <div class="big-info-grid">
                            <div class="big-info-row">
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper purple">
                                        <el-icon><Office /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">上传账号或部门</span>
                                        <span class="big-info-value">{{detail.zhanghao || '--'}}</span>
                                    </div>
                                </div>
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper green">
                                        <el-icon><Avatar /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">发布人姓名</span>
                                        <span class="big-info-value">{{detail.xingming || '--'}}</span>
                                    </div>
                                </div>
                            </div>
                            <div class="big-info-row">
                                <div class="big-info-item">
                                    <div class="big-icon-wrapper orange">
                                        <el-icon><Clock /></el-icon>
                                    </div>
                                    <div class="big-info-content">
                                        <span class="big-info-label">发布时间</span>
                                        <span class="big-info-value">{{detail.fabushijian || '--'}}</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="divider"></div>

                    <div class="info-section">
                        <h3 class="section-title">随访内容</h3>
                        <div class="content-box">
                            <div class="content-text" v-html="detail.suifangneirong"></div>
                        </div>
                    </div>
                </div>

                <div class="card-footer" v-if="centerType">
                    <el-button class="action-btn edit" @click="editClick">
                        <el-icon><Edit /></el-icon>
                        编辑信息
                    </el-button>
                    <el-button class="action-btn delete" @click="delClick">
                        <el-icon><Delete /></el-icon>
                        删除记录
                    </el-button>
                </div>
            </div>
        </div>
	</div>
</template>

<script setup>
	import {
		ref,
		getCurrentInstance,
		onMounted,
		computed
	} from 'vue';
	import {
		useRoute,
		useRouter
	} from 'vue-router';
	import {
		useStore
	} from 'vuex';
    import {
        ArrowLeft, Calendar, User, Clock, UserFilled, Male, Female,
        Timer, Connection, Office, Avatar, Edit, Delete
    } from '@element-plus/icons-vue'
	const store = useStore()
	const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const route = useRoute()
	const router = useRouter()
	const tableName = 'suifangjihua'
	const formName = '随访计划'
	const breadList = ref([{ name: formName }])
	const btnAuth = (e,a)=>{
		if(centerType.value){
			return context?.$toolUtil.isBackAuth(e,a)
		}else{
			return context?.$toolUtil.isAuth(e,a)
		}
	}
	const backClick = () =>{
		router.go(-1)
	}
	const detail = ref({})
	const getDetail = () => {
		context?.$http({
			url: `${tableName}/detail/${route.query.id}`,
			method: 'get'
		}).then(res => {
			detail.value = res.data.data
		}).catch(err => {
			console.error('获取详情数据失败:', err)
		})
	}
	const centerType = ref(false)
	const init = () => {
		if(route.query.centerType){
			centerType.value = true
		}
		getDetail()
	}
	const editClick = () => {
		router.push(`/index/${tableName}Add?id=${detail.value.id}&&type=edit`)
	}
	const delClick = () => {
		ElMessageBox.confirm(`是否删除此${formName}？`, '提示', {
			confirmButtonText: '是',
			cancelButtonText: '否',
			type: 'warning',
		}).then(()=>{
			context?.$http({
				url: `${tableName}/delete`,
				method: 'post',
				data: [detail.value.id]
			}).then(res=>{
				context?.$toolUtil.message('删除成功','success',()=>{
					router.go(-1)
				})
			})
		}).catch(_ => {})
	}
	onMounted(()=>{
		init()
	})
</script>

<style lang="scss" scoped>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

.detail-page {
    min-height: 100vh;
    width: 100%;
    box-sizing: border-box;
    background: linear-gradient(135deg, #f5f7fa 0%, #e4e8eb 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
}

.page-header {
    width: 100%;
    max-width: 900px;
    align-self: center;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 0;
}

.card-wrapper {
    width: 100%;
    max-width: 900px;
    align-self: center;
}

.header-left {
    .back-btn {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 12px 24px;
        border-radius: 50px;
        background: #fff;
        border: none;
        color: #4a5568;
        font-size: 15px;
        font-weight: 500;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
        cursor: pointer;

        &:hover {
            transform: translateX(-5px);
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
            color: #2563EB;
        }

        .el-icon {
            font-size: 18px;
        }
    }
}

.header-right {
    .page-title {
        font-size: 24px;
        font-weight: 700;
        color: #2d3748;
        letter-spacing: 2px;
    }
}

.card-wrapper {
    width: 100%;
    max-width: 900px;
}

.main-card {
    background: #fff;
    border-radius: 24px;
    box-shadow: 0 25px 80px rgba(0, 0, 0, 0.1);
    overflow: hidden;
}

.card-header {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 50%, #3B82F6 100%);
    padding: 40px;
    position: relative;
    overflow: hidden;

    &::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -20%;
        width: 400px;
        height: 400px;
        background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 70%);
        border-radius: 50%;
    }

    &::after {
        content: '';
        position: absolute;
        bottom: -30%;
        left: -10%;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        border-radius: 50%;
    }
}

.header-content {
    position: relative;
    z-index: 1;
    display: flex;
    align-items: flex-start;
    gap: 20px;
}

.icon-wrapper {
    width: 64px;
    height: 64px;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    backdrop-filter: blur(10px);

    .el-icon {
        font-size: 32px;
        color: #fff;
    }
}

.header-text {
    flex: 1;
}

.report-title {
    font-size: 26px;
    font-weight: 700;
    color: #fff;
    margin-bottom: 12px;
    line-height: 1.4;
}

.report-meta {
    display: flex;
    align-items: center;
    gap: 16px;
    color: rgba(255, 255, 255, 0.85);
    font-size: 14px;

    .meta-item {
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .meta-divider {
        opacity: 0.5;
    }
}

.card-body {
    padding: 40px;
}

.info-section {
    margin-bottom: 32px;
}

.section-title {
    font-size: 13px;
    font-weight: 700;
    color: #2563EB;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 20px;
    padding-left: 16px;
    border-left: 4px solid #2563EB;
}

.info-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.info-card {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 20px;
    background: linear-gradient(135deg, #f8f9ff 0%, #f0f2ff 100%);
    border-radius: 16px;
    border: 1px solid #e0e7ff;
    transition: all 0.3s ease;

    &:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 40px rgba(37, 99, 235, 0.15);
        border-color: #2563EB;
    }
}

.big-info-grid {
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.big-info-row {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
}

.big-info-item {
    display: flex;
    align-items: center;
    gap: 20px;
    padding: 24px;
    background: #fff;
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
    border: 1px solid #e0e7ff;
    transition: all 0.3s ease;

    &:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 40px rgba(37, 99, 235, 0.15);
        border-color: #2563EB;
    }
}

.big-icon-wrapper {
    width: 72px;
    height: 72px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;

    .el-icon {
        font-size: 32px;
        color: #fff;
    }

    &.bp {
        background: linear-gradient(135deg, #DC2626, #EF4444);
    }

    &.bs {
        background: linear-gradient(135deg, #8B5CF6, #A78BFA);
    }

    &.weight {
        background: linear-gradient(135deg, #10B981, #34D399);
    }

    &.hr {
        background: linear-gradient(135deg, #F59E0B, #FBBF24);
    }

    &.chol {
        background: linear-gradient(135deg, #EC4899, #F472B6);
    }

    &.purple {
        background: linear-gradient(135deg, #1D4ED8, #2563EB);
    }

    &.orange {
        background: linear-gradient(135deg, #f39c12, #e67e22);
    }

    &.green {
        background: linear-gradient(135deg, #27ae60, #2ecc71);
    }

    &.red {
        background: linear-gradient(135deg, #ff6b6b, #ee5a5a);
    }
}

.big-info-content {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.big-info-label {
    font-size: 14px;
    font-weight: 600;
    color: #8896a6;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.big-info-value {
    font-size: 22px;
    font-weight: 700;
    color: #2d3748;
}

.info-icon {
    width: 48px;
    height: 48px;
    background: linear-gradient(135deg, #1D4ED8, #2563EB);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;

    .el-icon {
        font-size: 24px;
        color: #fff;
    }

    &.purple {
        background: linear-gradient(135deg, #1D4ED8, #2563EB);
    }

    &.orange {
        background: linear-gradient(135deg, #f39c12, #e67e22);
    }

    &.green {
        background: linear-gradient(135deg, #27ae60, #2ecc71);
    }

    &.red {
        background: linear-gradient(135deg, #ff6b6b, #ee5a5a);
    }
}

.info-content {
    display: flex;
    flex-direction: column;
    gap: 4px;
    min-width: 0;
}

.info-label {
    font-size: 12px;
    font-weight: 600;
    color: #8896a6;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.info-value {
    font-size: 15px;
    font-weight: 600;
    color: #2d3748;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #e0e7ff, transparent);
    margin: 32px 0;
}

.content-box {
    padding: 28px;
    background: linear-gradient(135deg, #f8f9ff 0%, #f0f2ff 100%);
    border-radius: 16px;
    border: 1px solid #e0e7ff;
}

.content-text {
    font-size: 16px;
    line-height: 1.8;
    color: #2d3748;

    :deep(p) {
        margin-bottom: 12px;
    }

    :deep(ul), :deep(ol) {
        padding-left: 24px;
        margin-bottom: 12px;
    }

    :deep(li) {
        margin-bottom: 8px;
    }
}

.card-footer {
    display: flex;
    gap: 16px;
    padding: 30px 40px;
    background: #fafbff;
    border-top: 1px solid #e0e7ff;
}

.action-btn {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 14px 32px;
    border-radius: 12px;
    font-size: 15px;
    font-weight: 600;
    border: none;
    cursor: pointer;
    transition: all 0.3s ease;

    &.edit {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 50%, #3B82F6 100%);
        color: #fff;
        box-shadow: 0 8px 25px rgba(37, 99, 235, 0.35);

        &:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 35px rgba(37, 99, 235, 0.45);
        }
    }

    &.delete {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
        color: #fff;
        box-shadow: 0 8px 25px rgba(255, 107, 107, 0.35);

        &:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 35px rgba(255, 107, 107, 0.45);
        }
    }
}

@media (max-width: 768px) {
    .page-header {
        flex-direction: column;
        gap: 20px;
        align-items: flex-start;
    }

    .info-grid {
        grid-template-columns: 1fr;
    }

    .big-info-grid {
        gap: 12px;
    }

    .big-info-row {
        grid-template-columns: 1fr;
    }

    .big-info-item {
        padding: 16px;
        gap: 16px;
    }

    .big-icon-wrapper {
        width: 56px;
        height: 56px;

        .el-icon {
            font-size: 24px;
        }
    }

    .big-info-value {
        font-size: 18px;
    }

    .header-content {
        flex-direction: column;
        align-items: flex-start;
    }

    .card-header, .card-body, .card-footer {
        padding: 24px;
    }

    .card-footer {
        flex-direction: column;
    }

    .action-btn {
        width: 100%;
    }
}
</style>
