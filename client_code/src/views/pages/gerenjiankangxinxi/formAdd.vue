<template>
	<div class="edit_view">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb" v-for="(item,index) in breadList" :key="index">{{item.name}}</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
        </div>
		<el-form ref="formRef" :model="form" class="add_form" label-width="120px" :rules="rules">
			<el-row>
				<el-col :span="12">
					<el-form-item label="用户账号" prop="yonghuzhanghao">
						<el-input class="list_inp"
                                  v-model="form.yonghuzhanghao"
                                  placeholder="用户账号"
                                  type="text"
							      :readonly="!isAdd||disabledForm.yonghuzhanghao?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="用户姓名" prop="yonghuxingming">
						<el-input class="list_inp"
                                  v-model="form.yonghuxingming"
                                  placeholder="用户姓名"
                                  type="text"
							      :readonly="!isAdd||disabledForm.yonghuxingming?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="性别" prop="xingbie">
						<el-input class="list_inp"
                                  v-model="form.xingbie"
                                  placeholder="性别"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xingbie?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="年龄" prop="nianling">
						<el-input class="list_inp"
                                  v-model="form.nianling"
                                  placeholder="年龄"
                                  type="text"
							      :readonly="!isAdd||disabledForm.nianling?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="血脂" prop="xuezhi">
						<el-input class="list_inp"
                                  v-model="form.xuezhi"
                                  placeholder="血脂"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xuezhi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="血糖" prop="xuetang">
						<el-input class="list_inp"
                                  v-model="form.xuetang"
                                  placeholder="血糖"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xuetang?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="血压" prop="xueya">
						<el-input class="list_inp"
                                  v-model="form.xueya"
                                  placeholder="血压"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xueya?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="脉搏" prop="maibo">
						<el-input class="list_inp"
                                  v-model="form.maibo"
                                  placeholder="脉搏"
                                  type="text"
							      :readonly="!isAdd||disabledForm.maibo?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="体重" prop="tizhong">
						<el-input class="list_inp"
                                  v-model="form.tizhong"
                                  placeholder="体重"
                                  type="text"
							      :readonly="!isAdd||disabledForm.tizhong?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="心率" prop="xinlv">
						<el-input class="list_inp"
                                  v-model="form.xinlv"
                                  placeholder="心率"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xinlv?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="步数" prop="bushu">
						<el-input class="list_inp"
                                  v-model="form.bushu"
                                  placeholder="步数"
                                  type="text"
							      :readonly="!isAdd||disabledForm.bushu?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="睡眠时长" prop="shuimianshizhang">
						<el-input class="list_inp"
                                  v-model="form.shuimianshizhang"
                                  placeholder="睡眠时长"
                                  type="text"
							      :readonly="!isAdd||disabledForm.shuimianshizhang?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="账号" prop="zhanghao">
						<el-select
							class="list_sel"
							:disabled="!isAdd||disabledForm.zhanghao?true:false"
							v-model="form.zhanghao" 
							placeholder="请选择账号"
							style="width:100%;"
							@change="zhanghaoChange">
							<el-option v-for="(item,index) in zhanghaoLists" :label="item" :value="item">
							</el-option>
						</el-select>
					</el-form-item>
				</el-col>
				<el-col :span="12">
					<el-form-item label="姓名" prop="xingming">
						<el-input class="list_inp"
                                  v-model="form.xingming"
                                  placeholder="姓名"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xingming?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="记录时间" prop="jilushijian">
						<el-date-picker
							class="list_date"
							v-model="form.jilushijian"
							format="YYYY-MM-DD HH:mm:ss"
							value-format="YYYY-MM-DD HH:mm:ss"
							type="datetime"
							style="width:100%;"
							:readonly="!isAdd||disabledForm.jilushijian?true:false"
							placeholder="请选择记录时间" />
					</el-form-item>
				</el-col>
			</el-row>
			<div class="formModel_btn_box">
				<el-button class="formModel_cancel" @click="backClick">取消</el-button>
				<el-button class="formModel_confirm"
                           @click="save"
                           type="success"
				>
					保存
				</el-button>
			</div>
		</el-form>
	</div>
</template>
<script setup>
	import {
		ref,
		getCurrentInstance,
		watch,
		onUnmounted,
		onMounted,
		nextTick,
		computed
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
    const moment = window.moment
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const route = useRoute()
	const router = useRouter()
	//基础信息
	const tableName = 'gerenjiankangxinxi'
	const formName = '个人健康信息'
	//基础信息
	const breadList = ref([{
		name: formName
	}])
	//获取唯一标识
	const getUUID =()=> {
      return new Date().getTime();
    }
	//form表单
	const form = ref({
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
	})
	const formRef = ref(null)
	const id = ref(0)
	const type = ref('')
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
	const isAdd = ref(false)
	//表单验证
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
	//账号列表
	const zhanghaoLists = ref([])
	//获取info
	const getInfo = ()=>{
		context?.$http({
			url: `${tableName}/info/${id.value}`,
			method: 'get'
		}).then(res => {
			let reg=new RegExp('../../../file','g')
			form.value = res.data.data
		})
	}
	const crossRow = ref('')
	const crossTable = ref('')
	const crossTips = ref('')
	const crossColumnName = ref('')
	const crossColumnValue = ref('')
	//初始化
	const init = (formId=null,formType='add',formNames='',row=null,table=null,statusColumnName=null,tips=null,statusColumnValue=null) => {
        form.value.jilushijian = context?.$toolUtil.getCurDateTime()
		if(formId){
			id.value = formId
			type.value = formType
		}
		if(formType == 'add'){
			isAdd.value = true
		}else if(formType == 'info'){
			isAdd.value = false
			getInfo()
		}else if(formType == 'edit'){
			isAdd.value = true
			getInfo()
		}
		else if(formType == 'cross'){
			isAdd.value = true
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
		}
		context?.$http({
			url: `${context?.$toolUtil.storageGet('frontSessionTable')}/session`,
			method: 'get'
		}).then(res => {
			var json = res.data.data
			var sessionTable = context?.$toolUtil.storageGet("frontSessionTable")
			if(sessionTable != "users"){
				// 用户端自动填充个人信息
				if(json.yonghuzhanghao){
					form.value.yonghuzhanghao = json.yonghuzhanghao
					disabledForm.value.yonghuzhanghao = true
				}
				if(json.yonghuxingming){
					form.value.yonghuxingming = json.yonghuxingming
					disabledForm.value.yonghuxingming = true
				}
				if(json.xingbie){
					form.value.xingbie = json.xingbie
					disabledForm.value.xingbie = true
				}
				if(json.nianling){
					form.value.nianling = json.nianling
					disabledForm.value.nianling = true
				}
				// 医生端自动填充上传账号
				if(json.zhanghao){
					form.value.zhanghao = json.zhanghao
					disabledForm.value.zhanghao = true
				}
				if(json.xingming){
					form.value.xingming = json.xingming
					disabledForm.value.xingming = true
				}
			}
            if (localStorage.getItem('autoSave')) {
                localStorage.removeItem('autoSave')
                save()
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
	//取消
	const backClick = () => {
		router.go(-1)
	}
	//账号回调
	const zhanghaoChange=()=>{
		context?.$http({
			url: `follow/yisheng/zhanghao?columnValue=` + form.value.zhanghao,
			method: 'get'
		}).then(res=>{
			//带出姓名字段
			if(res.data.data.xingming){
				form.value.xingming = res.data.data.xingming
			}
		})
	}
	//提交
	const save=()=>{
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
                            crossUserId = context?.$toolUtil.storageGet('userid')
                            crossRefId = objcross['id']
                            crossOptNum = crossColumnName.value.replace(/\[/,"").replace(/\]/,"")
                        }
                    }
                }
				if(crossUserId&&crossRefId){    //限制用户操作次数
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
							}).then(async (res)=>{
                                context?.$toolUtil.message(`操作成功`,'success')
                                router.go(-1)
							})
						}
					})
				}else{
					context?.$http({
						url: `${tableName}/${!form.value.id ? "save" : "update"}`,
						method: 'post',
						data: form.value
					}).then(async (res)=>{
						if(res.data.code != 0){
							context?.$toolUtil.message(res.data.msg || '保存失败','error')
							return
						}
						context?.$toolUtil.message(`操作成功`,'success')
						router.go(-1)
					}).catch(err=>{
						context?.$toolUtil.message('请求失败，请重试','error')
					})
				}
			}
		})
	}
	//修改跨表数据
	const changeCrossData=(row,key)=>{
        if(type.value == 'cross'){
            let data = row
            if(key){	//如果有指定key，则只更新key属性
                data = {
                    id:row.id,
                }
                data[key] = row[key]
            }
            context?.$http({
                url: `${crossTable.value}/update`,
                method: 'post',
                data: data
            }).then(res=>{})
        }
	}
	onMounted(()=>{
		type.value = route.query.type?route.query.type:'add'
		let row = null
		let table = null
		let statusColumnName = null
		let tips = null
		let statusColumnValue = null
		if(type.value == 'cross'){
			row = context?.$toolUtil.storageGet('crossObj')?JSON.parse(context?.$toolUtil.storageGet('crossObj')):{}
			table = context?.$toolUtil.storageGet('crossTable')
			statusColumnName = context?.$toolUtil.storageGet('crossStatusColumnName')
			tips = context?.$toolUtil.storageGet('crossTips')
			statusColumnValue = context?.$toolUtil.storageGet('crossStatusColumnValue')
		}
		init(route.query.id?route.query.id:null, type.value,'', row, table, statusColumnName, tips, statusColumnValue)
	})
    onUnmounted(()=>{
        Object.keys(localStorage).map(item=>{
            if(item.startsWith('cross')){
                localStorage.removeItem(item)
            }
        })
    })
</script>
<style lang="scss" scoped>
.back_view {
    position: absolute;
    right: 7%;
    top: 20px;
}
.back_btn {
    padding: 8px 16px;
    font-size: 14px;
}
</style>
<style lang="scss">
.edit_view {
    width: 100%;
    padding: 0 7%;
    margin: 0 auto;
    position: relative;
    font-size:16px;
    color:#666;
}
.edit_view .add_form{
    width: 100%;
    margin: 30px auto;
    background: #FFFFFF;
    padding: 50px 100px;
    border-radius: 0px 0px 0px 0px;
border: 1px solid #A8A8A8;
}
.edit_view .add_form .el-form-item{
    margin: 0px 0px 20px;
    display: flex;
}
.edit_view .add_form .el-form-item .el-form-item__label{
    width: 150px;
    background: none;
    text-align: right;
    display: block;
    font-size: 16px;
    color: #585858;
    font-weight: 500;
}
.edit_view .add_form .el-form-item .el-form-item__content{
    display: flex;
    justify-content: flex-start;
    align-items: center;
    flex-wrap: wrap;
    width: calc(100% - 120px);
}
.edit_view .list_inp .el-input__wrapper{
    height: 36px;
}

.edit_view .add_form .el-form-item .el-form-item__content .list_sel{
    line-height: 36px;
    
    box-sizing: border-box;
    width: calc(100% - 120px);
    padding: 0px 10px;
    border-radius: 0px;
    background: rgb(255, 255, 255);
    font-size: 16px;
}

.edit_view .list_date{
    line-height: 36px;
}








.back_view {
    position: absolute;
    right: 7%;
    top: 20px;
}
.back_btn {
    padding: 8px 16px;
    font-size: 14px;
}
</style>