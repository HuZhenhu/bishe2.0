<template>
<div class="dashboard">
    <!-- 顶部导航 -->
    <header class="topbar">
        <div class="topbar-left">
            <div class="logo">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
            </div>
            <h1 class="title">{{projectName}} <span class="sub">管理看板</span></h1>
        </div>
        <div class="topbar-right">
            <span class="clock">{{moment(now).format("YYYY年MM月DD日 HH:mm:ss")}}</span>
            <button class="btn-back" @click="backClick">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="15" height="15"><path d="M19 12H5m7-7l-7 7 7 7"/></svg>
                返回管理
            </button>
        </div>
    </header>

    <!-- 主体 -->
    <main class="body">

        <!-- 第一行：6个核心指标卡片 -->
        <section class="kpi-row">
            <div class="kpi" v-for="(item,i) in kpiList" :key="i" :class="'kpi-'+item.color">
                <div class="kpi-icon" v-html="item.icon"></div>
                <div class="kpi-data">
                    <div class="kpi-num"><countTo :startVal="0" :endVal="item.value" :duration="1800"></countTo></div>
                    <div class="kpi-label">{{item.label}}</div>
                </div>
                <div class="kpi-tag" v-if="item.tag" :class="'tag-'+item.tagType">{{item.tag}}</div>
            </div>
        </section>

        <!-- 第二行：待办事项 + 最新动态 -->
        <section class="row row-mid">
            <div class="card card-todo">
                <div class="card-head">
                    <h3><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11"/></svg>待办事项</h3>
                </div>
                <div class="todo-list">
                    <div class="todo-item" v-for="(t,i) in todoList" :key="i" @click="t.route && $router.push(t.route)">
                        <div class="todo-dot" :class="'dot-'+t.level"></div>
                        <div class="todo-text">{{t.text}}</div>
                        <div class="todo-count" :class="'cnt-'+t.level">{{t.count}}</div>
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="14" height="14" class="todo-arrow"><path d="M9 18l6-6-6-6"/></svg>
                    </div>
                    <div class="todo-empty" v-if="todoList.length===0">暂无待办事项</div>
                </div>
            </div>
            <div class="card card-news">
                <div class="card-head">
                    <h3><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M18 8A6 6 0 006 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 01-3.46 0"/></svg>系统公告</h3>
                    <span class="badge">{{newsList.length}}条</span>
                </div>
                <div class="news-list">
                    <div class="news-item" v-for="(n,i) in newsList" :key="i">
                        <div class="news-idx">{{i+1}}</div>
                        <div class="news-content">
                            <div class="news-title">{{n.title}}</div>
                            <div class="news-time">{{n.addtime ? n.addtime.substring(0,10) : ''}}</div>
                        </div>
                    </div>
                    <div class="todo-empty" v-if="newsList.length===0">暂无公告</div>
                </div>
            </div>
        </section>

        <!-- 第三行：4个图表 -->
        <section class="row row-charts">
            <div class="card chart-card" v-for="(c,i) in chartCards" :key="i">
                <div class="card-head">
                    <h3><span v-html="c.icon"></span>{{c.title}}</h3>
                    <span class="chart-tag">{{c.type}}</span>
                </div>
                <div class="chart-box"><div :id="c.id" class="chart"></div></div>
            </div>
        </section>

        <!-- 第四行：健康数据表格 -->
        <section class="row row-table">
            <div class="card card-full">
                <div class="card-head">
                    <h3><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/></svg>健康数据概览</h3>
                    <span class="badge live">每分钟刷新</span>
                </div>
                <div class="table-wrap">
                    <el-table :data="healthList" size="small" stripe :show-overflow-tooltip="true" max-height="260">
                        <el-table-column label="患者" prop="xingming" width="70"/>
                        <el-table-column label="性别" prop="xingbie" width="50"/>
                        <el-table-column label="年龄" prop="nianling" width="50"/>
                        <el-table-column label="身高cm" prop="shengao" width="60"/>
                        <el-table-column label="体重kg" prop="tizhong" width="60"/>
                        <el-table-column label="收缩压" prop="xueyashousuoya" width="65"/>
                        <el-table-column label="舒张压" prop="xueyashuzhangya" width="65"/>
                        <el-table-column label="心率" prop="xinlv" width="55"/>
                        <el-table-column label="血糖" prop="xuetangzhi" width="55"/>
                        <el-table-column label="胆固醇" prop="danguchun" width="60"/>
                        <el-table-column label="科室" prop="jiuzhenkeshi" width="70"/>
                        <el-table-column label="疾病类型" prop="jibingleixing" width="80"/>
                        <el-table-column label="康复评分" prop="kangfupingfen" width="70"/>
                    </el-table>
                </div>
            </div>
        </section>

    </main>
</div>
</template>

<script setup>
import { ref, getCurrentInstance, onMounted, onUnmounted, nextTick } from 'vue'
import countTo from '@/components/count-to/vue-countTo.vue'
const moment = window.moment
const context = getCurrentInstance()?.appContext.config.globalProperties
const projectName = context.$project.projectName
const now = ref(new Date())
const timer1s = setInterval(() => { now.value = new Date() }, 1000)
onUnmounted(() => clearInterval(timer1s))

const backClick = () => context?.$router.push('/')

// ============ KPI 卡片 ============
const kpiList = ref([
    { label:'注册用户', value:0, color:'blue', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28"><path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87"/><path d="M16 3.13a4 4 0 010 7.75"/></svg>', tag:'', tagType:'' },
    { label:'医生数量', value:0, color:'purple', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>', tag:'', tagType:'' },
    { label:'健康数据', value:0, color:'teal', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/><line x1="2" y1="12" x2="22" y2="12"/></svg>', tag:'', tagType:'' },
    { label:'健康报告', value:0, color:'green', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>', tag:'', tagType:'' },
    { label:'待审核用户', value:0, color:'orange', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>', tag:'需处理', tagType:'warn' },
    { label:'待审核医生', value:0, color:'red', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>', tag:'需处理', tagType:'danger' },
])

const todoList = ref([])
const newsList = ref([])
const healthList = ref([])

const chartCards = [
    { id:'chartDisease', title:'疾病类型分布', type:'饼图', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M21.21 15.89A10 10 0 118 2.83"/><path d="M22 12A10 10 0 0012 2v10z"/></svg>' },
    { id:'chartVisit', title:'就诊类型统计', type:'柱状图', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="9" y1="3" x2="9" y2="21"/><line x1="3" y1="9" x2="21" y2="9"/></svg>' },
    { id:'chartExercise', title:'运动频率分布', type:'饼图', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/></svg>' },
    { id:'chartAllergy', title:'过敏史分布', type:'环形图', icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>' },
]

// ============ 安全获取数组 ============
const safeArray = (data) => Array.isArray(data) ? data : []

// ============ 数据加载 ============
const loadAll = async () => {
    const http = context.$http

    // 每次刷新先清空待办，防止叠加
    todoList.value = []

    http.get('yonghu/page', { params:{ page:1, limit:1 } }).then(r => { kpiList.value[0].value = r.data.data.total || 0 }).catch(()=>{})
    http.get('yisheng/page', { params:{ page:1, limit:1 } }).then(r => { kpiList.value[1].value = r.data.data.total || 0 }).catch(()=>{})
    http.get('jiankangshuju/count').then(r => { kpiList.value[2].value = r.data.data || 0 }).catch(()=>{})
    http.get('jiankangbaogao/page', { params:{ page:1, limit:1 } }).then(r => { kpiList.value[3].value = r.data.data.total || 0 }).catch(()=>{})

    http.get('yonghu/page', { params:{ page:1, limit:1, sfsh:'待审核' } }).then(r => {
        kpiList.value[4].value = r.data.data.total || 0
        if(r.data.data.total > 0) todoList.value.push({ text:'用户注册待审核', count:r.data.data.total, level:'warn', route:'/yonghu' })
    }).catch(()=>{})
    http.get('yisheng/page', { params:{ page:1, limit:1, sfsh:'待审核' } }).then(r => {
        kpiList.value[5].value = r.data.data.total || 0
        if(r.data.data.total > 0) todoList.value.push({ text:'医生注册待审核', count:r.data.data.total, level:'danger', route:'/yisheng' })
    }).catch(()=>{})

    http.get('news/page', { params:{ page:1, limit:8 } }).then(r => { newsList.value = r.data.data.list || [] }).catch(()=>{})
    http.get('jiankangshuju/page', { params:{ page:1, limit:20 } }).then(r => { healthList.value = r.data.data.list || [] }).catch(()=>{})

    http.get('forumreport/page', { params:{ page:1, limit:1, status:'待处理' }, noErrorTip:true }).then(r => {
        if(r.data.data.total > 0) todoList.value.push({ text:'论坛举报待处理', count:r.data.data.total, level:'warn', route:'/forumReport' })
    }).catch(()=>{})
    http.get('suifangjihua/page', { params:{ page:1, limit:1 }, noErrorTip:true }).then(r => {
        if(r.data.data.total > 0) todoList.value.push({ text:'随访计划管理', count:r.data.data.total, level:'info', route:'/suifangjihua' })
    }).catch(()=>{})
}

// ============ 图表 ============
import '@/assets/js/echarts-theme1'

const chartInstances = {}

const initChart = (id, option) => {
    nextTick(() => {
        const el = document.getElementById(id)
        if(!el || el.offsetWidth === 0 || el.offsetHeight === 0) return
        if(chartInstances[id]) { chartInstances[id].dispose() }
        const chart = echarts.init(el, 'theme1')
        chart.setOption(option)
        chartInstances[id] = chart
    })
}

const loadCharts = () => {
    const http = context.$http

    http.get('jiankangshuju/group/jibingleixing?order=desc').then(r => {
        const data = safeArray(r.data.data).slice(0,8).map(i => ({ name:i.jibingleixing||'未知', value:parseFloat(i.total)||0 }))
        initChart('chartDisease', {
            tooltip:{ trigger:'item', formatter:'{b}: {c} ({d}%)' },
            legend:{ type:'scroll', bottom:0, textStyle:{ fontSize:11 } },
            color:['#667eea','#764ba2','#f093fb','#4facfe','#43e97b','#fa709a','#fee140','#a18cd1'],
            series:[{
                type:'pie', radius:['35%','65%'], center:['50%','42%'],
                itemStyle:{ borderRadius:6, borderColor:'#fff', borderWidth:2 },
                label:{ show:true, formatter:'{b}\n{d}%', fontSize:10 },
                emphasis:{ label:{ fontSize:13, fontWeight:'bold' } },
                data
            }]
        })
    }).catch(()=>{})

    http.get('jiankangshuju/group/jiuzhenleixing?order=desc').then(r => {
        const res = safeArray(r.data.data).slice(0,10)
        initChart('chartVisit', {
            tooltip:{ trigger:'axis', axisPointer:{ type:'shadow' } },
            grid:{ left:20, right:20, top:15, bottom:30, containLabel:true },
            xAxis:{ type:'category', data:res.map(i=>i.jiuzhenleixing||'未知'), axisLabel:{ rotate:15, fontSize:11 }, axisTick:{show:false}, axisLine:{lineStyle:{color:'#e8e8e8'}} },
            yAxis:{ type:'value', minInterval:1, splitLine:{lineStyle:{type:'dashed',color:'#f0f0f0'}}, axisLine:{show:false}, axisTick:{show:false} },
            series:[{
                type:'bar', barWidth:32, data:res.map((i,idx)=>({
                    value:parseFloat(i.total)||0,
                    itemStyle:{ color:{ type:'linear',x:0,y:0,x2:0,y2:1, colorStops:[{offset:0,color:['#667eea','#764ba2','#4facfe','#43e97b','#fa709a'][idx%5]},{offset:1,color:['#764ba2','#4facfe','#43e97b','#fa709a','#667eea'][idx%5] }] }, borderRadius:[4,4,0,0] }
                })),
                showBackground:true, backgroundStyle:{ color:'rgba(102,126,234,0.04)', borderRadius:[4,4,0,0] }
            }]
        })
    }).catch(()=>{})

    http.get('jiankangshuju/group/yundongpinlv?order=desc').then(r => {
        const data = safeArray(r.data.data).slice(0,8).map(i => ({ name:i.yundongpinlv||'未知', value:parseFloat(i.total)||0 }))
        initChart('chartExercise', {
            tooltip:{ trigger:'item', formatter:'{b}: {c}人 ({d}%)' },
            color:['#43e97b','#667eea','#fa709a','#fee140','#4facfe','#764ba2','#f093fb'],
            series:[{
                type:'pie', radius:['40%','68%'], center:['50%','45%'],
                itemStyle:{ borderRadius:6, borderColor:'#fff', borderWidth:2 },
                label:{ show:true, formatter:'{b}\n{d}%', fontSize:10 },
                emphasis:{ label:{ fontSize:13, fontWeight:'bold' } },
                data
            }]
        })
    }).catch(()=>{})

    http.get('jiankangshuju/group/guominshi?order=desc').then(r => {
        const data = safeArray(r.data.data).slice(0,8).map(i => ({ name:i.guominshi||'未知', value:parseFloat(i.total)||0 }))
        initChart('chartAllergy', {
            tooltip:{ trigger:'item', formatter:'{b}: {c} ({d}%)' },
            color:['#667eea','#f093fb','#4facfe','#43e97b','#fa709a','#fee140','#a18cd1','#764ba2'],
            legend:{ type:'scroll', bottom:0, textStyle:{ fontSize:11 } },
            series:[{
                type:'pie', radius:['45%','70%'], center:['50%','42%'],
                itemStyle:{ borderRadius:6, borderColor:'#fff', borderWidth:2 },
                label:{ show:true, formatter:'{b}\n{d}%', fontSize:10 },
                emphasis:{ label:{ fontSize:13, fontWeight:'bold' } },
                data
            }]
        })
    }).catch(()=>{})
}

// ============ 窗口 resize ============
const handleResize = () => {
    Object.values(chartInstances).forEach(c => c && c.resize())
}

// ============ 自动刷新 ============
const refreshTimer = ref(null)
const startRefresh = () => {
    refreshTimer.value = setInterval(() => { loadAll(); loadCharts() }, 60000)
}

// ============ 初始化 ============
onMounted(() => {
    loadAll()
    setTimeout(() => { loadCharts() }, 800)
    startRefresh()
    window.addEventListener('resize', handleResize)
})
onUnmounted(() => {
    if(refreshTimer.value) clearInterval(refreshTimer.value)
    window.removeEventListener('resize', handleResize)
    Object.values(chartInstances).forEach(c => c && c.dispose())
})
</script>

<style lang="scss" scoped>
.dashboard {
    display: flex;
    flex-direction: column;
    width: 100%;
    height: 100vh;
    background: #f0f2f5;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
}

/* ===== 顶栏 ===== */
.topbar {
    height: 54px;
    background: linear-gradient(90deg, #1a1a2e 0%, #16213e 100%);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 28px;
    flex-shrink: 0;
    box-shadow: 0 1px 8px rgba(0,0,0,0.12);
    z-index: 10;
}
.topbar-left { display:flex; align-items:center; gap:12px; }
.logo {
    width:34px; height:34px; border-radius:10px;
    background: linear-gradient(135deg, #667eea, #764ba2);
    display:flex; align-items:center; justify-content:center;
    svg { width:20px; height:20px; stroke:#fff; }
}
.title { color:#fff; font-size:17px; font-weight:700; margin:0; .sub { font-weight:400; font-size:13px; opacity:.6; margin-left:8px; } }
.topbar-right { display:flex; align-items:center; gap:18px; }
.clock { color:rgba(255,255,255,.6); font-size:13px; }
.btn-back {
    display:flex; align-items:center; gap:5px;
    color:#fff; font-size:13px; padding:5px 14px; border-radius:6px;
    background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.15);
    cursor:pointer; transition:all .2s;
    &:hover { background:rgba(255,255,255,.18); }
    svg { stroke:#fff; }
}

/* ===== 主体 ===== */
.body {
    flex:1; overflow-y:auto; padding:18px 22px; display:flex; flex-direction:column; gap:16px;
}

/* ===== KPI 行 ===== */
.kpi-row {
    display:grid; grid-template-columns:repeat(6,1fr); gap:14px;
}
.kpi {
    background:#fff; border-radius:12px; padding:16px 18px;
    display:flex; align-items:center; gap:14px;
    box-shadow:0 1px 6px rgba(0,0,0,.04);
    position:relative; overflow:hidden; transition:all .25s;
    &:hover { transform:translateY(-2px); box-shadow:0 6px 20px rgba(0,0,0,.08); }
    &::after { content:''; position:absolute; top:0; left:0; width:100%; height:3px; }
}
.kpi-blue::after { background:linear-gradient(90deg,#667eea,#4facfe); }
.kpi-purple::after { background:linear-gradient(90deg,#764ba2,#f093fb); }
.kpi-teal::after { background:linear-gradient(90deg,#38f9d7,#43e97b); }
.kpi-green::after { background:linear-gradient(90deg,#43e97b,#38f9d7); }
.kpi-orange::after { background:linear-gradient(90deg,#fa8c16,#fee140); }
.kpi-red::after { background:linear-gradient(90deg,#ff4d4f,#fa709a); }
.kpi-icon {
    width:46px; height:46px; border-radius:12px;
    display:flex; align-items:center; justify-content:center; flex-shrink:0;
}
.kpi-blue .kpi-icon { background:rgba(102,126,234,.1); svg{stroke:#667eea;} }
.kpi-purple .kpi-icon { background:rgba(118,75,162,.1); svg{stroke:#764ba2;} }
.kpi-teal .kpi-icon { background:rgba(56,249,215,.12); svg{stroke:#00b894;} }
.kpi-green .kpi-icon { background:rgba(67,233,123,.1); svg{stroke:#43e97b;} }
.kpi-orange .kpi-icon { background:rgba(250,140,22,.1); svg{stroke:#fa8c16;} }
.kpi-red .kpi-icon { background:rgba(255,77,79,.1); svg{stroke:#ff4d4f;} }
.kpi-data { flex:1; }
.kpi-num { font-size:26px; font-weight:800; color:#1a1a2e; line-height:1.2; }
.kpi-label { font-size:12px; color:#999; margin-top:2px; }
.kpi-tag {
    position:absolute; top:10px; right:12px;
    font-size:10px; padding:2px 8px; border-radius:10px; font-weight:600;
}
.tag-warn { color:#fa8c16; background:rgba(250,140,22,.1); }
.tag-danger { color:#ff4d4f; background:rgba(255,77,79,.1); }

/* ===== 中间行 ===== */
.row-mid { display:grid; grid-template-columns:1fr 1fr; gap:14px; }
.card {
    background:#fff; border-radius:12px;
    box-shadow:0 1px 6px rgba(0,0,0,.04);
    display:flex; flex-direction:column; overflow:hidden;
}
.card-head {
    display:flex; align-items:center; justify-content:space-between;
    padding:14px 18px; border-bottom:1px solid #f5f5f5; flex-shrink:0;
    h3 { margin:0; font-size:14px; font-weight:600; color:#1a1a2e; display:flex; align-items:center; gap:8px;
        svg { color:#667eea; }
    }
}
.badge {
    font-size:11px; color:#667eea; background:rgba(102,126,234,.1);
    padding:2px 10px; border-radius:10px; font-weight:500;
    &.live { color:#43e97b; background:rgba(67,233,123,.1); }
}

/* 待办 */
.todo-list { flex:1; padding:6px 0; }
.todo-item {
    display:flex; align-items:center; gap:10px;
    padding:10px 18px; cursor:pointer; transition:background .2s;
    &:hover { background:#f9f9fb; }
}
.todo-dot { width:8px; height:8px; border-radius:50%; flex-shrink:0; }
.dot-warn { background:#fa8c16; }
.dot-danger { background:#ff4d4f; }
.dot-info { background:#667eea; }
.todo-text { flex:1; font-size:13px; color:#333; }
.todo-count {
    font-size:13px; font-weight:700; min-width:28px; text-align:center;
    padding:1px 8px; border-radius:8px;
}
.cnt-warn { color:#fa8c16; background:rgba(250,140,22,.08); }
.cnt-danger { color:#ff4d4f; background:rgba(255,77,79,.08); }
.cnt-info { color:#667eea; background:rgba(102,126,234,.08); }
.todo-arrow { color:#ccc; flex-shrink:0; }
.todo-empty { padding:30px; text-align:center; color:#bbb; font-size:13px; }

/* 公告 */
.news-list { flex:1; overflow-y:auto; padding:4px 0; }
.news-item {
    display:flex; align-items:flex-start; gap:12px;
    padding:9px 18px; transition:background .2s;
    &:hover { background:#f9f9fb; }
}
.news-idx {
    width:22px; height:22px; border-radius:6px; flex-shrink:0;
    background:rgba(102,126,234,.08); color:#667eea;
    font-size:11px; font-weight:700; display:flex; align-items:center; justify-content:center;
}
.news-content { flex:1; min-width:0; }
.news-title { font-size:13px; color:#333; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.news-time { font-size:11px; color:#bbb; margin-top:2px; }

/* ===== 图表行 ===== */
.row-charts { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; height:320px; flex-shrink:0; }
.chart-card { min-height:0; display:flex; flex-direction:column; }
.chart-tag {
    font-size:10px; color:#764ba2; background:rgba(118,75,162,.08);
    padding:2px 8px; border-radius:10px;
}
.chart-box { flex:1; min-height:0; padding:6px 10px 10px; }
.chart { width:100%; height:100%; }

/* ===== 表格行 ===== */
.row { width:100%; margin:0; padding:0; box-sizing:border-box; }
.row-table { width:100%; }
.card-full { width:100%; }
.table-wrap {
    padding:0 4px 8px;
    :deep(.el-table) {
        --el-table-header-bg-color:#fafafa;
        --el-table-header-text-color:#666;
        --el-table-border-color:#f0f0f0;
        font-size:12px;
    }
}

/* ===== 滚动条 ===== */
::-webkit-scrollbar { width:5px; height:5px; }
::-webkit-scrollbar-track { background:transparent; }
::-webkit-scrollbar-thumb { background:rgba(0,0,0,.1); border-radius:3px; &:hover{background:rgba(0,0,0,.18);} }

/* ===== 响应式 ===== */
@media (max-width:1400px) {
    .kpi-row { grid-template-columns:repeat(3,1fr); }
    .row-charts { grid-template-columns:repeat(2,1fr); }
}
@media (max-width:1000px) {
    .kpi-row { grid-template-columns:repeat(2,1fr); }
    .row-mid { grid-template-columns:1fr; }
    .row-charts { grid-template-columns:1fr; }
}
</style>
