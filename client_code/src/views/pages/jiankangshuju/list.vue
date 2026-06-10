<template>
    <div class="list-page">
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

        <!-- 搜索卡片 -->
        <div class="search-card">
            <div class="search-header">
                <i class="el-icon-search"></i>
                <span>数据筛选</span>
            </div>
            <div class="search-form">
                <div class="search-row">
                    <div class="search-item">
                        <label>患者ID</label>
                        <el-input class="search_inp" v-model="searchQuery.huanzhe" placeholder="患者ID" clearable></el-input>
                    </div>
                    <div class="search-item">
                        <label>姓名</label>
                        <el-input class="search_inp" v-model="searchQuery.xingming" placeholder="姓名" clearable></el-input>
                    </div>
                    <div class="search-item">
                        <label>就诊科室</label>
                        <el-input class="search_inp" v-model="searchQuery.jiuzhenkeshi" placeholder="就诊科室" clearable></el-input>
                    </div>
                    <div class="search-item">
                        <label>疾病类型</label>
                        <el-input class="search_inp" v-model="searchQuery.jibingleixing" placeholder="疾病类型" clearable></el-input>
                    </div>
                </div>
                <div class="search-actions">
                    <el-button class="search-btn" @click="searchClick">
                        <i class="el-icon-search"></i> 搜索
                    </el-button>
                    <el-button class="reset-btn" @click="resetClick">
                        <i class="el-icon-refresh"></i> 重置
                    </el-button>
                    <el-button class="add-btn" v-if="btnAuth('jiankangshuju','新增')" @click="addClick">
                        <i class="el-icon-plus"></i> 新增
                    </el-button>
                    <el-button class="import-btn" type="success" @click="showCsvImportDialog" v-if="btnAuth('jiankangshuju','新增')">
                        <el-icon><Upload /></el-icon> CSV导入
                    </el-button>
                </div>
            </div>
        </div>

        <!-- 数据表格卡片 -->
        <div class="table-card">
            <div class="table-header">
                <h3><i class="el-icon-tickets"></i> 健康数据记录</h3>
                <div class="table-actions">
                    <el-button class="refresh-btn" @click="searchClick" size="small">
                        <i class="el-icon-refresh"></i> 刷新数据
                    </el-button>
                </div>
            </div>
            <div class="table_view">
                <el-table v-loading="listLoading" class="data_table" :data="list" border
                    :row-style="{'cursor':'pointer'}" @row-click="tableDetailClick" :stripe='true'>
                    <el-table-column :resizable='true' align="center" header-align="center" type="selection" width="55" />
                    <el-table-column label="序号" width="70" :resizable='true' align="center" header-align="center">
                        <template #default="scope">{{ (listQuery.page-1)*listQuery.limit+scope.$index + 1}}</template>
                    </el-table-column>
                    <el-table-column label="患者ID" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="patient-id">{{scope.row.huanzhe}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="姓名" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="name-cell">{{scope.row.xingming}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="性别" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="gender-tag">{{scope.row.xingbie}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="年龄" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="age-cell">{{scope.row.nianling}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="身高体重" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span v-if="scope.row.shengao && scope.row.tizhong">{{scope.row.shengao}}cm / {{scope.row.tizhong}}kg</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="血压" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="bp-value" v-if="scope.row.xueyashousuoya && scope.row.xueyashuzhangya">
                                {{scope.row.xueyashousuoya}}/{{scope.row.xueyashuzhangya}}
                            </span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="心率" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span v-if="scope.row.xinlv">{{scope.row.xinlv}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="血糖" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="bs-value" v-if="scope.row.xuetangzhi">{{scope.row.xuetangzhi}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="胆固醇" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span v-if="scope.row.danguchun">{{scope.row.danguchun}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="就诊科室" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="dept-tag">{{scope.row.jiuzhenkeshi}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="就诊类型" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            {{scope.row.jiuzhenleixing}}
                        </template>
                    </el-table-column>
                    <el-table-column label="疾病类型" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="disease-tag">{{scope.row.jibingleixing}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="吸烟史" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span :class="scope.row.xiyanshi === '是' ? 'tag-danger' : 'tag-success'">{{scope.row.xiyanshi}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="饮酒史" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span :class="scope.row.yinjiushi === '是' ? 'tag-danger' : 'tag-success'">{{scope.row.yinjiushi}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="运动频率" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            {{scope.row.yundongpinlv}}
                        </template>
                    </el-table-column>
                    <el-table-column label="睡眠时长" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span v-if="scope.row.shuimianshizhang">{{scope.row.shuimianshizhang}}h</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="康复评分" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="score-value" v-if="scope.row.kangfupingfen">{{scope.row.kangfupingfen}}</span>
                            <span class="no-data" v-else>--</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="操作" width="100" align="center" fixed="right">
                        <template #default="scope">
                            <el-button type="text" size="small" class="view-btn">查看详情</el-button>
                        </template>
                    </el-table-column>
                </el-table>
            </div>
            <el-pagination
                background
                :layout="layouts.join(',')"
                :total="total"
                :page-size="listQuery.limit"
                v-model:current-page="listQuery.page"
                prev-text="上一页"
                next-text="下一页"
                :hide-on-single-page="false"
                @size-change="sizeChange"
                @current-change="currentChange"/>
        </div>
    </div>

    <el-dialog v-model="preViewVisible" :title="'查看大图'" width="40%" destroy-on-close>
        <div style="text-align:center">
            <img :src="preViewUrl" style="max-width: 100%;" alt="">
        </div>
    </el-dialog>

	<!-- CSV导入对话框 -->
	<el-dialog v-model="csvImportVisible" title="CSV数据导入" width="800px" destroy-on-close>
		<div class="csv-import-container">
			<!-- 步骤指示器 -->
			<el-steps :active="csvStep" finish-status="success" simple style="margin-bottom: 20px;">
				<el-step title="上传文件" />
				<el-step title="字段映射" />
				<el-step title="数据预览" />
				<el-step title="导入完成" />
			</el-steps>

			<!-- 步骤1: 上传文件 -->
			<div v-show="csvStep === 0" class="upload-section">
				<el-upload
					ref="uploadRef"
					class="csv-uploader"
					drag
					:auto-upload="false"
					:limit="1"
					accept=".csv,.txt"
					:on-change="handleFileChange"
					:on-exceed="handleExceed"
				>
					<el-icon class="el-icon--upload"><upload-filled /></el-icon>
					<div class="el-upload__text">
						拖拽文件到此处，或 <em>点击上传</em>
					</div>
					<template #tip>
						<div class="el-upload__tip">
							支持 CSV/TXT 格式文件，最大 100MB<br>
							支持分隔符：逗号、分号、制表符（自动检测）
						</div>
					</template>
				</el-upload>

				<div v-if="csvFile" class="file-info">
					<el-icon><Document /></el-icon>
					<span>{{ csvFile.name }}</span>
					<span class="file-size">({{ formatFileSize(csvFile.size) }})</span>
				</div>
			</div>

			<!-- 步骤2: 字段映射 -->
			<div v-show="csvStep === 1" class="mapping-section">
				<div class="mapping-header">
					<el-alert v-if="csvPreviewData.unmapped_columns?.length" type="warning" :closable="false">
						以下列未能自动映射: {{ csvPreviewData.unmapped_columns.join(', ') }}
					</el-alert>
				</div>
				<el-table :data="mappingTableData" border max-height="400">
					<el-table-column prop="csvColumn" label="CSV列名" width="200" />
					<el-table-column label="映射到数据库字段" width="250">
						<template #default="{ row }">
							<el-select v-model="row.dbField" placeholder="选择字段" clearable>
								<el-option
									v-for="field in availableFields"
									:key="field.value"
									:label="field.label"
									:value="field.value"
								/>
							</el-select>
						</template>
					</el-table-column>
					<el-table-column prop="sampleValue" label="示例值" show-overflow-tooltip />
				</el-table>
			</div>

			<!-- 步骤3: 数据预览 -->
			<div v-show="csvStep === 2" class="preview-section">
				<el-alert v-if="csvPreviewData.validation_errors?.length" type="error" :closable="false" style="margin-bottom: 15px;">
					<template #title>
						发现 {{ csvPreviewData.validation_errors.length }} 个验证错误
					</template>
					<div v-for="(err, idx) in csvPreviewData.validation_errors.slice(0, 5)" :key="idx" style="font-size: 12px;">
						{{ err }}
					</div>
					<div v-if="csvPreviewData.validation_errors.length > 5" style="font-size: 12px; color: #909399;">
						...还有 {{ csvPreviewData.validation_errors.length - 5 }} 个错误
					</div>
				</el-alert>

				<el-alert v-else type="success" :closable="false" style="margin-bottom: 15px;">
					数据验证通过，共 {{ csvPreviewData.total_rows }} 条数据待导入
				</el-alert>

				<div class="preview-stats">
					<el-tag>总行数: {{ csvPreviewData.total_rows }}</el-tag>
					<el-tag type="info">预览行数: {{ csvPreviewData.preview_rows }}</el-tag>
					<el-tag :type="csvPreviewData.unmapped_columns?.length ? 'warning' : 'success'">
						已映射字段: {{ Object.keys(csvPreviewData.field_mapping || {}).length }}
					</el-tag>
				</div>

				<el-table :data="csvPreviewData.preview_data" border max-height="350" size="small">
					<el-table-column prop="row" label="行号" width="70" />
					<el-table-column label="数据">
						<template #default="{ row }">
							<div class="preview-data-cell">
								<template v-for="(value, key) in row.data" :key="key">
									<span v-if="value" class="data-item">
										<strong>{{ getFieldLabel(key) }}:</strong> {{ value }}
									</span>
								</template>
							</div>
						</template>
					</el-table-column>
					<el-table-column label="验证" width="100">
						<template #default="{ row }">
							<el-tag v-if="row.errors?.length" type="danger" size="small">
								{{ row.errors.length }}个错误
							</el-tag>
							<el-tag v-else type="success" size="small">正常</el-tag>
						</template>
					</el-table-column>
				</el-table>
			</div>

			<!-- 步骤4: 导入完成 -->
			<div v-show="csvStep === 3" class="result-section">
				<el-result
					:icon="importResult.success ? 'success' : 'warning'"
					:title="importResult.success ? '导入完成' : '导入完成（部分失败）'"
				>
					<template #sub-title>
						<div class="import-stats">
							<p>成功导入: <span class="success-count">{{ importResult.imported_count }}</span> 条</p>
							<p v-if="importResult.error_count > 0">
								失败: <span class="error-count">{{ importResult.error_count }}</span> 条
							</p>
						</div>
					</template>
					<template #extra>
						<el-button type="primary" @click="closeCsvImport">关闭</el-button>
					</template>
				</el-result>

				<div v-if="importResult.error_details?.length" class="error-details">
					<el-collapse>
						<el-collapse-item title="查看错误详情" name="errors">
							<el-table :data="importResult.error_details" border size="small" max-height="200">
								<el-table-column prop="row" label="行号" width="80" />
								<el-table-column label="错误信息">
									<template #default="{ row }">
										{{ row.errors?.join(', ') }}
									</template>
								</el-table-column>
							</el-table>
						</el-collapse-item>
					</el-collapse>
				</div>
			</div>
		</div>

		<template #footer>
			<div class="dialog-footer">
				<el-button @click="csvStep > 0 ? csvStep-- : closeCsvImport()">
					{{ csvStep > 0 ? '上一步' : '取消' }}
				</el-button>
				<el-button
					v-if="csvStep === 0"
					type="primary"
					:disabled="!csvFile"
					:loading="csvLoading"
					@click="parseCsvFile"
				>
					解析文件
				</el-button>
				<el-button
					v-if="csvStep === 1"
					type="primary"
					:loading="csvLoading"
					@click="previewCsvData"
				>
					预览数据
				</el-button>
				<el-button
					v-if="csvStep === 2"
					type="primary"
					:disabled="csvPreviewData.validation_errors?.length > 0"
					:loading="csvLoading"
					@click="importCsvData"
				>
					确认导入
				</el-button>
			</div>
		</template>
	</el-dialog>
</template>

<script setup>
	import {
		ref,
		getCurrentInstance,
		nextTick,
        computed,
        inject,
	} from 'vue';
    const moment = window.moment
	import {
		useRoute,
		useRouter
	} from 'vue-router';
    import {
        useStore
    } from 'vuex';
	import { Upload, UploadFilled, Document } from '@element-plus/icons-vue'

    const store = useStore()
    const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const router = useRouter()
	const route = useRoute()
    const baseUrl = ref(context.$config.url)
	//基础信息
	const tableName = 'jiankangshuju'
	const formName = '健康数据'
	//基础信息
	const breadList = ref([{
		name: formName
	}])
	const list = ref([])
	const listQuery = ref({
		page: 1,
		limit: 20,
	})
	const total = ref(0)
	const listLoading = ref(false)
	//权限验证
	const btnAuth = (e,a)=>{
		if(centerType.value){
			return context?.$toolUtil.isBackAuth(e,a)
		}else{
			return context?.$toolUtil.isAuth(e,a)
		}
	}
	const addClick = () => {
		router.push('/index/jiankangshujuAdd')
	}
	//判断是否从个人中心跳转
	const centerType = ref(false)
	//返回
	const backClick = () => {
		router.push(`/index/${context?.$toolUtil.storageGet('frontSessionTable')}Center`)
	}
	//搜索
	const searchQuery = ref({})
	//下拉列表
	const searchClick = async() => {
		listQuery.value.page = 1
		getList()
	}
	const resetClick = () => {
		searchQuery.value = {}
		listQuery.value.page = 1
		getList()
	}
	//分页
	const layouts = ref(["total","prev","pager","next","sizes"])
	const sizeChange = (size) => {
		listQuery.value.limit = size
		getList()
	}
	const currentChange = (page) => {
		listQuery.value.page = page
		getList()
	}
	//分页
	//列表
	const getList = (obj) => {
		listLoading.value = true
		let params = JSON.parse(JSON.stringify(listQuery.value))
		if(searchQuery.value.huanzhe&&searchQuery.value.huanzhe!=''){
			params.huanzhe = '%' + searchQuery.value.huanzhe + '%'
		}
		if(searchQuery.value.xingming&&searchQuery.value.xingming!=''){
			params.xingming = '%' + searchQuery.value.xingming + '%'
		}
		if(searchQuery.value.jiuzhenkeshi&&searchQuery.value.jiuzhenkeshi!=''){
			params.jiuzhenkeshi = '%' + searchQuery.value.jiuzhenkeshi + '%'
		}
		if(searchQuery.value.jibingleixing&&searchQuery.value.jibingleixing!=''){
			params.jibingleixing = '%' + searchQuery.value.jibingleixing + '%'
		}
		context?.$http({
			url: `${tableName}/${centerType.value?'page':'list'}`,
			method: 'get',
			params: params
		}).then(res => {
			listLoading.value = false
			list.value = res.data.data.list
			total.value = Number(res.data.data.total)
		}).catch(err => {
			listLoading.value = false
			console.error('获取列表数据失败:', err)
		})
	}
	const tableDetailClick = (row) => {
		const id = row.id || row.huanzhe
		router.push(`${tableName}Detail?id=` + id + (centerType.value?'&&centerType=1':''))
	}
	//下载文件
	const download = (file) =>{
		if(!file){
			context?.$toolUtil.message('文件不存在','error')
		}
		const a = document.createElement('a');
		a.style.display = 'none';
		a.setAttribute('target', '_blank');
		file && a.setAttribute('download', file);
		a.href = context?.$config.url + file;
		document.body.appendChild(a);
		a.click();
		document.body.removeChild(a);
	}
	// 查看大图
	const preViewUrl = ref('')
	const preViewVisible = ref(false)
	const preViewClick = (url) =>{
		preViewUrl.value = url
		preViewVisible.value = true
	}

	// ============== CSV导入功能 ==============
	const csvImportVisible = ref(false)
	const csvStep = ref(0)
	const csvFile = ref(null)
	const csvLoading = ref(false)
	const csvPreviewData = ref({})
	const mappingTableData = ref([])
	const importResult = ref({})
	const uploadRef = ref(null)

	// 可用字段列表
	const availableFields = ref([
		{ value: 'huanzhe', label: '患者ID' },
		{ value: 'xingming', label: '姓名' },
		{ value: 'xingbie', label: '性别' },
		{ value: 'nianling', label: '年龄' },
		{ value: 'shengao', label: '身高' },
		{ value: 'tizhong', label: '体重' },
		{ value: 'xueyashousuoya', label: '收缩压' },
		{ value: 'xueyashuzhangya', label: '舒张压' },
		{ value: 'xinlv', label: '心率' },
		{ value: 'xuetangzhi', label: '血糖' },
		{ value: 'danguchun', label: '胆固醇' },
		{ value: 'jiuzhenkeshi', label: '就诊科室' },
		{ value: 'jiuzhenleixing', label: '就诊类型' },
		{ value: 'jibingleixing', label: '疾病类型' },
		{ value: 'xiyanshi', label: '吸烟史' },
		{ value: 'yinjiushi', label: '饮酒史' },
		{ value: 'yundongpinlv', label: '运动频率' },
		{ value: 'shuimianshizhang', label: '睡眠时长' },
		{ value: 'guominshi', label: '过敏史' },
		{ value: 'jiazubingshi', label: '家族病史' },
		{ value: 'yiliaofeiyong', label: '医疗费用' },
		{ value: 'kangfupingfen', label: '康复评分' },
	])

	// 显示CSV导入对话框
	const showCsvImportDialog = () => {
		csvImportVisible.value = true
		csvStep.value = 0
		csvFile.value = null
		csvPreviewData.value = {}
		mappingTableData.value = []
		importResult.value = {}
	}

	// 关闭对话框
	const closeCsvImport = () => {
		csvImportVisible.value = false
		csvStep.value = 0
		csvFile.value = null
		csvPreviewData.value = {}
		mappingTableData.value = []
		importResult.value = {}
	}

	// 文件选择
	const handleFileChange = (file) => {
		csvFile.value = file.raw
	}

	// 文件超出限制
	const handleExceed = () => {
		context?.$toolUtil.message('只能上传一个文件', 'warning')
	}

	// 格式化文件大小
	const formatFileSize = (bytes) => {
		if (bytes < 1024) return bytes + ' B'
		if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(2) + ' KB'
		return (bytes / (1024 * 1024)).toFixed(2) + ' MB'
	}

	// 获取字段标签
	const getFieldLabel = (field) => {
		const found = availableFields.value.find(f => f.value === field)
		return found ? found.label : field
	}

	// 解析CSV文件（预览模式）
	const parseCsvFile = async () => {
		if (!csvFile.value) return

		csvLoading.value = true
		const formData = new FormData()
		formData.append('file', csvFile.value)
		formData.append('preview', 'true')

		try {
			const res = await context?.$http({
				url: 'jiankangshuju/importCSV',
				method: 'post',
				data: formData,
				headers: { 'Content-Type': 'multipart/form-data' }
			})

			if (res.data.code === 0) {
				csvPreviewData.value = res.data.data
				buildMappingTable(res.data.data)
				csvStep.value = 1
			} else {
				context?.$toolUtil.message(res.data.msg, 'error')
			}
		} catch (error) {
			context?.$toolUtil.message('文件解析失败', 'error')
			console.error(error)
		} finally {
			csvLoading.value = false
		}
	}

	// 构建映射表格数据
	const buildMappingTable = (data) => {
		const headers = data.headers || []
		const mapping = data.field_mapping || {}
		const previewData = data.preview_data || []

		mappingTableData.value = headers.map((header, index) => {
			const dbField = mapping[String(index)] || ''
			const sampleValue = previewData[0]?.data?.[dbField] || ''

			return {
				csvColumn: header,
				dbField: dbField,
				sampleValue: sampleValue
			}
		})
	}

	// 预览数据（应用自定义映射后）
	const previewCsvData = async () => {
		csvLoading.value = true

		// 构建自定义映射
		const customMapping = {}
		mappingTableData.value.forEach(item => {
			if (item.dbField) {
				customMapping[item.csvColumn] = item.dbField
			}
		})

		const formData = new FormData()
		formData.append('file', csvFile.value)
		formData.append('preview', 'true')
		formData.append('mapping', JSON.stringify(customMapping))

		try {
			const res = await context?.$http({
				url: 'jiankangshuju/importCSV',
				method: 'post',
				data: formData,
				headers: { 'Content-Type': 'multipart/form-data' }
			})

			if (res.data.code === 0) {
				csvPreviewData.value = res.data.data
				csvStep.value = 2
			} else {
				context?.$toolUtil.message(res.data.msg, 'error')
			}
		} catch (error) {
			context?.$toolUtil.message('数据预览失败', 'error')
		} finally {
			csvLoading.value = false
		}
	}

	// 导入数据
	const importCsvData = async () => {
		csvLoading.value = true

		// 构建自定义映射
		const customMapping = {}
		mappingTableData.value.forEach(item => {
			if (item.dbField) {
				customMapping[item.csvColumn] = item.dbField
			}
		})

		const formData = new FormData()
		formData.append('file', csvFile.value)
		formData.append('preview', 'false')
		formData.append('mapping', JSON.stringify(customMapping))

		try {
			const res = await context?.$http({
				url: 'jiankangshuju/importCSV',
				method: 'post',
				data: formData,
				headers: { 'Content-Type': 'multipart/form-data' }
			})

			if (res.data.code === 0) {
				importResult.value = {
					success: res.data.data.error_count === 0,
					imported_count: res.data.data.imported_count,
					error_count: res.data.data.error_count,
					error_details: res.data.data.error_details
				}
				csvStep.value = 3
				getList() // 刷新列表
			} else {
				context?.$toolUtil.message(res.data.msg, 'error')
			}
		} catch (error) {
			context?.$toolUtil.message('导入失败', 'error')
		} finally {
			csvLoading.value = false
		}
	}

	const init = async() => {
		if(route.query.centerType){
			centerType.value = true
		}
        if(context.$toolUtil.storageGet('frontToken') && !user.value.id){
            await store.dispatch("user/getSession")
        }
		getList()
	}
	init()
</script>
<style lang="scss" scoped>
.list-page {
    padding: 20px;
    background: #f5f7fa;
    min-height: 100vh;
    box-sizing: border-box;
}

/* 搜索卡片 */
.search-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    margin-bottom: 20px;
    box-sizing: border-box;
    width: 100%;
}
.search-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 16px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
    font-size: 16px;
    font-weight: 600;
    color: #333;
    i { color: #667eea; font-size: 20px; }
}
.search-form {
    display: flex;
    flex-direction: column;
    gap: 16px;
}
.search-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
}
.search-item {
    display: flex;
    flex-direction: column;
    gap: 8px;
    label {
        font-size: 14px;
        color: #666;
        font-weight: 500;
    }
}
.search-inp {
    width: 100%;
}
.search-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
}
.search-actions .search-btn,
.search-actions .reset-btn,
.search-actions .add-btn,
.search-actions .import-btn {
    height: 40px;
    border-radius: 8px;
    padding: 0 20px;
}
.search-actions .search-btn {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}
.search-actions .search-btn:hover {
    opacity: 0.9;
}
.search-actions .reset-btn {
    background: #f5f5f5;
    border: none;
    color: #666;
}
.search-actions .reset-btn:hover {
    background: #e8e8e8;
}
.search-actions .add-btn {
    background: #52c41a;
    border: none;
    color: #fff;
}
.search-actions .add-btn:hover {
    opacity: 0.9;
}
.search-actions .import-btn {
    border: 1px solid #52c41a;
    color: #52c41a;
    background: transparent;
}
.search-actions .import-btn:hover {
    background: #f6ffed;
}

/* 表格卡片 */
.table-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    box-sizing: border-box;
    width: 100%;
}
.table-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
}
.table-header h3 {
    margin: 0;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    color: #333;
}
.refresh-btn {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}
.refresh-btn:hover {
    opacity: 0.9;
}
.data_table {
    border-radius: 8px;
    overflow: hidden;
}

/* 表格单元格样式 */
.patient-id { color: #667eea; font-weight: 600; }
.name-cell { color: #333; font-weight: 600; }
.gender-tag {
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 12px;
}
.gender-tag:has-text("男") { background: #e6f7ff; color: #1890ff; }
.gender-tag:has-text("女") { background: #fff0f0; color: #ff6b6b; }
.age-cell { color: #666; }
.bp-value { color: #ff6b6b; font-weight: 600; }
.bs-value { color: #ffa502; font-weight: 600; }
.no-data { color: #ccc; }
.dept-tag, .disease-tag {
    padding: 2px 8px;
    border-radius: 4px;
    background: #f0f5ff;
    color: #667eea;
    font-size: 12px;
}
.tag-danger {
    color: #ff4d4f;
    font-weight: 500;
}
.tag-success {
    color: #52c41a;
    font-weight: 500;
}
.score-value {
    color: #52c41a;
    font-weight: 600;
}
.view-btn { color: #667eea; }

/* 响应式 */
@media (max-width: 1200px) {
    .search-row { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 768px) {
    .list-page { padding: 12px; }
    .search-row { grid-template-columns: 1fr; }
    .search-card { padding: 16px; border-radius: 12px; }
    .table-card { padding: 14px; border-radius: 12px; }
    .search-actions { flex-direction: column; }
    .search-actions .search-btn,
    .search-actions .reset-btn,
    .search-actions .add-btn,
    .search-actions .import-btn {
        width: 100%;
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

// CSV导入样式
.csv-import-container {
	.upload-section {
		padding: 20px;
		text-align: center;

		.csv-uploader {
			width: 100%;

			:deep(.el-upload-dragger) {
				width: 100%;
			}
		}

		.file-info {
			margin-top: 15px;
			display: flex;
			align-items: center;
			justify-content: center;
			gap: 8px;
			color: #409eff;

			.file-size {
				color: #909399;
				font-size: 12px;
			}
		}
	}

	.mapping-section {
		.mapping-header {
			margin-bottom: 15px;
		}
	}

	.preview-section {
		.preview-stats {
			margin-bottom: 15px;
			display: flex;
			gap: 10px;
		}

		.preview-data-cell {
			font-size: 12px;

			.data-item {
				margin-right: 15px;
				white-space: nowrap;

				strong {
					color: #606266;
				}
			}
		}
	}

	.result-section {
		.import-stats {
			font-size: 16px;

			.success-count {
				color: #67c23a;
				font-weight: bold;
			}

			.error-count {
				color: #f56c6c;
				font-weight: bold;
			}
		}

		.error-details {
			margin-top: 20px;
			text-align: left;
		}
	}
}

.dialog-footer {
	display: flex;
	justify-content: flex-end;
	gap: 10px;
}
</style>
