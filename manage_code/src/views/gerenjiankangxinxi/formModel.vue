<template>
	<div>
		<el-dialog modal-class="edit_form_modal" class="edit_form" v-model="formVisible" :title="formTitle" width="90%" destroy-on-close :fullscreen='false'>
			<el-form class="formModel_form" ref="formRef" :model="form" :rules="rules">
				<el-row >
					<el-col :span="8">
						<el-form-item label="用户账号" prop="yonghuzhanghao">
							<el-input class="list_inp" v-model="form.yonghuzhanghao" placeholder="用户账号"
                                type="text"
								:readonly="!isAdd||disabledForm.yonghuzhanghao?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="用户姓名" prop="yonghuxingming">
							<el-input class="list_inp" v-model="form.yonghuxingming" placeholder="用户姓名"
                                type="text"
								:readonly="!isAdd||disabledForm.yonghuxingming?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="性别" prop="xingbie">
							<el-input class="list_inp" v-model="form.xingbie" placeholder="性别"
                                type="text"
								:readonly="!isAdd||disabledForm.xingbie?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="年龄" prop="nianling">
							<el-input class="list_inp" v-model="form.nianling" placeholder="年龄"
                                type="text"
								:readonly="!isAdd||disabledForm.nianling?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="血脂" prop="xuezhi">
							<el-input class="list_inp" v-model="form.xuezhi" placeholder="血脂"
                                type="text"
								:readonly="!isAdd||disabledForm.xuezhi?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="血糖" prop="xuetang">
							<el-input class="list_inp" v-model="form.xuetang" placeholder="血糖"
                                type="text"
								:readonly="!isAdd||disabledForm.xuetang?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="血压" prop="xueya">
							<el-input class="list_inp" v-model="form.xueya" placeholder="血压"
                                type="text"
								:readonly="!isAdd||disabledForm.xueya?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="脉搏" prop="maibo">
							<el-input class="list_inp" v-model="form.maibo" placeholder="脉搏"
                                type="text"
								:readonly="!isAdd||disabledForm.maibo?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="体重" prop="tizhong">
							<el-input class="list_inp" v-model="form.tizhong" placeholder="体重"
                                type="text"
								:readonly="!isAdd||disabledForm.tizhong?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="心率" prop="xinlv">
							<el-input class="list_inp" v-model="form.xinlv" placeholder="心率"
                                type="text"
								:readonly="!isAdd||disabledForm.xinlv?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="步数" prop="bushu">
							<el-input class="list_inp" v-model="form.bushu" placeholder="步数"
                                type="text"
								:readonly="!isAdd||disabledForm.bushu?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="睡眠时长" prop="shuimianshizhang">
							<el-input class="list_inp" v-model="form.shuimianshizhang" placeholder="睡眠时长"
                                type="text"
								:readonly="!isAdd||disabledForm.shuimianshizhang?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="账号" prop="zhanghao">
							<el-select
								class="list_sel"
								:disabled="!isAdd||disabledForm.zhanghao?true:false"
								v-model="form.zhanghao" 
								placeholder="请选择账号"
								@change="zhanghaoChange">
								<el-option v-for="(item,index) in zhanghaoLists" :label="item" :value="item">
								</el-option>
							</el-select>
						</el-form-item>
					</el-col>
					<el-col :span="8">
						<el-form-item label="姓名" prop="xingming">
							<el-input class="list_inp" v-model="form.xingming" placeholder="姓名"
                                type="text"
								:readonly="!isAdd||disabledForm.xingming?true:false" />
						</el-form-item>
					</el-col>

					<el-col :span="8">
						<el-form-item label="记录时间" prop="jilushijian">
							<el-date-picker
								class="list_date"
								v-model="form.jilushijian"
								format="YYYY-MM-DD HH:mm:ss"
								value-format="YYYY-MM-DD HH:mm:ss"
								type="datetime"
								:readonly="!isAdd||disabledForm.jilushijian?true:false"
								placeholder="请选择记录时间" />
						</el-form-item>
					</el-col>

				</el-row>
			</el-form>
			<template #footer v-if="isAdd||type=='logistics'||type=='reply'">
				<span class="formModel_btn_box">
					<el-button class="cancel_btn" @click="closeClick">取消</el-button>
					<el-button class="confirm_btn" type="primary" @click="save"
						>
						提交
					</el-button>
				</span>
			</template>
		</el-dialog>
	</div>
</template>
<script setup>
	import {
		reactive,
		ref,
		getCurrentInstance,
		nextTick,
		computed,
		defineEmits
	} from 'vue'
    import {
        useStore
    } from 'vuex';
	const moment = window.moment
    const store = useStore()
    const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;	
	const emit = defineEmits(['formModelChange'])
    const isAdmin = localStorage.getItem('isAdmin')||context.$toolUtil.storageGet("sessionTable")=='users'
	//基础信息
	const tableName = 'gerenjiankangxinxi'
	const formName = '个人健康信息'
	//基础信息
	//form表单
	const form = ref({})
	const disabledForm = ref({
        yonghuzhanghao : false,
        yonghuxingming : false,
        xingbie : false,
        nianling : false,
        xuezhi : false,
        xuetang : false,
        xueya : false,
        maibo : false,
        tizhong : false,
        xinlv : false,
        bushu : false,
        shuimianshizhang : false,
        zhanghao : false,
        xingming : false,
        jilushijian : false,
	})
	const formVisible = ref(false)
	const isAdd = ref(false)
	const formTitle = ref('')
	const rules = ref({
		yonghuzhanghao: [
		],
		yonghuxingming: [
		],
		xingbie: [
		],
		nianling: [
		],
		xuezhi: [
		],
		xuetang: [
			{required: true,message: '请输入',trigger: 'blur'}, 
		],
		xueya: [
		],
		maibo: [
		],
		tizhong: [
		],
		xinlv: [
		],
		bushu: [
		],
		shuimianshizhang: [
		],
		zhanghao: [
		],
		xingming: [
		],
		jilushijian: [
		],
	})
	//表单验证
	
	const formRef = ref(null)
	const id = ref(0)
	const type = ref('')
	//账号列表
	const zhanghaoLists = ref([])
	//获取唯一标识
	const getUUID =()=> {
      return new Date().getTime();
    }
	//重置
	const resetForm = () => {
		form.value = {
			yonghuzhanghao: '',
			yonghuxingming: '',
			xingbie: '',
			nianling: '',
			xuezhi: '',
			xuetang: '',
			xueya: '',
			maibo: '',
			tizhong: '',
			xinlv: '',
			bushu: '',
			shuimianshizhang: '',
			zhanghao: '',
			xingming: '',
			jilushijian: '',

		}
	}
	//获取info
	const getInfo = ()=>{
		context?.$http({
			url: `${tableName}/info/${id.value}`,
			method: 'get'
		}).then(res => {
			let reg=new RegExp('../../../file','g')
			form.value = res.data.data
			formVisible.value = true
		})
	}
	const crossRow = ref('')
	const crossTable = ref('')
	const crossTips = ref('')
	const crossColumnName = ref('')
	const crossColumnValue = ref('')
	//初始化
	const init=(formId=null,formType='add',formNames='',row=null,table=null,statusColumnName=null,tips=null,statusColumnValue=null)=>{
		resetForm()
			form.value.jilushijian = context?.$toolUtil.getCurDateTime()
		if(formId){
			id.value = formId
			type.value = formType
		}
		if(formType == 'add'){
			isAdd.value = true
			formTitle.value = '新增' + formName
			formVisible.value = true
		}else if(formType == 'info'){
			isAdd.value = false
			formTitle.value = '查看' + formName
			getInfo()
		}else if(formType == 'edit'){
			isAdd.value = true
			formTitle.value = '修改' + formName
			getInfo()
		}
		else if(formType == 'cross'){
			isAdd.value = true
			formTitle.value = formNames
			// getInfo()
			for(let x in row){
				if(x=='yonghuzhanghao'){
					form.value.yonghuzhanghao = row[x];
					disabledForm.value.yonghuzhanghao = true;
					continue;
				}
				if(x=='yonghuxingming'){
					form.value.yonghuxingming = row[x];
					disabledForm.value.yonghuxingming = true;
					continue;
				}
				if(x=='xingbie'){
					form.value.xingbie = row[x];
					disabledForm.value.xingbie = true;
					continue;
				}
				if(x=='nianling'){
					form.value.nianling = row[x];
					disabledForm.value.nianling = true;
					continue;
				}
				if(x=='xuezhi'){
					form.value.xuezhi = row[x];
					disabledForm.value.xuezhi = true;
					continue;
				}
				if(x=='xuetang'){
					form.value.xuetang = row[x];
					disabledForm.value.xuetang = true;
					continue;
				}
				if(x=='xueya'){
					form.value.xueya = row[x];
					disabledForm.value.xueya = true;
					continue;
				}
				if(x=='maibo'){
					form.value.maibo = row[x];
					disabledForm.value.maibo = true;
					continue;
				}
				if(x=='tizhong'){
					form.value.tizhong = row[x];
					disabledForm.value.tizhong = true;
					continue;
				}
				if(x=='xinlv'){
					form.value.xinlv = row[x];
					disabledForm.value.xinlv = true;
					continue;
				}
				if(x=='bushu'){
					form.value.bushu = row[x];
					disabledForm.value.bushu = true;
					continue;
				}
				if(x=='shuimianshizhang'){
					form.value.shuimianshizhang = row[x];
					disabledForm.value.shuimianshizhang = true;
					continue;
				}
				if(x=='zhanghao'){
					form.value.zhanghao = row[x];
					disabledForm.value.zhanghao = true;
					continue;
				}
				if(x=='xingming'){
					form.value.xingming = row[x];
					disabledForm.value.xingming = true;
					continue;
				}
				if(x=='jilushijian'){
					form.value.jilushijian = row[x];
					disabledForm.value.jilushijian = true;
					continue;
				}
			}
			if(row){
				crossRow.value = row
			}
			if(table){
				crossTable.value = table
			}
			if(tips){
				crossTips.value = tips
			}
			if(statusColumnName){
				crossColumnName.value = statusColumnName
			}
			if(statusColumnValue){
				crossColumnValue.value = statusColumnValue
			}
			formVisible.value = true
		}
		context?.$http({
			url: `${context?.$toolUtil.storageGet('sessionTable')}/session`,
			method: 'get'
		}).then(res => {
			var json = res.data.data
			if(json.hasOwnProperty('zhanghao')&& context?.$toolUtil.storageGet("sessionTable")!="users"){
				form.value.zhanghao = json.zhanghao
				disabledForm.value.zhanghao = true;
			}
			if(json.hasOwnProperty('xingming')&& context?.$toolUtil.storageGet("sessionTable")!="users"){
				form.value.xingming = json.xingming
				disabledForm.value.xingming = true;
			}
		})
		context?.$http({
			url: `option/yisheng/zhanghao`,
			method: 'get',
		}).then(res=>{
			zhanghaoLists.value = res.data.data
		})
		//由上级字段带出不可改
		disabledForm.value.xingming = true;
	}
	//初始化
	//声明父级调用
	defineExpose({
		init
	})
	//关闭
	const closeClick = () => {
		formVisible.value = false
	}
	const zhanghaoChange=()=>{
		context?.$http({
			url: `follow/yisheng/zhanghao?columnValue=` + form.value.zhanghao,
			method: 'get'
		}).then(res=>{
			if(res.data.data.xingming){
				form.value.xingming = res.data.data.xingming
			}
		})
	}
	//富文本
	const editorChange = (e,name) =>{
		form.value[name] = e
	}
	//提交
	const save= async ()=>{
		var table = crossTable.value
		var objcross = JSON.parse(JSON.stringify(crossRow.value))
		let crossUserId = ''
		let crossRefId = ''
		let crossOptNum = ''
		formRef.value.validate(async (valid)=>{
			if(valid){
				if(type.value == 'cross'){
					if(crossColumnName.value!=''){
						if(!crossColumnName.value.startsWith('[')){
							for(let o in objcross){
								if(o == crossColumnName.value){
									objcross[o] = crossColumnValue.value
								}
							}
							//修改跨表数据
							await changeCrossData(objcross)
						}else{
							crossUserId = user.value.id
							crossRefId = objcross['id']
							crossOptNum = crossColumnName.value.replace(/\[/,"").replace(/\]/,"")
						}
					}
				}
				if(crossUserId&&crossRefId){
					form.value.crossuserid = crossUserId
					form.value.crossrefid = crossRefId
					let params = {
						page: 1,
						limit: 1000, 
						crossuserid:form.value.crossuserid,
						crossrefid:form.value.crossrefid,
					}
					context?.$http({
						url: `${tableName}/page`,
						method: 'get', 
						params: params 
					}).then(async (res)=>{
						if(res.data.data.total>=crossOptNum){
							context?.$toolUtil.message(`${crossTips.value}`,'error')
							return false
						}else{
							context?.$http({
								url: `${tableName}/${!form.value.id ? "save" : "update"}`,
								method: 'post', 
								data: form.value 
							}).then(async res=>{
								emit('formModelChange')
								context?.$toolUtil.message(`操作成功`,'success')
                                formVisible.value = false
							})
						}
					})
				}else{
					context?.$http({
						url: `${tableName}/${!form.value.id ? "save" : "update"}`,
						method: 'post', 
						data: form.value 
					}).then(async (res)=>{
						emit('formModelChange')
						context?.$toolUtil.message(`操作成功`,'success')
                        formVisible.value = false
					})
				}
			}else{
                context.$message.error('请完善信息')
            }
		})
	}
	//修改跨表数据
	const changeCrossData = async (row,key)=>{
        if(type.value == 'cross'){
			let data = row
			if(key){	//如果有指定key，则只更新key属性
				data = {
					id:row.id,
				}
				data[key] = row[key]
			}
            await context?.$http({
                url: `${crossTable.value}/update`,
                method: 'post',
                data: data
            }).then(res=>{})
        }
	}
</script>
<style lang="scss" scoped>
</style>
