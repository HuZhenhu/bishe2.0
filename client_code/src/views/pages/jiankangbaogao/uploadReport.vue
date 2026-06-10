<template>
    <div class="edit_view">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb" :to="{ path: '/index/jiankangbaogaoList' }">健康报告</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb">上传报告</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
        </div>
		<el-form ref="formRef" :model="form" class="add_form" label-width="140px" :rules="rules">
			<el-row>
                <el-col :span="24">
                    <el-divider content-position="left">患者信息</el-divider>
                </el-col>
				<el-col :span="12">
					<el-form-item label="患者账号" prop="yonghuzhanghao">
						<el-select
                            filterable
                            remote
                            reserve-keyword
                            placeholder="请输入患者姓名或账号搜索"
                            :remote-method="searchPatients"
                            :loading="patientLoading"
                            v-model="form.yonghuzhanghao"
                            style="width:100%;"
                            @change="yonghuzhanghaoChange">
							<el-option
                                v-for="patient in patientOptions"
                                :key="patient.yonghuzhanghao"
                                :label="`${patient.yonghuxingming} (${patient.yonghuzhanghao})`"
                                :value="patient.yonghuzhanghao"
                            >
                                <div style="display:flex;justify-content:space-between;">
                                    <span>{{ patient.yonghuxingming }}</span>
                                    <span style="color:#999;font-size:12px;">{{ patient.yonghuzhanghao }}</span>
                                </div>
                            </el-option>
						</el-select>
					</el-form-item>
				</el-col>
				<el-col :span="12">
					<el-form-item label="患者姓名" prop="yonghuxingming">
						<el-input class="list_inp" v-model="form.yonghuxingming" placeholder="患者姓名" readonly />
					</el-form-item>
				</el-col>
				<el-col :span="12">
					<el-form-item label="年龄" prop="nianling">
						<el-input class="list_inp" v-model="form.nianling" placeholder="年龄" readonly />
					</el-form-item>
				</el-col>
                <el-col :span="12">
                    <el-form-item label="报告编号" prop="baogaobianhao">
                        <el-input class="list_inp" v-model="form.baogaobianhao" placeholder="报告编号" readonly />
                    </el-form-item>
                </el-col>

                <el-col :span="24">
                    <el-divider content-position="left">报告信息</el-divider>
                </el-col>

				<el-col :span="12">
					<el-form-item label="报告附件" prop="baogaofujian">
						<uploads
							type="file"
							action="file/upload"
							tip="请上传报告附件（支持 PDF、Word、图片格式）"
							:limit="1"
							:fileUrls="form.baogaofujian ? form.baogaofujian : ''"
							@change="baogaofujianUploadSuccess"
							style="width: 100%;text-align: left;">
						</uploads>
					</el-form-item>
				</el-col>
				<el-col :span="12">
					<el-form-item label="风险等级" prop="fengxiandengji">
						<el-select
							v-model="form.fengxiandengji"
							placeholder="请选择风险等级"
							style="width:100%;">
							<el-option label="高" value="高" />
							<el-option label="中" value="中" />
							<el-option label="低" value="低" />
						</el-select>
					</el-form-item>
				</el-col>
				<el-col :span="12">
					<el-form-item label="发布时间" prop="fabushijian">
						<el-date-picker
							v-model="form.fabushijian"
							format="YYYY-MM-DD HH:mm:ss"
							value-format="YYYY-MM-DD HH:mm:ss"
							type="datetime"
							style="width:100%;"
							placeholder="请选择发布时间" />
					</el-form-item>
				</el-col>
				<el-col :span="24">
					<el-form-item label="健康建议" prop="jiankangjianyi">
						<editor
							class="list_editor"
							:value="form.jiankangjianyi"
							placeholder="请输入健康建议"
							@change="(e) => editorChange(e, 'jiankangjianyi')">
						</editor>
					</el-form-item>
				</el-col>
			</el-row>
			<div class="formModel_btn_box">
				<el-button class="formModel_cancel" @click="backClick">取消</el-button>
				<el-button class="formModel_confirm" @click="save" type="success">保存</el-button>
			</div>
		</el-form>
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
    useRouter
} from 'vue-router';
import {
    useStore
} from 'vuex';

const store = useStore()
const user = computed(() => store.getters['user/session'])
const context = getCurrentInstance()?.appContext.config.globalProperties
const router = useRouter()

const tableName = 'jiankangbaogao'
const formName = '健康报告'

const formRef = ref(null)
const form = ref({
    baogaobianhao: '',
    yonghuzhanghao: '',
    yonghuxingming: '',
    nianling: '',
    baogaofujian: '',
    zhanghao: '',
    fengxiandengji: '',
    jiankangjianyi: '',
    fabushijian: ''
})

const patientLoading = ref(false)
const patientOptions = ref([])

const rules = {
    yonghuzhanghao: [
        { required: true, message: '请选择患者', trigger: 'change' }
    ],
    baogaofujian: [
        { required: true, message: '请上传报告附件', trigger: 'change' }
    ],
    fengxiandengji: [
        { required: true, message: '请选择风险等级', trigger: 'change' }
    ]
}

const getUUID = () => {
    return new Date().getTime().toString(36) + Math.random().toString(36).substr(2)
}

const searchPatients = async (query) => {
    if (!query.trim()) {
        patientOptions.value = []
        return
    }

    const token = context?.$toolUtil.storageGet('frontToken')
    if (!token) {
        context?.$message.warning('请先登录')
        return
    }

    patientLoading.value = true
    try {
        const response = await context?.$http.post('jiankangshuju/search_patients', {
            searchField: 'xingming',
            searchValue: query,
            page: 1,
            limit: 20
        })

        if (response.data.code === 0) {
            patientOptions.value = (response.data.data.list || []).map(item => ({
                ...item,
                yonghuzhanghao: item.huanzhe,
                yonghuxingming: item.xingming
            }))
        } else {
            patientOptions.value = []
        }
    } catch (error) {
        console.error('搜索患者失败:', error)
        context?.$message.error('搜索患者失败')
        patientOptions.value = []
    } finally {
        patientLoading.value = false
    }
}

const yonghuzhanghaoChange = () => {
    const patient = patientOptions.value.find(p => p.yonghuzhanghao === form.value.yonghuzhanghao)
    if (patient) {
        form.value.yonghuxingming = patient.xingming
        form.value.nianling = patient.nianling
    }
}

const baogaofujianUploadSuccess = (e) => {
    form.value.baogaofujian = e
}

const editorChange = (e, name) => {
    form.value[name] = e
}

const backClick = () => {
    router.go(-1)
}

const save = () => {
    if (form.value.baogaofujian) {
        form.value.baogaofujian = form.value.baogaofujian.replace(new RegExp(context?.$config.url, 'g'), '')
    }

    formRef.value.validate(async (valid) => {
        if (valid) {
            context?.$http({
                url: `${tableName}/save`,
                method: 'post',
                data: form.value
            }).then(async (res) => {
                if (res.data.code === 0) {
                    context?.$toolUtil.message('上传成功', 'success')
                    router.push('/index/jiankangbaogaoList')
                } else {
                    context?.$toolUtil.message(res.data.msg || '上传失败', 'error')
                }
            })
        }
    })
}

onMounted(() => {
    form.value.baogaobianhao = 'BG' + getUUID().toUpperCase()
    form.value.fabushijian = context?.$toolUtil.getCurDateTime()

    if (context?.$toolUtil.storageGet('frontSessionTable') === 'yisheng') {
        context?.$http({
            url: 'yisheng/session',
            method: 'get'
        }).then(res => {
            if (res.data.data && res.data.data.zhanghao) {
                form.value.zhanghao = res.data.data.zhanghao
            }
        })
    }
})
</script>

<style lang="scss" scoped>
.edit_view {
    width: 100%;
    padding: 0 7%;
    margin: 0 auto;
    position: relative;
    font-size: 16px;
    color: #666;
}

.add_form {
    width: 100%;
    margin: 30px auto;
    background: #FFFFFF;
    padding: 50px 100px;
    border-radius: 0px 0px 0px 0px;
    border: 1px solid #A8A8A8;
}

.edit_view .add_form .el-form-item {
    margin: 0px 0px 20px;
    display: flex;
}

.edit_view .add_form .el-form-item .el-form-item__label {
    width: 150px;
    background: none;
    text-align: right;
    display: block;
    font-size: 16px;
    color: #585858;
    font-weight: 500;
}

.edit_view .add_form .el-form-item .el-form-item__content {
    display: flex;
    justify-content: flex-start;
    align-items: center;
    flex-wrap: wrap;
    width: calc(100% - 120px);
}

.edit_view .list_inp .el-input__wrapper {
    height: 36px;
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

.formModel_btn_box {
    margin-top: 30px;
    text-align: center;
}

.formModel_confirm {
    padding: 10px 30px;
    font-size: 14px;
}

.formModel_cancel {
    padding: 10px 30px;
    font-size: 14px;
    margin-right: 20px;
}

.list_editor {
    width: 100%;
    min-height: 200px;
}

:deep(.el-divider--horizontal) {
    margin: 20px 0;
}
</style>
