<template>
	<div class="edit_view">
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
		<el-form ref="formRef" :model="form" class="add_form" label-width="120px" :rules="rules">
			<el-row>
				<el-col :span="12">
					<el-form-item label="患者ID" prop="huanzhe">
						<el-input class="list_inp"
                                  v-model="form.huanzhe"
                                  placeholder="患者ID"
                                  type="text"
							      :readonly="!isAdd||disabledForm.huanzhe?true:false" />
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
					<el-form-item label="身高(cm)" prop="shengao">
						<el-input class="list_inp"
                                  v-model="form.shengao"
                                  placeholder="身高(cm)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.shengao?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="体重(kg）" prop="tizhong">
						<el-input class="list_inp"
                                  v-model="form.tizhong"
                                  placeholder="体重(kg）"
                                  type="text"
							      :readonly="!isAdd||disabledForm.tizhong?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="血压收缩压(mmHg)" prop="xueyashousuoya">
						<el-input class="list_inp"
                                  v-model="form.xueyashousuoya"
                                  placeholder="血压收缩压(mmHg)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xueyashousuoya?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="血压舒张压(mmHg)" prop="xueyashuzhangya">
						<el-input class="list_inp"
                                  v-model="form.xueyashuzhangya"
                                  placeholder="血压舒张压(mmHg)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xueyashuzhangya?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="心率(次/分钟)" prop="xinlv">
						<el-input class="list_inp"
                                  v-model.number="form.xinlv"
                                  placeholder="心率(次/分钟)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xinlv?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="血糖值(mmol/L)" prop="xuetangzhi">
						<el-input class="list_inp"
                                  v-model.number="form.xuetangzhi"
                                  placeholder="血糖值(mmol/L)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xuetangzhi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="胆固醇(mg/dL)" prop="danguchun">
						<el-input class="list_inp"
                                  v-model.number="form.danguchun"
                                  placeholder="胆固醇(mg/dL)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.danguchun?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="就诊科室" prop="jiuzhenkeshi">
						<el-input class="list_inp"
                                  v-model="form.jiuzhenkeshi"
                                  placeholder="就诊科室"
                                  type="text"
							      :readonly="!isAdd||disabledForm.jiuzhenkeshi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="就诊类型" prop="jiuzhenleixing">
						<el-input class="list_inp"
                                  v-model="form.jiuzhenleixing"
                                  placeholder="就诊类型"
                                  type="text"
							      :readonly="!isAdd||disabledForm.jiuzhenleixing?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="疾病类型" prop="jibingleixing">
						<el-input class="list_inp"
                                  v-model="form.jibingleixing"
                                  placeholder="疾病类型"
                                  type="text"
							      :readonly="!isAdd||disabledForm.jibingleixing?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="吸烟史" prop="xiyanshi">
						<el-input class="list_inp"
                                  v-model="form.xiyanshi"
                                  placeholder="吸烟史"
                                  type="text"
							      :readonly="!isAdd||disabledForm.xiyanshi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="饮酒史" prop="yinjiushi">
						<el-input class="list_inp"
                                  v-model="form.yinjiushi"
                                  placeholder="饮酒史"
                                  type="text"
							      :readonly="!isAdd||disabledForm.yinjiushi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="运动频率" prop="yundongpinlv">
						<el-input class="list_inp"
                                  v-model="form.yundongpinlv"
                                  placeholder="运动频率"
                                  type="text"
							      :readonly="!isAdd||disabledForm.yundongpinlv?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="睡眠时长(小时/天)" prop="shuimianshizhang">
						<el-input class="list_inp"
                                  v-model="form.shuimianshizhang"
                                  placeholder="睡眠时长(小时/天)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.shuimianshizhang?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="过敏史" prop="guominshi">
						<el-input class="list_inp"
                                  v-model="form.guominshi"
                                  placeholder="过敏史"
                                  type="text"
							      :readonly="!isAdd||disabledForm.guominshi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="家族病史" prop="jiazubingshi">
						<el-input class="list_inp"
                                  v-model="form.jiazubingshi"
                                  placeholder="家族病史"
                                  type="text"
							      :readonly="!isAdd||disabledForm.jiazubingshi?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="医疗费用(元)" prop="yiliaofeiyong">
						<el-input class="list_inp"
                                  v-model="form.yiliaofeiyong"
                                  placeholder="医疗费用(元)"
                                  type="text"
							      :readonly="!isAdd||disabledForm.yiliaofeiyong?true:false" />
					</el-form-item>
				</el-col>

				<el-col :span="12">
					<el-form-item label="康复评分" prop="kangfupingfen">
						<el-input class="list_inp"
                                  v-model.number="form.kangfupingfen"
                                  placeholder="康复评分"
                                  type="number"
							      :readonly="!isAdd||disabledForm.kangfupingfen?true:false" />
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
	const tableName = 'jiankangshuju'
	const formName = '健康数据'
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
		huanzhe: '',
		xingming: '',
		xingbie: '',
		nianling: '',
		shengao: '',
		tizhong: '',
		xueyashousuoya: '',
		xueyashuzhangya: '',
		xinlv: 0,
		xuetangzhi: 0,
		danguchun: 0,
		jiuzhenkeshi: '',
		jiuzhenleixing: '',
		jibingleixing: '',
		xiyanshi: '',
		yinjiushi: '',
		yundongpinlv: '',
		shuimianshizhang: '',
		guominshi: '',
		jiazubingshi: '',
		yiliaofeiyong: '',
		kangfupingfen: 0,
	})
	const formRef = ref(null)
	const id = ref(0)
	const type = ref('')
	const disabledForm = ref({
		huanzhe : false,
		xingming : false,
		xingbie : false,
		nianling : false,
		shengao : false,
		tizhong : false,
		xueyashousuoya : false,
		xueyashuzhangya : false,
		xinlv : false,
		xuetangzhi : false,
		danguchun : false,
		jiuzhenkeshi : false,
		jiuzhenleixing : false,
		jibingleixing : false,
		xiyanshi : false,
		yinjiushi : false,
		yundongpinlv : false,
		shuimianshizhang : false,
		guominshi : false,
		jiazubingshi : false,
		yiliaofeiyong : false,
		kangfupingfen : false,
	})
	const isAdd = ref(false)
	//表单验证
	const rules = ref({
		huanzhe: [
		],
		xingming: [
		],
		xingbie: [
		],
		nianling: [
		],
		shengao: [
		],
		tizhong: [
		],
		xueyashousuoya: [
		],
		xueyashuzhangya: [
		],
		xinlv: [
			{ validator: context.$toolUtil.validator.intNumber, trigger: 'blur' },
		],
		xuetangzhi: [
			{ validator: context.$toolUtil.validator.intNumber, trigger: 'blur' },
		],
		danguchun: [
			{ validator: context.$toolUtil.validator.intNumber, trigger: 'blur' },
		],
		jiuzhenkeshi: [
		],
		jiuzhenleixing: [
		],
		jibingleixing: [
		],
		xiyanshi: [
		],
		yinjiushi: [
		],
		yundongpinlv: [
		],
		shuimianshizhang: [
		],
		guominshi: [
		],
		jiazubingshi: [
		],
		yiliaofeiyong: [
		],
		kangfupingfen: [
			{ validator: context.$toolUtil.validator.number, trigger: 'blur' },
		],
	})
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
				if(x=='huanzhe'){
					form.value.huanzhe = row[x];
					disabledForm.value.huanzhe = true;
					continue;
				}
				if(x=='xingming'){
					form.value.xingming = row[x];
					disabledForm.value.xingming = true;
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
				if(x=='shengao'){
					form.value.shengao = row[x];
					disabledForm.value.shengao = true;
					continue;
				}
				if(x=='tizhong'){
					form.value.tizhong = row[x];
					disabledForm.value.tizhong = true;
					continue;
				}
				if(x=='xueyashousuoya'){
					form.value.xueyashousuoya = row[x];
					disabledForm.value.xueyashousuoya = true;
					continue;
				}
				if(x=='xueyashuzhangya'){
					form.value.xueyashuzhangya = row[x];
					disabledForm.value.xueyashuzhangya = true;
					continue;
				}
				if(x=='xinlv'){
					form.value.xinlv = row[x];
					disabledForm.value.xinlv = true;
					continue;
				}
				if(x=='xuetangzhi'){
					form.value.xuetangzhi = row[x];
					disabledForm.value.xuetangzhi = true;
					continue;
				}
				if(x=='danguchun'){
					form.value.danguchun = row[x];
					disabledForm.value.danguchun = true;
					continue;
				}
				if(x=='jiuzhenkeshi'){
					form.value.jiuzhenkeshi = row[x];
					disabledForm.value.jiuzhenkeshi = true;
					continue;
				}
				if(x=='jiuzhenleixing'){
					form.value.jiuzhenleixing = row[x];
					disabledForm.value.jiuzhenleixing = true;
					continue;
				}
				if(x=='jibingleixing'){
					form.value.jibingleixing = row[x];
					disabledForm.value.jibingleixing = true;
					continue;
				}
				if(x=='xiyanshi'){
					form.value.xiyanshi = row[x];
					disabledForm.value.xiyanshi = true;
					continue;
				}
				if(x=='yinjiushi'){
					form.value.yinjiushi = row[x];
					disabledForm.value.yinjiushi = true;
					continue;
				}
				if(x=='yundongpinlv'){
					form.value.yundongpinlv = row[x];
					disabledForm.value.yundongpinlv = true;
					continue;
				}
				if(x=='shuimianshizhang'){
					form.value.shuimianshizhang = row[x];
					disabledForm.value.shuimianshizhang = true;
					continue;
				}
				if(x=='guominshi'){
					form.value.guominshi = row[x];
					disabledForm.value.guominshi = true;
					continue;
				}
				if(x=='jiazubingshi'){
					form.value.jiazubingshi = row[x];
					disabledForm.value.jiazubingshi = true;
					continue;
				}
				if(x=='yiliaofeiyong'){
					form.value.yiliaofeiyong = row[x];
					disabledForm.value.yiliaofeiyong = true;
					continue;
				}
				if(x=='kangfupingfen'){
					form.value.kangfupingfen = row[x];
					disabledForm.value.kangfupingfen = true;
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
            if (localStorage.getItem('autoSave')) {
                localStorage.removeItem('autoSave')
                save()
            }
		})
	}
	//初始化
	//取消
	const backClick = () => {
		router.go(-1)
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
                        context?.$toolUtil.message(`操作成功`,'success')
                        router.go(-1)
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
.back_view {
    position: absolute;
    right: 7%;
    top: 20px;
}
.back_btn {
    padding: 8px 16px;
    font-size: 14px;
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










</style>