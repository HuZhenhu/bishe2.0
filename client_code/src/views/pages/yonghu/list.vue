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
                        <label>用户账号</label>
                        <el-input class="search_inp" v-model="searchQuery.yonghuzhanghao" placeholder="用户账号" clearable></el-input>
                    </div>
                    <div class="search-item">
                        <label>用户姓名</label>
                        <el-input class="search_inp" v-model="searchQuery.yonghuxingming" placeholder="用户姓名" clearable></el-input>
                    </div>
                    <div class="search-item">
                        <label>性别</label>
                        <el-select class="search_sel" v-model="searchQuery.xingbie" placeholder="请选择性别" clearable @change="searchClick">
                            <el-option label="全部" value=""></el-option>
                            <el-option v-for="item in xingbieLists" :key="item" :label="item" :value="item"></el-option>
                        </el-select>
                    </div>
                </div>
                <div class="search-actions">
                    <el-button class="search-btn" @click="searchClick">
                        <i class="el-icon-search"></i> 搜索
                    </el-button>
                    <el-button class="reset-btn" @click="resetClick">
                        <i class="el-icon-refresh"></i> 重置
                    </el-button>
                    <el-button class="add-btn" v-if="btnAuth('yonghu','新增')" @click="addClick">
                        <i class="el-icon-plus"></i> 新增
                    </el-button>
                </div>
            </div>
        </div>

        <!-- 数据表格卡片 -->
        <div class="table-card">
            <div class="table-header">
                <h3><i class="el-icon-tickets"></i> 用户记录</h3>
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
                    <el-table-column label="用户账号" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="account-cell">{{scope.row.yonghuzhanghao}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="头像" :resizable='true' align="center" header-align="center" width="100">
                        <template #default="scope">
                            <div v-if="scope.row.touxiang" class="avatar-cell">
                                <el-image v-if="scope.row.touxiang.substring(0,4)=='http'" preview-teleported
                                    :preview-src-list="[scope.row.touxiang.split(',')[0]]"
                                    :src="scope.row.touxiang.split(',')[0]" style="width:60px;height:60px;border-radius:50%" @click.stop></el-image>
                                <el-image v-else preview-teleported
                                    :preview-src-list="[baseUrl+scope.row.touxiang.split(',')[0]]"
                                    :src="baseUrl+scope.row.touxiang.split(',')[0]" style="width:60px;height:60px;border-radius:50%" @click.stop>
                                </el-image>
                            </div>
                            <span v-else class="no-data">无</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="用户姓名" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="name-cell">{{scope.row.yonghuxingming}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="性别" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="gender-tag">{{scope.row.xingbie}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="手机号码" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="phone-cell">{{scope.row.shoujihaoma}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="年龄" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="age-cell">{{scope.row.nianling}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="紧急联系人" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="contact-cell">{{scope.row.jinjilianxiren}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="审核回复" v-if="centerType" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="reply-cell">{{scope.row.shhf}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="审核状态" v-if="centerType" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <el-tag type="success" v-if="scope.row.sfsh=='是'" class="status-tag">通过</el-tag>
                            <el-tag type="danger" v-if="scope.row.sfsh=='否'" class="status-tag">未通过</el-tag>
                            <el-tag type="warning" v-if="scope.row.sfsh=='待审核'" class="status-tag">待审核</el-tag>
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
    const store = useStore()
    const user = computed(()=>store.getters['user/session'])
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const router = useRouter()
	const route = useRoute()
    const baseUrl = ref(context.$config.url)
	//基础信息
	const tableName = 'yonghu'
	const formName = '用户'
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
		router.push('/index/yonghuAdd')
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
	const xingbieLists = ref([])
	const getxingbieLists = () => {
		xingbieLists.value = '男,女'.split(',')
	}
	getxingbieLists()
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
		if(searchQuery.value.yonghuzhanghao&&searchQuery.value.yonghuzhanghao!=''){
			params.yonghuzhanghao = '%' + searchQuery.value.yonghuzhanghao + '%'
		}
		if(searchQuery.value.yonghuxingming&&searchQuery.value.yonghuxingming!=''){
			params.yonghuxingming = '%' + searchQuery.value.yonghuxingming + '%'
		}
		if(searchQuery.value.xingbie&&searchQuery.value.xingbie!=''){
			params.xingbie = searchQuery.value.xingbie
		}
		if(!centerType.value){
			params['sfsh'] = '是';
		}
		context?.$http({
			url: `${tableName}/${centerType.value?'page':'list'}`,
			method: 'get',
			params: params
		}).then(res => {
			listLoading.value = false
			list.value = res.data.data.list
			total.value = Number(res.data.data.total)
            list.value.forEach(item=>{
                if(item.touxiang!=null){
                    item.imgUrls = item.touxiang.split(',').map(url=> {
                        if(url && url.substr(0,4)=='http'){
                            return url
                        }else{
                            return baseUrl.value + url
                        }
                    })
                }else{
                    item.imgUrls = []
                }
            })
		})
	}
	const tableDetailClick = (row) => {
		router.push(`${tableName}Detail?id=` + row.id + (centerType.value?'&&centerType=1':''))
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
	const init = async() => {
		if(route.query.centerType){
			centerType.value = true
		}
		xingbieLists.value = '男,女'.split(',')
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
    grid-template-columns: repeat(3, 1fr);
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
.search-inp, .search-sel {
    width: 100%;
}
.search-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 10px;
}
.search-actions .search-btn,
.search-actions .reset-btn,
.search-actions .add-btn {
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

/* 表格卡片 */
.table-card {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    box-sizing: border-box;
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
.account-cell { color: #667eea; font-weight: 600; }
.name-cell { color: #333; font-weight: 600; }
.gender-tag {
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 12px;
}
.gender-tag:has-text("男") { background: #e6f7ff; color: #1890ff; }
.gender-tag:has-text("女") { background: #fff0f0; color: #ff6b6b; }
.phone-cell { color: #666; font-family: monospace; }
.age-cell { color: #666; }
.contact-cell { color: #666; }
.reply-cell { color: #666; font-size: 13px; }
.no-data { color: #ccc; }
.view-btn { color: #667eea; }
.status-tag { border-radius: 4px; }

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
    .search-actions .add-btn {
        width: 100%;
    }
}
</style>