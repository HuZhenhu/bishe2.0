<template>
    <div class="home-page">
        <div class="home-header">
            <div class="header-content">
                <h1 class="site-title">
                    <i class="el-icon-data-analysis"></i>
                    健康数据管理和分析系统
                </h1>
                <p class="site-subtitle">守护您的健康，从每一次数据记录开始</p>
            </div>
            <div class="header-decoration"></div>
        </div>

        <div class="home-content">
            <!-- 快捷功能入口 -->
            <div class="quick-actions">
                <div class="action-cards">
                    <div class="action-card" @click="goPage('gerenjiankangxinxi')">
                        <div class="card-icon health-icon">
                            <i class="el-icon-s-data"></i>
                            <span class="icon-label">健康数据</span>
                        </div>
                    </div>
                    <div class="action-card" @click="goPage('jiankangshuju')">
                        <div class="card-icon data-icon">
                            <i class="el-icon-s-order"></i>
                            <span class="icon-label">健康档案</span>
                        </div>
                    </div>
                    <div class="action-card" @click="goPage('jiankangbaogao')">
                        <div class="card-icon report-icon">
                            <i class="el-icon-document"></i>
                            <span class="icon-label">健康报告</span>
                        </div>
                    </div>
                    <div class="action-card" @click="goPage('suifangjihua')">
                        <div class="card-icon plan-icon">
                            <i class="el-icon-date"></i>
                            <span class="icon-label">随访计划</span>
                        </div>
                    </div>
                    <div class="action-card" v-if="isDoctor" @click="goPage('doctorDashboard')">
                        <div class="card-icon dashboard-icon">
                            <i class="el-icon-s-platform"></i>
                            <span class="icon-label">看板</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- 公告列表 -->
            <div class="news-section">
                <div class="section-header">
                    <i class="el-icon-news"></i>
                    <span>健康资讯 / 公告</span>
                    <span class="more-link" @click="moreClick('news')">查看更多 <i class="el-icon-arrow-right"></i></span>
                </div>
                <div class="news-cards">
                    <template v-for="(item,index) in newsList">
                        <div v-if="index<4" class="news-card" @click="newsDetailClick(item)">
                            <div class="news-image" v-if="item.imgUrls && item.imgUrls[0]">
                                <img :src="item.imgUrls[0]" alt="">
                            </div>
                            <div class="news-content">
                                <div class="news-date">
                                    <i class="el-icon-calendar"></i>
                                    {{moment(item.addtime).format('YYYY-MM-DD')}}
                                </div>
                                <h3 class="news-title">{{item.title}}</h3>
                                <p class="news-intro">{{item.introduction}}</p>
                            </div>
                            <div class="news-arrow">
                                <i class="el-icon-arrow-right"></i>
                            </div>
                        </div>
                    </template>
                </div>
            </div>
        </div>
    </div>
    <formModel ref="newsFormModelRef"></formModel>
</template>

<script setup>
    import {
        ref,
        computed,
        getCurrentInstance
    } from 'vue';
    const moment = window.moment
    import {
        useRouter
    } from 'vue-router';
    import {
        useStore
    } from 'vuex';
    const store = useStore()
    const user = computed(()=>store.getters['user/session'])
    const isDoctor = computed(()=>localStorage.getItem('frontRole') === 'yisheng' || localStorage.getItem('frontRole') === '医生')
    const context = getCurrentInstance()?.appContext.config.globalProperties;
    const router = useRouter()
    const baseUrl = ref(context.$config.url)

    //公告弹窗
    import formModel from './news/formModel'
    const newsFormModelRef = ref(null)

    //公告
    const newsList = ref([])
    const getNewsList = () => {
        context?.$http({
            url: 'news/list',
            method: 'get',
            params:{
                page:1,
                limit: 4,
                sort:'id',
                order:'desc',
            }
        }).then(res=>{
            newsList.value = res.data.data.list
            newsList.value.forEach(item=>{
                let urls = item.picture.split(',')
                item.imgUrls = urls.map(url=>{
                    if(isHttp(url)){
                        return url
                    }else{
                        return baseUrl.value+url
                    }
                })
            })
        })
    }

    const newsDetailClick = (item) => {
        if (item && item.id){
            newsFormModelRef.value.init(item.id)
        }
    }

    const isHttp = (str) => {
        return str && str.substr(0,4)=='http';
    }

    const goPage = (table) => {
        router.push(`/index/${table}List`)
    }

    const moreClick = (table) => {
        router.push(`/index/${table}List`)
    }

    const init = () => {
        getNewsList()
    }
    init()
</script>

<style lang="scss" scoped>
.home-page {
    min-height: 100vh;
    background: linear-gradient(135deg, #f5f7fa 0%, #e4e8f0 100%);
}

/* 头部区域 */
.home-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 40px 30px;
    color: #fff;
    position: relative;
    overflow: hidden;
}
.home-header::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 60%;
    height: 200%;
    background: rgba(255,255,255,0.1);
    transform: rotate(-30deg);
}
.header-content {
    position: relative;
    z-index: 1;
    max-width: 1200px;
    margin: 0 auto;
}
.site-title {
    font-size: 32px;
    font-weight: 700;
    margin: 0 0 10px;
    display: flex;
    align-items: center;
    gap: 12px;
    i { font-size: 36px; }
}
.site-subtitle {
    font-size: 16px;
    opacity: 0.9;
    margin: 0;
}

/* 主内容区域 */
.home-content {
    max-width: 1400px;
    margin: 0 auto;
    padding: 30px 20px;
}

/* 区块标题 */
.section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 2px solid #2563EB;
    font-size: 18px;
    font-weight: 600;
    color: #333;
    i { color: #2563EB; font-size: 22px; }
    .more-link {
        margin-left: auto;
        font-size: 14px;
        color: #2563EB;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 4px;
        &:hover { opacity: 0.7; }
    }
}

/* 快捷功能 */
.quick-actions {
    margin-bottom: 30px;
}
.action-cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}
.action-card {
    border-radius: 16px;
    padding: 30px 20px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.3s;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    &:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }
}
.card-icon {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 32px;
    color: #fff;
    flex-shrink: 0;
    i { font-size: 32px; }
}
.icon-label {
    font-size: 14px;
    margin-top: 8px;
    color: #fff;
    font-weight: 500;
}
.health-icon { background: linear-gradient(135deg, #1D4ED8, #2563EB); }
.data-icon { background: linear-gradient(135deg, #667eea, #764ba2); }
.report-icon { background: linear-gradient(135deg, #1D4ED8, #3B82F6); }
.plan-icon { background: linear-gradient(135deg, #faad14, #ffc53d); }
.dashboard-icon { background: linear-gradient(135deg, #10B981, #34D399); }

/* 公告列表 */
.news-section {
    margin-bottom: 30px;
}
.news-cards {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
}
.news-card {
    background: #fff;
    border-radius: 16px;
    padding: 0;
    display: flex;
    align-items: center;
    cursor: pointer;
    overflow: hidden;
    transition: all 0.3s;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    &:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }
}
.news-image {
    width: 120px;
    height: 100%;
    min-height: 120px;
    img {
        width: 100%;
        height: 100%;
        object-fit: cover;
    }
}
.news-content {
    flex: 1;
    padding: 20px;
}
.news-date {
    font-size: 12px;
    color: #2563EB;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 6px;
    i { font-size: 14px; }
}
.news-title {
    font-size: 16px;
    font-weight: 600;
    color: #333;
    margin: 0 0 8px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}
.news-intro {
    font-size: 13px;
    color: #999;
    margin: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    line-height: 1.6;
}
.news-arrow {
    padding: 20px;
    color: #ccc;
    font-size: 20px;
}

/* 响应式 */
@media (max-width: 1200px) {
    .action-cards { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 768px) {
    .home-header { padding: 30px 20px; }
    .site-title { font-size: 24px; }
    .site-title i { font-size: 28px; }
    .action-cards { grid-template-columns: 1fr; }
    .news-cards { grid-template-columns: 1fr; }
    .news-card { flex-direction: column; }
    .news-image { width: 100%; height: 150px; }
    .news-arrow { display: none; }
    .section-header { font-size: 16px; }
}
</style>