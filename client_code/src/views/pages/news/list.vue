<template>
    <div class="news-page">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb" v-for="(item,index) in breadList" :key="index">{{item.name}}</el-breadcrumb-item>
                </el-breadcrumb>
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
                        <label>标题</label>
                        <el-input class="search_inp" v-model="searchQuery.title" placeholder="标题" clearable></el-input>
                    </div>
                </div>
                <div class="search-actions">
                    <el-button class="search-btn" @click="searchClick">
                        <i class="el-icon-search"></i> 搜索
                    </el-button>
                </div>
            </div>
        </div>

        <div class="table-card">
            <div class="table-header">
                <h3><i class="el-icon-tickets"></i> 公告列表</h3>
            </div>
            <div class="contentdiv">
                <div class="list">
                    <template v-for="(item,index) in list">
                        <div class="item" @click="newsDetail(item.id)">
                            <div class="imgbox" v-if="item.imgUrls"><img :src="item.imgUrls[0]" alt=""></div>
                            <div class="content">
                                <div class="time">{{moment(item.addtime).format('YYYY-MM-DD')}}</div>
                                <div class="neirong">
                                    <div class="title text-one-row">{{item.title}}</div>
                                    <div class="intro text-two-row">{{item.introduction}}</div>
                                </div>
                                <div class="intobtn"><div class="wenzi">点击进入</div><div class="jiantou">→</div></div>
                            </div>
                        </div>
                    </template>
                </div>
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
    <formModel ref="formModelRef"></formModel>
</template>

<script setup>
    const moment = window.moment
    import formModel from './formModel'
    import {
        ref,
        nextTick,
        computed,
        getCurrentInstance
    } from 'vue';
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
    //基础信息
    const tableName = 'news'
    const formName = '公告'
    const router = useRouter()
    const route = useRoute()
    //基础信息
    const breadList = ref([{
        name: formName
    }])
    //权限验证
    const btnAuth = (e, a) => {
        return context?.$toolUtil.isAuth(e, a)
    }
    const list = ref([])
    const listLoading = ref(false)
    const listQuery = ref({
        page: 1,
        limit: 10,
        sort: 'addtime',
        order: 'desc'
    })
    const searchQuery = ref({})
    //分页
    const layouts = ref(["total","prev","pager","next","sizes"])
    const total = ref(0)
    const sizeChange = (size) => {
        listQuery.value.limit = size
        getList()
    }
    const currentChange = (page) => {
        listQuery.value.page = page
        getList()
    }
    //分页
    const searchClick = () => {
        listQuery.value.page = 1
        getList()
    }
    const getList = () => {
        listLoading.value = true
        let params = JSON.parse(JSON.stringify(listQuery.value))
        if (searchQuery.value.title && searchQuery.value.title != '') {
            params['title'] = `%${searchQuery.value.title}%`
        }
        context?.$http({
            url: `news/list`,
            method: 'get',
            params: params
        }).then(res => {
            listLoading.value = false
            list.value = res.data.data.list
            total.value = res.data.data.total
            list.value.forEach(item=>{
                let urls = item.picture.split(',')
                item.imgUrls = urls.map(url=>{
                    if(url && url.substr(0,4)=='http'){
                        return url
                    }else{
                        return baseUrl.value+url
                    }
                })
            })
        })
    }
    //判断是否从个人中心跳转
    const centerType = ref(false)
    //返回
    const backClick = () => {
        router.push(`/index/${context?.$toolUtil.storageGet('frontSessionTable')}Center`)
    }
    const init = () => {
        if (route.query.centerType) {
            centerType.value = true
        }
        getList()
        nextTick(()=>{
            if(route.query.id){
                newsDetail(route.query.id)
            }
        })
    }
    //定义弹窗
    const formModelRef = ref(null)
    const newsDetail = (id = null) => {
        if (id) {
            formModelRef.value.init(id)
        }
    }
    init()
</script>
<style lang="scss" scoped>
.news-page {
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
    width: 100%;
}

.bread_view .breadcrumb {
    display: flex;
    align-items: center;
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
    grid-template-columns: repeat(2, 1fr);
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
.search_inp {
    width: 100%;
}
.search-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
}
.search-actions .search-btn {
    height: 40px;
    border-radius: 8px;
    padding: 0 20px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
}
.search-actions .search-btn:hover {
    opacity: 0.9;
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

/* 新闻列表 */
.contentdiv {
    width: 100%;
    box-sizing: border-box;
}
.news-list {
    display: flex;
    flex-direction: column;
    gap: 16px;
    width: 100%;
}
.item {
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    display: flex;
    gap: 20px;
    cursor: pointer;
    transition: transform 0.3s, box-shadow 0.3s;
}
.item:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
}
.item .imgbox {
    width: 150px;
    height: 140px;
    border-radius: 12px;
    overflow: hidden;
    flex-shrink: 0;
}
.item .imgbox img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}
.item .content {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.item .content .time {
    font-size: 14px;
    color: #667eea;
    font-weight: 500;
    margin-bottom: 8px;
}
.item .content .neirong {
    flex: 1;
}
.item .content .title {
    font-size: 16px;
    font-weight: 600;
    color: #333;
    margin-bottom: 8px;
    line-height: 1.4;
}
.item .content .intro {
    font-size: 14px;
    color: #666;
    line-height: 1.6;
}
.item .content .intobtn {
    display: flex;
    align-items: center;
    gap: 8px;
    align-self: flex-end;
    margin-top: 12px;
}
.item .content .wenzi {
    font-size: 14px;
    color: #667eea;
}
.item .content .jiantou {
    width: 44px;
    height: 30px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 17px;
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
}

.el-pagination {
    width: 100%;
    display: flex;
    justify-content: center;
    padding: 20px 0;
}

/* 响应式 */
@media (max-width: 1200px) {
    .item .imgbox {
        width: 120px;
        height: 110px;
    }
}

@media (max-width: 992px) {
    .search-row {
        grid-template-columns: 1fr;
    }
    .item {
        flex-direction: column;
    }
    .item .imgbox {
        width: 100%;
        height: 180px;
    }
    .search-card {
        flex-direction: column;
        align-items: stretch;
    }
}

@media (max-width: 768px) {
    .news-page {
        padding: 12px;
    }
    .item {
        padding: 16px;
        border-radius: 12px;
    }
    .item .imgbox {
        height: 150px;
    }
    .breadcrumb-wrapper {
        flex-direction: column;
        align-items: flex-start;
        gap: 12px;
    }
    .table-card {
        padding: 16px;
        border-radius: 12px;
    }
}

@media (max-width: 480px) {
    .item .imgbox {
        height: 120px;
    }
    .search-actions {
        width: 100%;
        justify-content: space-between;
    }
}
</style>