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
                <span class="page-title">举报详情</span>
            </div>
        </div>

        <div class="content-wrapper">
            <div class="main-card">
                <div class="card-header">
                    <div class="header-content">
                        <div class="icon-wrapper">
                            <el-icon><Warning /></el-icon>
                        </div>
                        <div class="header-text">
                            <h1 class="report-title">{{detail.title}}</h1>
                            <div class="report-meta">
                                <span class="meta-item">
                                    <el-icon><User /></el-icon>
                                    {{detail.reportUsername}}
                                </span>
                                <span class="meta-divider">•</span>
                                <span class="meta-item">
                                    <el-icon><Clock /></el-icon>
                                    {{detail.addtime}}
                                </span>
                            </div>
                        </div>
                        <div class="status-wrapper">
                            <span class="status-badge" :class="getStatusClass(detail.status)">
                                <el-icon v-if="detail.status === '待处理'"><Clock /></el-icon>
                                <el-icon v-else-if="detail.status === '已处理'"><CircleCheck /></el-icon>
                                <el-icon v-else><CircleClose /></el-icon>
                                {{detail.status}}
                            </span>
                        </div>
                    </div>
                </div>

                <div class="card-body">
                    <div class="info-section">
                        <h3 class="section-title">基本信息</h3>
                        <div class="info-grid">
                            <div class="info-card">
                                <div class="info-icon">
                                    <el-icon><User /></el-icon>
                                </div>
                                <div class="info-content">
                                    <span class="info-label">举报人</span>
                                    <span class="info-value">{{detail.reportUsername}}</span>
                                </div>
                            </div>
                            <div class="info-card">
                                <div class="info-icon danger">
                                    <el-icon><UserFilled /></el-icon>
                                </div>
                                <div class="info-content">
                                    <span class="info-label">被举报人</span>
                                    <span class="info-value">{{detail.reportedUsername}}</span>
                                </div>
                            </div>
                            <div class="info-card">
                                <div class="info-icon">
                                    <el-icon><Document /></el-icon>
                                </div>
                                <div class="info-content">
                                    <span class="info-label">举报类型</span>
                                    <span class="info-value">{{detail.reportType}}</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="divider"></div>

                    <div class="info-section">
                        <h3 class="section-title">举报内容</h3>
                        <div class="content-box">
                            <div class="content-label">举报原因</div>
                            <div class="content-text">{{detail.reason}}</div>
                        </div>
                    </div>

                    <div class="info-section" v-if="detail.suggestion">
                        <h3 class="section-title">处理建议</h3>
                        <div class="content-box highlight">
                            <div class="content-text">{{detail.suggestion}}</div>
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
	import axios from 'axios'
    const moment = window.moment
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
        ArrowLeft, Warning, User, Clock, CircleCheck, CircleClose,
        UserFilled, Document, Edit, Delete
    } from '@element-plus/icons-vue'
	const store = useStore()
	const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const route = useRoute()
	const router = useRouter()
    const baseUrl = ref(context.$config.url)
	const tableName = 'forumreport'
	const formName = '论坛举报'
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
	const title = ref('')
	const detail = ref({})
	const getDetail = () => {
		context?.$http({
			url: `${tableName}/detail/${route.query.id}`,
			method: 'get'
		}).then(res => {
            title.value = res.data.data.title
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
	const getStatusClass = (status) => {
		if (status === '待处理') return 'pending'
		if (status === '已处理') return 'processed'
		if (status === '已拒绝') return 'rejected'
		return 'pending'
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
    background: linear-gradient(135deg, #e8edf8 0%, #d4dce8 50%, #e8edf8 100%);
    padding: 40px;
}

.page-header {
    max-width: 900px;
    margin-left: calc(50vw - 450px);
    margin-right: calc(50vw - 450px);
    display: flex;
    justify-content: space-between;
    align-items: center;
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
            color: #667eea;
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

.content-wrapper {
    max-width: 900px;
    margin-left: calc(50vw - 450px);
    margin-right: calc(50vw - 450px);
}

.main-card {
    background: #fff;
    border-radius: 24px;
    box-shadow: 0 25px 80px rgba(0, 0, 0, 0.1);
    overflow: hidden;
}

.card-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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

.status-wrapper {
    position: relative;
    z-index: 1;
}

.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 12px 24px;
    border-radius: 50px;
    font-size: 14px;
    font-weight: 600;
    backdrop-filter: blur(10px);

    &.pending {
        background: rgba(255, 255, 255, 0.25);
        color: #fff;
        border: 1px solid rgba(255, 255, 255, 0.4);
    }

    &.processed {
        background: rgba(255, 255, 255, 0.25);
        color: #fff;
        border: 1px solid rgba(255, 255, 255, 0.4);
    }

    &.rejected {
        background: rgba(255, 255, 255, 0.25);
        color: #fff;
        border: 1px solid rgba(255, 255, 255, 0.4);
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
    color: #667eea;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 20px;
    padding-left: 16px;
    border-left: 4px solid #667eea;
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
    border: 1px solid #e8ebff;
    transition: all 0.3s ease;

    &:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.15);
        border-color: #667eea;
    }
}

.info-icon {
    width: 48px;
    height: 48px;
    background: linear-gradient(135deg, #667eea, #764ba2);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;

    .el-icon {
        font-size: 24px;
        color: #fff;
    }

    &.danger {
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
    background: linear-gradient(90deg, transparent, #e8ebff, transparent);
    margin: 32px 0;
}

.content-box {
    padding: 28px;
    background: linear-gradient(135deg, #f8f9ff 0%, #f0f2ff 100%);
    border-radius: 16px;
    border: 1px solid #e8ebff;

    &.highlight {
        background: linear-gradient(135deg, #fff9e6 0%, #fff3cc 100%);
        border-color: #ffe082;
    }
}

.content-label {
    font-size: 12px;
    font-weight: 700;
    color: #8896a6;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.content-text {
    font-size: 16px;
    line-height: 1.8;
    color: #2d3748;
    white-space: pre-wrap;
}

.card-footer {
    display: flex;
    gap: 16px;
    padding: 30px 40px;
    background: #fafbff;
    border-top: 1px solid #e8ebff;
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
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #fff;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.35);

        &:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 35px rgba(102, 126, 234, 0.45);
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
    .detail-page {
        padding: 20px;
    }

    .page-header {
        flex-direction: column;
        gap: 20px;
        align-items: flex-start;
    }

    .info-grid {
        grid-template-columns: 1fr;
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