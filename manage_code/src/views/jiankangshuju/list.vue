<template>
	<div>
		<div class="center_view">
			<div class="list_search_view">
				<el-form :model="searchQuery" class="search_form" >
					<div class="search_view">
						<div class="search_label">
							患者ID：
						</div>
						<div class="search_box">
							<el-input class="search_inp" v-model="searchQuery.huanzhe" placeholder="患者ID"
								clearable>
							</el-input>
						</div>
					</div>
					<div class="search_view">
						<div class="search_label">
							姓名：
						</div>
						<div class="search_box">
							<el-input class="search_inp" v-model="searchQuery.xingming" placeholder="姓名"
								clearable>
							</el-input>
						</div>
					</div>
					<div class="search_view">
						<div class="search_label">
							就诊科室：
						</div>
						<div class="search_box">
							<el-input class="search_inp" v-model="searchQuery.jiuzhenkeshi" placeholder="就诊科室"
								clearable>
							</el-input>
						</div>
					</div>
					<div class="search_view">
						<div class="search_label">
							疾病类型：
						</div>
						<div class="search_box">
							<el-input class="search_inp" v-model="searchQuery.jibingleixing" placeholder="疾病类型"
								clearable>
							</el-input>
						</div>
					</div>
					<div class="search_btn_view">
						<el-button class="search_btn" type="primary" @click="searchClick()" size="small">搜索</el-button>
					</div>
				</el-form>
				<div class="btn_view">
					<el-button class="add_btn" type="success" @click="addClick" v-if="btnAuth('jiankangshuju','新增')">
						新增
					</el-button>
					<el-button class="del_btn" type="danger" :disabled="selRows.length?false:true" @click="delClick(null)"  v-if="btnAuth('jiankangshuju','删除')">
						删除
					</el-button>
					<el-button class="other_btn" type="default" @click="importClick" v-if="btnAuth('jiankangshuju','导入')">
						导入
					</el-button>
					<el-button class="other_btn" type="default" :disabled="selRows.length?false:true" @click="exportClick" v-if="btnAuth('jiankangshuju','导出')">
						导出
					</el-button>
				</div>
			</div>
			<el-table
				v-loading="listLoading" :stripe='false'
				@selection-change="handleSelectionChange"
				ref="table"
				v-if="btnAuth('jiankangshuju','查看')"
				:data="list"
				@row-click="listChange">
				<el-table-column :resizable='true' align="left" header-align="left" type="selection" width="55" />
				<el-table-column label="序号" width="70" :resizable='true' align="left" header-align="left">
					<template #default="scope">{{ (listQuery.page-1)*listQuery.limit+scope.$index + 1}}</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="huanzhe"
					label="患者ID">
					<template #default="scope">
						{{scope.row.huanzhe}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xingming"
					label="姓名">
					<template #default="scope">
						{{scope.row.xingming}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xingbie"
					label="性别">
					<template #default="scope">
						{{scope.row.xingbie}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="nianling"
					label="年龄">
					<template #default="scope">
						{{scope.row.nianling}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="shengao"
					label="身高(cm)">
					<template #default="scope">
						{{scope.row.shengao}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="tizhong"
					label="体重(kg）">
					<template #default="scope">
						{{scope.row.tizhong}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xueyashousuoya"
					label="血压收缩压(mmHg)">
					<template #default="scope">
						{{scope.row.xueyashousuoya}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xueyashuzhangya"
					label="血压舒张压(mmHg)">
					<template #default="scope">
						{{scope.row.xueyashuzhangya}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xinlv"
					label="心率(次/分钟)">
					<template #default="scope">
						{{scope.row.xinlv}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xuetangzhi"
					label="血糖值(mmol/L)">
					<template #default="scope">
						{{scope.row.xuetangzhi}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="danguchun"
					label="胆固醇(mg/dL)">
					<template #default="scope">
						{{scope.row.danguchun}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="jiuzhenkeshi"
					label="就诊科室">
					<template #default="scope">
						{{scope.row.jiuzhenkeshi}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="jiuzhenleixing"
					label="就诊类型">
					<template #default="scope">
						{{scope.row.jiuzhenleixing}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="jibingleixing"
					label="疾病类型">
					<template #default="scope">
						{{scope.row.jibingleixing}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="xiyanshi"
					label="吸烟史">
					<template #default="scope">
						{{scope.row.xiyanshi}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="yinjiushi"
					label="饮酒史">
					<template #default="scope">
						{{scope.row.yinjiushi}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="yundongpinlv"
					label="运动频率">
					<template #default="scope">
						{{scope.row.yundongpinlv}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="shuimianshizhang"
					label="睡眠时长(小时/天)">
					<template #default="scope">
						{{scope.row.shuimianshizhang}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="guominshi"
					label="过敏史">
					<template #default="scope">
						{{scope.row.guominshi}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="jiazubingshi"
					label="家族病史">
					<template #default="scope">
						{{scope.row.jiazubingshi}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="yiliaofeiyong"
					label="医疗费用(元)">
					<template #default="scope">
						{{scope.row.yiliaofeiyong}}
					</template>
				</el-table-column>
				<el-table-column min-width="140"
					:resizable='true'
					:sortable='false'
					align="left"
					header-align="left"
					prop="kangfupingfen"
					label="康复评分">
					<template #default="scope">
						{{scope.row.kangfupingfen}}
					</template>
				</el-table-column>
				<el-table-column label="操作" class-name="operation-cell" width="300"  :resizable='true' :sortable='false' align="left" header-align="left">
					<template #default="scope">
						<el-button class="view_btn" type="info" v-if=" btnAuth('jiankangshuju','查看')" @click="infoClick(scope.row.huanzhe)">
							详情
						</el-button>
						<el-button class="edit_btn" type="primary" @click="editClick(scope.row.huanzhe,scope.row)" v-if=" btnAuth('jiankangshuju','修改')">
							修改						</el-button>
						<el-button class="del_btn" type="danger" @click="delClick(scope.row.huanzhe,scope.row)"  v-if="btnAuth('jiankangshuju','删除')">
							删除						</el-button>
					</template>
				</el-table-column>
			</el-table>
			<el-pagination
				background
				:layout="layouts.join(',')"
				:total="total"
				:page-size="listQuery.limit"
                v-model:current-page="listQuery.page"
				prev-text="<"
				next-text=">"
				:hide-on-single-page="true"
				:page-sizes="[10, 20, 30, 40, 50, 100]"
				@size-change="sizeChange"
				@current-change="currentChange"  />
		</div>
		<formModel ref="formRef" @formModelChange="formModelChange"></formModel>
		<importForm ref="importForms" :tableName="tableName" @importChange="importChange" :tip="'请上传' + formName + '数据'"></importForm>
	</div>
</template>
<script setup>
	import axios from 'axios'
	const moment = window.moment
	import {
		reactive,
		ref,
		getCurrentInstance,
		nextTick,
		onMounted,
		watch,
		computed,
		inject
	} from 'vue'
	import {
		useRoute,
		useRouter
	} from 'vue-router'
	import {
		useStore
	} from 'vuex';
	const store = useStore()
	const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const baseUrl = ref(context.$config.url)
	import formModel from './formModel.vue'
	//基础信息
	const tableName = 'jiankangshuju'
	const formName = '健康数据'
	const route = useRoute()
    const router = useRouter()
	const role = context.$toolUtil.storageGet('sessionTable')
	//基础信息
	onMounted(()=>{
	})
	//列表数据
	const list = ref(null)
	const table = ref(null)
	const listQuery = ref({
		page: 1,
		limit: 20,
		sort: 'addtime',
		order: 'desc'
	})
	const searchQuery = ref({})
	const selRows = ref([])
	const listLoading = ref(false)
	const listChange = (row) =>{
		nextTick(()=>{
			//table.value.clearSelection()
			table.value.toggleRowSelection(row)
		})
	}
	//列表
	const getList = () => {
		listLoading.value = true
		let params = JSON.parse(JSON.stringify(listQuery.value))
		params['sort'] = 'addtime'
		params['order'] = 'desc'
		if(searchQuery.value.huanzhe&&searchQuery.value.huanzhe!=''){
			params['huanzhe'] = '%' + searchQuery.value.huanzhe + '%'
		}
		if(searchQuery.value.xingming&&searchQuery.value.xingming!=''){
			params['xingming'] = '%' + searchQuery.value.xingming + '%'
		}
		if(searchQuery.value.jiuzhenkeshi&&searchQuery.value.jiuzhenkeshi!=''){
			params['jiuzhenkeshi'] = '%' + searchQuery.value.jiuzhenkeshi + '%'
		}
		if(searchQuery.value.jibingleixing&&searchQuery.value.jibingleixing!=''){
			params['jibingleixing'] = '%' + searchQuery.value.jibingleixing + '%'
		}
		context.$http({
			url: `${tableName}/page`,
			method: 'get',
			params: params
		}).then(res => {
			listLoading.value = false
			list.value = res.data.data.list
			total.value = Number(res.data.data.total)
		})
	}
	//删
	const delClick = (id,row={}) => {
		let ids = []
		if (id) {
			ids = [id]
		} else {
			if (selRows.value.length) {
				for (let x in selRows.value) {
					ids.push(selRows.value[x].huanzhe || selRows.value[x].id)
				}
			} else {
				return false
			}
		}
		ElMessageBox.confirm(`是否删除选中${formName}`, '提示', {
			confirmButtonText: '是',
			cancelButtonText: '否',
			type: 'warning',
		}).then(() => {
			context.$http({
				url: `${tableName}/delete`,
				method: 'post',
				data: ids
			}).then(res => {
				context?.$toolUtil.message('删除成功', 'success',()=>{
					getList()
				})
			})
		}).catch(_ => {})
	}
	//多选
	const handleSelectionChange = (e) => {
		selRows.value = e
	}
	//列表数据
	//分页
	const total = ref(0)
	const layouts = ref(["total","prev","pager","next"])
	const sizeChange = (size) => {
		listQuery.value.limit = size
		getList()
	}
	const currentChange = (page) => {
		listQuery.value.page = page
		getList()
	}
	//分页
	//权限验证
	const btnAuth = (e,a)=>{
		return context?.$toolUtil.isAuth(e,a)
	}
	//搜索
	const searchClick = () => {
		listQuery.value.page = 1
		getList()
	}
	//表单
	const formRef = ref(null)
	const formModelChange=()=>{
		searchClick()
	}
	const addClick = ()=>{
		formRef.value.init()
	}
	const editClick = (id=null,row={})=>{
		if(id){
			formRef.value.init(id,'edit')
			return
		}
		if(selRows.value.length){
			formRef.value.init(selRows.value[0].id,'edit')
		}
	}

	const infoClick = (id=null)=>{
		if(id){
			formRef.value.init(id,'info')
		}
		else if(selRows.value.length){
			formRef.value.init(selRows.value[0].id,'info')
		}
	}
	// 表单
	// 预览文件
	const preClick = (file) =>{
		if(!file){
			context?.$toolUtil.message('文件不存在','error')
		}
		window.open(context?.$config.url + file)
	}
	// 下载文件
	const download = (file) => {
		if(!file){
			context?.$toolUtil.message('文件不存在','error')
		}
		let arr = file.replace(new RegExp('file/', "g"), "")
		axios.get((location.href.split(context?.$config.name).length>1 ? location.href.split(context?.$config.name)[0] :'') + context?.$config.name + '/file/download?fileName=' + arr, {
			headers: {
				token: context?.$toolUtil.storageGet('Token')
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
			a.download = arr
			// a.click()
			// 下面这个写法兼容火狐
			a.dispatchEvent(new MouseEvent('click', {
				bubbles: true,
				cancelable: true,
				view: window
			}))
			window.URL.revokeObjectURL(data)
		})
	}
    import '@/assets/js/echarts-theme'
	//判断是否有统计图筛选权限
	const changeStatQuery = (arr)=>{
		if(!arr){
			return true
		}
		let role = localStorage.getItem('role')
		for(let x in arr){
			if(arr[x] == role) {
				return true
			}
		}
		return false
	}
	//导入数据
	import importForm from '@/components/common/importForm.vue'
	const importForms = ref(null)
	const importClick = () => {
		importForms.value.importClick()
	}
	const importChange = () => {
		searchClick()
	}
	//导出选中数据
	const exportClick = () => {
		import('@/utils/Export2Excel').then(excel => {
			const tHeader = [
				"患者ID",
				"姓名",
				"性别",
				"年龄",
				"身高(cm)",
				"体重(kg）",
				"血压收缩压(mmHg)",
				"血压舒张压(mmHg)",
				"心率(次/分钟)",
				"血糖值(mmol/L)",
				"胆固醇(mg/dL)",
				"就诊科室",
				"就诊类型",
				"疾病类型",
				"吸烟史",
				"饮酒史",
				"运动频率",
				"睡眠时长(小时/天)",
				"过敏史",
				"家族病史",
				"医疗费用(元)",
				"康复评分",
			]
			const filterVal = [
				"huanzhe",
				"xingming",
				"xingbie",
				"nianling",
				"shengao",
				"tizhong",
				"xueyashousuoya",
				"xueyashuzhangya",
				"xinlv",
				"xuetangzhi",
				"danguchun",
				"jiuzhenkeshi",
				"jiuzhenleixing",
				"jibingleixing",
				"xiyanshi",
				"yinjiushi",
				"yundongpinlv",
				"shuimianshizhang",
				"guominshi",
				"jiazubingshi",
				"yiliaofeiyong",
				"kangfupingfen",
			]
			excel.export_json_to_excel2(tHeader, selRows.value, filterVal, formName)
		})
	}
	//初始化
	const init = () => {
		getList()
	}
	init()
</script>
<style lang="scss" scoped>
	// 表格样式
	.el-table {
		:deep(.el-table__body-wrapper) {
			tbody {
			}
		}
	}
	.condition-box {
		display: flex;
		gap: 10px;
		justify-content: center;
	}

	.condition-box>* {
		max-width: 300px;
	}
</style>