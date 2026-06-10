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

        <div class="detail_view">
			<!-- 图片预览卡片 -->
			<div class="banner-card" v-if="bannerList.length > 0">
				<div class="card-header">
					<h3><i class="el-icon-picture-outline"></i> 体检图片</h3>
				</div>
				<div class="swiper_view">
					<mySwiper :data="bannerList" :type="3"
						:loop="true"
						:navigation="true"
						:pagination="false"
						:paginationType="1"
						:scrollbar="false"
						:slidesPerView="1"
						:spaceBetween="20"
						:autoHeight="true"
						:centeredSlides="false"
						:freeMode="false"
						:effectType="5"
						direction="horizontal"
						:autoplay="true"
						:slidesPerColumn="1">
						<template #default="scope">
							<img :src="scope.row?(scope.row.startsWith('http')?'':baseUrl) + scope.row:''">
						</template>
					</mySwiper>
				</div>
			</div>

			<!-- 基本信息卡片 -->
			<div class="info-card">
				<div class="card-header">
					<h3><i class="el-icon-tickets"></i> 详情信息</h3>
				</div>
				<div class="info_grid">
					<div class="info_item">
						<span class="info_label">用户账号</span>
						<span class="info_text">{{detail.yonghuzhanghao}}</span>
					</div>
					<div class="info_item">
						<span class="info_label">体检时间</span>
						<span class="info_text">{{detail.tijianshijian}}</span>
					</div>
					<div class="info_item">
						<span class="info_label">上传时间</span>
						<span class="info_text">{{detail.shangchuanshijian}}</span>
					</div>
					<div class="info_item">
						<span class="info_label">上传账号或部门</span>
						<span class="info_text">{{detail.zhanghao}}</span>
					</div>
					<div class="info_item">
						<span class="info_label">姓名</span>
						<span class="info_text">{{detail.xingming}}</span>
					</div>
				</div>
				<div class="info_item file-item">
					<span class="info_label">体检报告</span>
					<span class="info_text">
						<el-button class="download-btn" v-if="detail.tijianbaogao" @click="downClick(detail.tijianbaogao)">
							<i class="el-icon-download"></i> 下载报告
						</el-button>
						<span v-else class="no-data">暂无</span>
					</span>
				</div>
			</div>

			<!-- 操作按钮 -->
			<div class="btn_view" v-if="centerType">
				<el-button class="edit_btn" v-if="btnAuth('tijianbaogaoshangchuan','修改')" type="primary" @click="editClick">
					<i class="el-icon-edit"></i> 修改
				</el-button>
				<el-button class="del_btn" v-if="btnAuth('tijianbaogaoshangchuan','删除')" type="danger" @click="delClick">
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
	const tableName = 'tijianbaogaoshangchuan'
	const formName = '体检报告上传'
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
    const activeName = ref('false')
	const getDetail = () => {
		context?.$http({
			url: `${tableName}/detail/${route.query.id}`,
			method: 'get'
		}).then(res => {
            bannerList.value = res.data.data.tijiantupian?res.data.data.tijiantupian.split(','):[]
            title.value = res.data.data.yonghuzhanghao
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
			// 使用体检时间作为默认文件名
			a.download = (detail.value.tijianshijian || '体检报告') + '_附件.pdf'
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

/* 图片预览卡片 */
.banner-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.card-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 16px;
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

.swiper_view {
    border-radius: 12px;
    overflow: hidden;
}

/* 基本信息卡片 */
.info-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.info_grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-bottom: 16px;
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

/* 文件下载 */
.file-item {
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

@media (max-width: 768px) {
    .detail-page {
        padding: 12px;
    }

    .info_grid {
        grid-template-columns: 1fr;
    }

    .breadcrumb-wrapper {
        flex-direction: column;
        align-items: flex-start;
        gap: 12px;
    }

    .back_btn {
        width: 100%;
    }

    .info-card,
    .banner-card {
        padding: 16px;
        border-radius: 12px;
    }

    .btn_view {
        flex-direction: column;
    }

    .edit_btn,
    .del_btn {
        width: 100%;
    }
}

@media (max-width: 480px) {
    .card-header h3 {
        font-size: 14px;
    }
}
</style>