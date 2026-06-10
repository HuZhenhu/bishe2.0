<template>
    <div class="list-page">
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

        <div class="search-card">
            <div class="search-header">
                <i class="el-icon-search"></i>
                <span>数据筛选</span>
            </div>
            <div class="search-form">
                <div class="search-row">
                    <div class="search-item">
                        <label>计划时间</label>
                        <el-date-picker
                            class="search_date"
                            clearable
                            v-model="searchTime"
                            type="daterange"
                            range-separator="至"
                            start-placeholder="开始日期"
                            end-placeholder="结束日期"
                            format="YYYY-MM-DD"
                            value-format="YYYY-MM-DD"
                        />
                    </div>
                    <div class="search-item">
                        <label>随访医生</label>
                        <el-input class="search_inp" v-model="searchQuery.zhanghao" placeholder="请输入随访医生" clearable></el-input>
                    </div>
                </div>
                <div class="search-actions">
                    <el-button class="search-btn" @click="searchClick">
                        <i class="el-icon-search"></i> 搜索
                    </el-button>
                    <el-button class="reset-btn" @click="resetClick">
                        <i class="el-icon-refresh"></i> 重置
                    </el-button>
                    <el-button class="add-btn" v-if="btnAuth('suifangjihua','新增')" @click="addClick">
                        <i class="el-icon-plus"></i> 新增
                    </el-button>
                </div>
            </div>
        </div>

        <div class="table-card">
            <div class="table-header">
                <h3><i class="el-icon-tickets"></i> 随访计划记录</h3>
                <div class="table-actions">
                    <el-button class="refresh-btn" @click="searchClick" size="small">
                        <i class="el-icon-refresh"></i> 刷新数据
                    </el-button>
                </div>
            </div>
            <div class="table_view">
                <el-table v-loading="listLoading" class="data_table" :data="list" border :row-style="{'cursor':'pointer'}" @row-click="tableDetailClick" :stripe='true'>
                    <el-table-column :resizable='true' align="center" header-align="center" type="selection" width="55" />
                    <el-table-column label="序号" width="70" :resizable='true' align="center" header-align="center">
                        <template #default="scope">{{ (listQuery.page-1)*listQuery.limit+scope.$index + 1}}</template>
                    </el-table-column>
                    <el-table-column label="用户账号" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="account-cell">{{scope.row.yonghuzhanghao}}</span></template>
                    </el-table-column>
                    <el-table-column label="用户姓名" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="name-cell">{{scope.row.yonghuxingming}}</span></template>
                    </el-table-column>
                    <el-table-column label="性别" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="gender-tag">{{scope.row.xingbie}}</span></template>
                    </el-table-column>
                    <el-table-column label="年龄" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="age-cell">{{scope.row.nianling}}</span></template>
                    </el-table-column>
                    <el-table-column label="计划频次" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="freq-tag">{{scope.row.jihuapinci}}</span></template>
                    </el-table-column>
                    <el-table-column label="随访模式" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="mode-tag">{{scope.row.suifangmoshi}}</span></template>
                    </el-table-column>
                    <el-table-column label="计划时间" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="time-cell">{{scope.row.jihuashijian}}</span></template>
                    </el-table-column>
                    <el-table-column label="随访医生" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="doctor-cell">{{scope.row.zhanghao || '-'}}</span></template>
                    </el-table-column>
                    <el-table-column label="发布时间" :resizable='true' align="center" header-align="center">
                        <template #default="scope"><span class="time-cell">{{scope.row.fabushijian}}</span></template>
                    </el-table-column>
                    <el-table-column label="操作" width="100" align="center" fixed="right">
                        <template #default="scope"><el-button type="text" size="small" class="view-btn">查看详情</el-button></template>
                    </el-table-column>
                </el-table>
            </div>
            <el-pagination background :layout="layouts.join(',')" :total="total" :page-size="listQuery.limit" v-model:current-page="listQuery.page" prev-text="上一页" next-text="下一页" :hide-on-single-page="false" @size-change="sizeChange" @current-change="currentChange"/>
        </div>
    </div>

    <el-dialog v-model="preViewVisible" title="查看大图" width="40%" destroy-on-close>
        <div style="text-align:center"><img :src="preViewUrl" style="max-width: 100%;" alt=""></div>
    </el-dialog>
</template>

<script setup>
import { ref, getCurrentInstance, nextTick, computed, inject } from 'vue'
const moment = window.moment
import { useRoute, useRouter } from 'vue-router'
import { useStore } from 'vuex'
const store = useStore()
const user = computed(()=>store.getters['user/session'])
const context = getCurrentInstance()?.appContext.config.globalProperties
const router = useRouter()
const route = useRoute()
const baseUrl = ref(context.$config.url)
const tableName = 'suifangjihua'
const formName = '随访计划'
const breadList = ref([{ name: formName }])
const list = ref([])
const listQuery = ref({ page: 1, limit: 20 })
const total = ref(0)
const listLoading = ref(false)
const btnAuth = (e,a) => { if(centerType.value) { return context?.$toolUtil.isBackAuth(e,a) } else { return context?.$toolUtil.isAuth(e,a) } }
const addClick = () => { router.push('/index/suifangjihuaAdd') }
const centerType = ref(false)
const backClick = () => { router.push(`/index/${context?.$toolUtil.storageGet('frontSessionTable')}Center`) }
const searchQuery = ref({})
const searchTime = ref([])
const yonghuzhanghaoLists = ref([])
const getyonghuzhanghaoLists = () => {
    let uniqueUsers = new Set()
    list.value.forEach(item => { if(item.yonghuzhanghao) { uniqueUsers.add(item.yonghuzhanghao) } })
    yonghuzhanghaoLists.value = Array.from(uniqueUsers)
}
const searchClick = async() => { listQuery.value.page = 1; getList() }
const resetClick = () => { searchQuery.value = {}; searchTime.value = []; listQuery.value.page = 1; getList() }
const layouts = ref(["total","prev","pager","next","sizes"])
const sizeChange = (size) => { listQuery.value.limit = size; getList() }
const currentChange = (page) => { listQuery.value.page = page; getList() }
const getList = (obj) => {
    listLoading.value = true
    let params = JSON.parse(JSON.stringify(listQuery.value))
    if(searchTime.value && searchTime.value.length === 2) { params.jihuashijian_start = searchTime.value[0]; params.jihuashijian_end = searchTime.value[1] }
    if(searchQuery.value.zhanghao) { params.zhanghao = searchQuery.value.zhanghao }
    params['sort'] = 'fabushijian'; params['order'] = 'desc'
    context?.$http({ url: `${tableName}/${centerType.value?'page':'list'}`, method: 'get', params: params }).then(res => {
        listLoading.value = false
        list.value = res.data.data.list
        total.value = Number(res.data.data.total)
        getyonghuzhanghaoLists()
    }).catch(err => {
        listLoading.value = false
        console.error('获取列表数据失败:', err)
    })
}
const tableDetailClick = (row) => { router.push(`${tableName}Detail?id=` + row.id + (centerType.value?'&&centerType=1':'')) }
const download = (file) => {
    if(!file) { context?.$toolUtil.message('文件不存在','error') }
    const a = document.createElement('a')
    a.style.display = 'none'
    a.setAttribute('target', '_blank')
    file && a.setAttribute('download', file)
    a.href = context?.$config.url + file
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
}
const preViewUrl = ref('')
const preViewVisible = ref(false)
const preViewClick = (url) => { preViewUrl.value = url; preViewVisible.value = true }
const init = async() => {
    if(route.query.centerType) { centerType.value = true }
    if(context.$toolUtil.storageGet('frontToken') && !user.value.id) { await store.dispatch("user/getSession") }
    getList()
}
init()
</script>

<style lang="scss" scoped>
.list-page { padding: 20px; background: #f5f7fa; min-height: 100vh; box-sizing: border-box; }
.breadcrumb-wrapper { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; width: 100%; }
.search-card { background: #fff; border-radius: 16px; padding: 20px; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08); margin-bottom: 20px; box-sizing: border-box; width: 100%; }
.search-header { display: flex; align-items: center; gap: 10px; margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid #f0f0f0; font-size: 16px; font-weight: 600; color: #333; i { color: #667eea; font-size: 20px; } }
.search-form { display: flex; flex-direction: column; gap: 16px; }
.search-row { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
.search-item { display: flex; flex-direction: column; gap: 8px; label { font-size: 14px; color: #666; font-weight: 500; } }
.search-sel { width: 100%; }
.search-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 10px; }
.search-actions .add-btn { height: 40px; border-radius: 8px; padding: 0 20px; background: #52c41a; border: none; color: #fff; }
.search-actions .add-btn:hover { opacity: 0.9; }
.table-card { background: #fff; border-radius: 16px; padding: 20px; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08); box-sizing: border-box; width: 100%; overflow-x: auto; }
.table-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid #f0f0f0; flex-wrap: wrap; gap: 12px; }
.table-header h3 { margin: 0; display: flex; align-items: center; gap: 8px; font-size: 16px; color: #333; }
.table-actions { display: flex; gap: 10px; }
.refresh-btn { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border: none; color: #fff; }
.refresh-btn:hover { opacity: 0.9; }
.data_table { border-radius: 8px; overflow: hidden; min-width: 800px; }
.account-cell { color: #667eea; font-weight: 600; }
.name-cell { color: #333; font-weight: 600; }
.gender-tag { padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.gender-tag:has-text("男") { background: #e6f7ff; color: #1890ff; }
.gender-tag:has-text("女") { background: #fff0f0; color: #ff6b6b; }
.age-cell { color: #666; }
.freq-tag { padding: 2px 8px; border-radius: 4px; background: #fff7e6; color: #fa8c16; font-size: 12px; }
.mode-tag { padding: 2px 8px; border-radius: 4px; background: #f0f5ff; color: #667eea; font-size: 12px; }
.time-cell { color: #666; font-size: 13px; }
.view-btn { color: #667eea; }
@media (max-width: 768px) {
    .list-page { padding: 12px; }
    .search-row { grid-template-columns: 1fr; }
    .search-card { padding: 16px; border-radius: 12px; }
    .table-card { padding: 14px; border-radius: 12px; }
    .data_table { font-size: 13px; }
    .table-header { flex-direction: column; align-items: flex-start; }
    .table-header h3 { font-size: 14px; }
}
@media (max-width: 480px) {
    .list-page { padding: 10px; }
    .search-actions .add-btn { width: 100%; }
    .gender-tag, .freq-tag, .mode-tag { padding: 1px 6px; font-size: 11px; }
    .account-cell, .name-cell, .age-cell, .time-cell { font-size: 12px; }
}
</style>