<template>
	<div class="detail-page">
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

        <div class="detail_view">
			<!-- 基本信息卡片 -->
			<div class="info-card">
				<div class="card-header">
					<h3><i class="el-icon-tickets"></i> 报告详情</h3>
				</div>
				<div class="info_content">
					<div class="report-id-box">
						<span class="report-label">报告编号</span>
						<span class="report-value">{{detail.baogaobianhao}}</span>
					</div>
					<div class="info_grid">
						<div class="info_item">
							<span class="info_label">用户上传账号或部门</span>
							<span class="info_text">{{detail.yonghuzhanghao}}</span>
						</div>
						<div class="info_item">
							<span class="info_label">用户姓名</span>
							<span class="info_text">{{detail.yonghuxingming}}</span>
						</div>
						<div class="info_item">
							<span class="info_label">年龄</span>
							<span class="info_text">{{detail.nianling}}</span>
						</div>
						<div class="info_item">
							<span class="info_label">上传账号或部门</span>
							<span class="info_text">{{detail.zhanghao}}</span>
						</div>
						<div class="info_item">
							<span class="info_label">风险等级</span>
							<span :class="'level-tag level-' + detail.fengxiandengji">{{detail.fengxiandengji}}</span>
						</div>
						<div class="info_item">
							<span class="info_label">发布时间</span>
							<span class="info_text time-text">{{detail.fabushijian}}</span>
						</div>
					</div>
					<div class="info_item file-item">
						<span class="info_label">报告附件</span>
						<span class="info_text">
							<el-button class="download-btn" v-if="detail.baogaofujian" @click="downClick(detail.baogaofujian)">
								<i class="el-icon-download"></i> 下载附件
							</el-button>
							<span v-else class="no-data">暂无附件</span>
						</span>
					</div>
				</div>
			</div>

			<!-- 健康建议卡片 -->
			<div class="tabs-card">
				<div class="tabs-header">
					<h3><i class="el-icon-document"></i> 健康建议</h3>
				</div>
				<div class="suggestion-content" v-html="detail.jiankangjianyi"></div>
			</div>

			<!-- 操作按钮 -->
			<div class="btn_view" v-if="centerType">
				<el-button class="edit_btn" v-if="btnAuth('jiankangbaogao','修改')" type="primary" @click="editClick">
					<i class="el-icon-edit"></i> 修改
				</el-button>
				<el-button class="del_btn" v-if="btnAuth('jiankangbaogao','删除')" type="danger" @click="delClick">
					<i class="el-icon-delete"></i> 删除
				</el-button>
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
		watch,
		onUnmounted,
		onMounted,
		nextTick,
		computed,
        inject
	} from 'vue';
	import {
		useRoute,
		useRouter
	} from 'vue-router';
	import {
		useStore
	} from 'vuex';
	const store = useStore()
	const user = computed(()=>store.getters['user/session'])
	const userAvatar = computed(()=>store.getters['user/avatar'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const route = useRoute()
	const router = useRouter()
    const baseUrl = ref(context.$config.url)
	//基础信息
	const tableName = 'jiankangbaogao'
	const formName = '健康报告'
	//基础信息
	const breadList = ref([{
		name: formName
	}])
	//权限验证
	const btnAuth = (e,a)=>{
		if(centerType.value){
			return context?.$toolUtil.isBackAuth(e,a)
		}else{
			return context?.$toolUtil.isAuth(e,a)
		}
	}
	//查看权限验证
	const btnFrontAuth = (e,a)=>{
		if(centerType.value){
			return context?.$toolUtil.isBackAuth(e,a)
		}else{
			return context?.$toolUtil.isFrontAuth(e,a)
		}
	}
	// 返回
	const backClick = () =>{
		router.go(-1)
	}
	// 轮播图
	const bannerList = ref([])
	// 详情
	const title = ref('')
	const detail = ref({})
    const activeName = ref('first')
	const getDetail = () => {
		context?.$http({
			url: `${tableName}/detail/${route.query.id}`,
			method: 'get'
		}).then(res => {
            title.value = res.data.data.baogaobianhao
			detail.value = res.data.data
		}).catch(err => {
			console.error('获取详情数据失败:', err)
		})
	}
	// 下载文件
	const downClick = (file) => {
		if(!file){
			context?.$toolUtil.message('文件不存在','error')
			return
		}
		let arr = file.replace(new RegExp('file/', "g"), "")
		axios.get((location.href.split(context?.$config.name).length>1 ? location.href.split(context?.$config.name)[0] :'') + context?.$config.name + '/file/download?fileName=' + arr, {
			headers: {
				token: context?.$toolUtil.storageGet('frontToken')
			},
			responseType: "blob"
		}).then(({
			data
		}) => {
			const binaryData = [];
			binaryData.push(data);
			const objectUrl = window.URL.createObjectURL(new Blob(binaryData, {
				type: 'application/pdf;chartset=UTF-8'
			}))
			const a = document.createElement('a')
			a.href = objectUrl
			// 使用报告编号作为默认文件名
			a.download = (detail.value.baogaobianhao || '报告') + '_附件.pdf'
			a.dispatchEvent(new MouseEvent('click', {
				bubbles: true,
				cancelable: true,
				view: window
			}))
			w.URL.revokeObjectURL(data)
		})
	}
    const approvalSave = async (form)=>{
        context.$http.post(`${tableName}/update`,form).then(res => {
            context.$message.success('审核成功')
            approvalRef.value.approvalVisible = false
            init()
        })
    }
	// 判断是否从个人中心跳转
	const centerType = ref(false)
	const init = () => {
		if(route.query.centerType){
			centerType.value = true
		}
		getDetail()
	}
	const sensitiveWordsArr = ref([])
	const getSensitiveWords = ()=>{
		context.$http.get('sensitiveword/detail/1').then(res=>{
            if(res.data.data.content){
                sensitiveWordsArr.value = res.data.data.content.split(',')
            }
		})
	}
	getSensitiveWords()
	//修改
	const editClick = () => {
		router.push(`/index/${tableName}Add?id=${detail.value.id}&&type=edit`)
	}
	//删除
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
.detail-page {
    padding: 20px;
    background: #f5f7fa;
    min-height: 100vh;
    box-sizing: border-box;
}

.breadcrumb-wrapper {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}

.bread_view .breadcrumb {
    display: flex;
    align-items: center;
}

.back_btn {
    height: 36px;
    border-radius: 8px;
    padding: 0 20px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}

.detail_view {
    display: flex;
    flex-direction: column;
    gap: 20px;
}

/* 基本信息卡片 */
.info-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.card-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
}

.card-header h3 {
    margin: 0;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    font-weight: 600;
    color: #333;
}

.card-header i {
    color: #667eea;
    font-size: 20px;
}

.info_content {
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.report-id-box {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 16px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 12px;
    margin-bottom: 8px;
}

.report-label {
    color: rgba(255, 255, 255, 0.9);
    font-size: 14px;
}

.report-value {
    color: #fff;
    font-size: 18px;
    font-weight: 600;
}

.info_grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
}

.info_item {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.info_label {
    font-size: 14px;
    color: #666;
    font-weight: 500;
}

.info_text {
    font-size: 14px;
    color: #333;
}

.time-text {
    color: #666;
    font-size: 13px;
}

/* 风险等级标签 */
.level-tag {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 500;
}

.level-低 {
    background: #e6fff0;
    color: #52c41a;
}

.level-中 {
    background: #fff7e6;
    color: #faad14;
}

.level-高 {
    background: #fff2f0;
    color: #ff7a45;
}

/* 文件下载 */
.file-item {
    margin-top: 8px;
    padding-top: 16px;
    border-top: 1px dashed #f0f0f0;
}

.download-btn {
    height: 36px;
    border-radius: 8px;
    padding: 0 20px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}

.download-btn:hover {
    opacity: 0.9;
}

.no-data {
    color: #ccc;
    font-size: 14px;
}

/* 健康建议卡片 */
.tabs-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.tabs-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
}

.tabs-header h3 {
    margin: 0;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    font-weight: 600;
    color: #333;
}

.tabs-header i {
    color: #667eea;
    font-size: 20px;
}

.suggestion-content {
    padding: 16px;
    background: #f8f9ff;
    border-radius: 12px;
    line-height: 1.8;
    color: #333;
    font-size: 14px;
}

/* 操作按钮 */
.btn_view {
    display: flex;
    gap: 12px;
    justify-content: center;
    margin-top: 10px;
}

.edit_btn {
    height: 40px;
    border-radius: 8px;
    padding: 0 30px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}

.edit_btn:hover {
    opacity: 0.9;
}

.del_btn {
    height: 40px;
    border-radius: 8px;
    padding: 0 30px;
    background: #ff4d4f;
    border: none;
    color: #fff;
}

.del_btn:hover {
    opacity: 0.9;
}

/* 响应式 */
@media (max-width: 1200px) {
    .info_grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 900px) {
    .info_grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 12px;
    }

    .info-card,
    .tabs-card {
        padding: 16px;
    }
}

@media (max-width: 768px) {
    .detail-page {
        padding: 12px;
    }

    .breadcrumb-wrapper {
        flex-direction: column;
        align-items: stretch;
        gap: 12px;
        width: 100%;
    }

    .bread_view {
        width: 100%;
    }

    .back_btn {
        width: 100%;
    }

    .detail_view {
        gap: 16px;
    }

    .info_grid {
        grid-template-columns: 1fr;
        gap: 16px;
    }

    .report-id-box {
        flex-direction: column;
        align-items: flex-start;
        gap: 8px;
        padding: 14px;
    }

    .report-value {
        font-size: 16px;
    }

    .card-header,
    .tabs-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 8px;
    }

    .card-header h3,
    .tabs-header h3 {
        font-size: 15px;
    }

    .info-card,
    .tabs-card {
        padding: 14px;
        border-radius: 12px;
    }

    .btn_view {
        flex-direction: column;
        gap: 10px;
    }

    .edit_btn,
    .del_btn {
        width: 100%;
    }

    .file-item {
        flex-direction: column;
        gap: 10px;
    }

    .suggestion-content {
        padding: 12px;
    }
}

@media (max-width: 480px) {
    .detail-page {
        padding: 10px;
    }

    .report-id-box {
        padding: 12px;
    }

    .info_label {
        font-size: 13px;
    }

    .info_text {
        font-size: 13px;
    }
}
</style>