<template>
	<div class="forum_view">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <template v-if="centerType">
                        <el-breadcrumb-item class="second_breadcrumb" :to="{ path: `/index/${sessionTable}Center` }">个人中心</el-breadcrumb-item>
                        <el-breadcrumb-item class="second_breadcrumb">我的发布</el-breadcrumb-item>
                    </template>
                    <template v-else>
                        <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                        <el-breadcrumb-item class="second_breadcrumb">{{formName}}</el-breadcrumb-item>
                    </template>
                </el-breadcrumb>
            </div>
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
        </div>
		<el-form :model="searchQuery" class="list_search" @submit.native.prevent>
			<div class="search_view">
				<div class="search_label">
					标题：
				</div>
				<div class="search_box">
					<el-input class="search_inp" v-model="searchQuery.title" placeholder="标题" size="small" clearable>
					</el-input>
				</div>
			</div>
			<div class="search_view" v-if="centerType">
				<div class="search_label">
					发布时间：
				</div>
				<div class="search_box">
					<el-date-picker
						v-model="searchTime"
						type="daterange"
						range-separator="至"
						start-placeholder="开始日期"
						end-placeholder="结束日期"
						format="YYYY-MM-DD"
						value-format="YYYY-MM-DD"
						size="small"
					/>
				</div>
			</div>
			<div class="search_btn_view">
				<el-button class="search_btn" type="primary" @click="searchClick">搜索</el-button>
				<el-button class="reset_btn" type="default" @click="resetClick" v-if="centerType">重置</el-button>
				<el-button class="add_btn" @click="addClick" v-if="btnAuth('forum','新增')" type="success">发布新帖</el-button>
			</div>
		</el-form>
        <div class="category_view">
            <div class="category" :class="categoryIndex==-1?'categoryActive':''" @click="categoryClick(-1)">全部
            </div>
            <div class="category" :class="categoryIndex==index?'categoryActive':''"
                 v-for="(item,index) in categoryList" :key="index" @click="categoryClick(index)">{{item}}</div>
        </div>
		<div class="table-card">
            <div class="table-header">
                <h3><i class="el-icon-tickets"></i> 帖子列表</h3>
                <div class="table-actions">
                    <el-button class="refresh-btn" @click="searchClick" size="small">
                        <i class="el-icon-refresh"></i> 刷新
                    </el-button>
                </div>
            </div>
            <div class="table_view">
                <el-table v-loading="listLoading" class="data_table" :data="list" border :stripe='true'>
                    <el-table-column label="序号" width="70" :resizable='true' align="center" header-align="center">
                        <template #default="scope">{{ (listQuery.page-1)*listQuery.limit+scope.$index + 1}}</template>
                    </el-table-column>
                    <el-table-column label="封面" :resizable='true' align="center" header-align="center" width="100">
                        <template #default="scope">
                            <el-image v-if="scope.row.imgUrls && scope.row.imgUrls[0]" :src="scope.row.imgUrls[0]" style="width:60px;height:60px;border-radius:8px;" fit="cover"></el-image>
                            <span v-else class="no-data">无</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="标题" :resizable='true' align="left" header-align="center">
                        <template #default="scope">
                            <span class="title-cell" @click.stop="detailClick(scope.row.id)">{{scope.row.title}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="发布人" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="name-cell">{{scope.row.isAnonymous==1&&scope.row.userid!=userid?'匿名':scope.row.username}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="发布时间" :resizable='true' align="center" header-align="center">
                        <template #default="scope">
                            <span class="time-cell">{{scope.row.addtime}}</span>
                        </template>
                    </el-table-column>
                    <el-table-column label="操作" width="150" align="center" fixed="right">
                        <template #default="scope">
                            <el-button type="text" size="small" @click.stop="detailClick(scope.row.id)">查看</el-button>
                            <el-button v-if="scope.row.userid==userid" type="text" size="small" @click.stop="editClick(scope.row.id)">编辑</el-button>
                            <el-button v-if="scope.row.userid==userid" type="text" size="small" class="del-text" @click.stop="delClick(scope.row.id)">删除</el-button>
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
                @current-change="currentChange" />
        </div>
	</div>
    <el-dialog
        title="处理结果"
        v-model="reportDialog.visible"
        width="50%">
        <el-form>
            <el-form-item label="举报原因" label-width="80px">
                {{reportDialog.data.reason}}
            </el-form-item>
            <el-form-item label="补充截图" label-width="80px">
                <uploads
                    action="file/upload"
                    tip="请上传封面"
                    style="width: 100%;text-align: left;"
                    disabled
                    :fileUrls="reportDialog.data.images?reportDialog.data.images:''">
                </uploads>
            </el-form-item>
            <el-form-item label="处理建议" label-width="80px">
                {{reportDialog.data.suggestion}}
            </el-form-item>
        </el-form>
        <div slot="footer" style="text-align: center">
            <el-button type="primary" @click="reportDialog.visible = false">关 闭</el-button>
        </div>
    </el-dialog>

    <forumAdd ref="forumAddRef" @close="getList()"></forumAdd>
</template>

<script setup>
	import {
		ref,
		nextTick,
		getCurrentInstance,
		computed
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
	//基础信息
	const tableName = 'forum'
	const formName = '社区互动'
	const router = useRouter()
	const route = useRoute()
    const baseUrl = ref(context.$config.url)
    const sessionTable = localStorage.getItem('frontSessionTable')
    //判断是否调我的发布列表
    const myType = ref(false)
    //判断是否从个人中心跳转
    const centerType = ref(false)
	//权限验证
    const btnAuth = (e, a) => {
        if(context?.$toolUtil.isAuth(e, a)){
            return true
        }
        if(centerType.value){
            return context?.$toolUtil.isBackAuth(e,a)
        }
    }
    //分类
    const categoryList = ref([])
    const categoryIndex = ref(-1)
    const getCategoryList = () => {
        context?.$http({
            url: 'option/forumType/typeName',
            method: 'get'
        }).then(res => {
            categoryList.value = res.data.data
        })
    }
    const categoryClick = (index) => {
        listQuery.value.page = 1
        categoryIndex.value = index
        getList()
    }
	const list = ref([])
	const listLoading = ref(false)

	const listQuery = ref({
		page: 1,
		limit: 20,
		isdone: '开放',
		sort: 'isTop,topTime,addtime',
		order: 'desc,desc,desc',
        isDel:centerType.value?null:0
	})
	const myListQuery = ref({
		page: 1,
		limit: 20,
		parentid: 0,
		sort: 'addtime',
		order: 'desc'
	})
	const searchQuery = ref({})
const searchTime = ref([])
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
	const resetClick = () => {
		searchQuery.value = {}
		searchTime.value = []
		listQuery.value.page = 1
		getList()
	}
	const getList = () => {
		listLoading.value = true
		let params = myType.value ? JSON.parse(JSON.stringify(myListQuery.value)) : JSON.parse(JSON.stringify(listQuery
			.value))
		if (searchQuery.value.title && searchQuery.value.title != '') {
			params['title'] = `%${searchQuery.value.title}%`
		}
        if (myType.value && searchTime.value && searchTime.value.length === 2) {
            params.addtime = searchTime.value[0] + ',' + searchTime.value[1]
        }
        if (categoryIndex.value != -1) {
            params.typeName = categoryList.value[categoryIndex.value]
        }
		context?.$http({
			url: `forum/${myType.value?'page':'flist'}`,
			method: 'get',
			params: params
		}).then(res => {
			listLoading.value = false
			list.value = res.data.data.list
            list.value.forEach(item=>{
                if(item.cover){
                    item.imgUrls = item.cover.split(',').map(url=> {
                        if(url && url.substr(0,4)=='http'){
                            return url
                        }else{
                            return baseUrl.value + url
                        }
                    })
                }
            })
			total.value = res.data.data.total
		}).catch(err => {
			listLoading.value = false
			console.error('获取列表数据失败:', err)
		})
	}
	const userid = ref(0)
	const forumShowIndex = ref(-1)
	//判断按钮显示
	const forumEnter = (index) => {
		forumShowIndex.value = index
	}
	const forumLeave = () => {
		forumShowIndex.value = -1
	}
    import forumAdd from './add.vue'
    const forumAddRef = ref()
	//发布新贴
	const addClick = () => {
        forumAddRef.value.init()
	}
	//修改帖子
	const editClick = (id = null) => {
        forumAddRef.value.init(id)
	}
	//返回
	const backClick = () => {
		router.push(`/index/${context?.$toolUtil.storageGet('frontSessionTable')}Center`)
	}
	//初始化
	const init = async () => {
		if (route.query.centerType) {
			centerType.value = true
		}
		if (route.query.myType) {
			myType.value = true
		}
		if(localStorage.getItem('frontToken') && !user.value.id){
			await store.dispatch('user/getSession')
		}
		userid.value = user.value.id
		getList()
        getCategoryList()
	}
	const detailForm = ref({})
	//详情
	const detailClick = (id = null) => {
		if (id) {
            router.push(`${tableName}Detail?id=` + id + (centerType.value?'&&centerType=1':''))
		}
	}
	//删除
	const delClick = (id = null) => {
		if (id) {
			ElMessageBox.confirm(`是否删除选中帖子`, '提示', {
				confirmButtonText: '是',
				cancelButtonText: '否',
				type: 'warning',
			}).then(() => {
				context?.$http({
					url: `forum/delete`,
					method: 'post',
					data: [id]
				}).then(res => {
					context?.$toolUtil.message('删除成功', 'success', () => {
						getList()
					})
				})
			}).catch(_ => {})
		}
	}
    const reportDialog = ref({
        visible:false,
        data:null
    })
    const showDialog = (item)=>{
        context.$http.get('/forumreport/list?forumId=11&status=已处理&sort=id&order=desc').then(res=>{
            if(res.data.code==0 && res.data.data.list?.length){
                reportDialog.value.data = res.data.data.list[0]
                reportDialog.value.visible = true
            }
        })
    }
	init()
</script>

<style lang="scss">
.category_view{
    width: 100%;
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
    padding: 10px 0;
}
.category{
    cursor: pointer;
    padding: 10px 10px;
    border-radius: 6px;
}
.category.categoryActive{
    background: var(--theme);
    color: #fff;
}
.forum_item_img{
    width: 60px;
    height: 60px;
    margin-right: 10px;
}
/*总盒子*/
.forum_view {
    width: 100%;
    padding: 0 7% 50px;
    margin: 0 auto;
    position: relative;
    background: none;
    display: flex;
    flex-wrap: wrap;
    align-items: flex-start;
    align-content: flex-start;
    justify-content: space-between;
}

.forum_view .section_title {
    width: 100%;
}
.forum_view .section_title{
    background-size: 100% 100%;
    color: var(--theme);
    font-size: 26px;
    line-height: 44px;
    text-align: left;
    font-weight: 500;
}

.forum_view .title{
    color: rgb(51, 51, 51);
    height:50px;
    line-height:50px;
    font-size:22px;
    padding-left: 50px;
    position: relative;
}

/* 轮播图盒子 */
.el-carousel__container{
    width:98%;
    margin: 20px auto;
    height:400px;
}
.el-carousel__container .el-carousel__item img{
    object-fit: contain !important;
}
.el-carousel__arrow--left {
    left: 40px;
}
.el-carousel__arrow--right {
    right: 40px;
}

/*搜索盒子*/
.forum_view .list_search{
    width: 100%;
    display:flex;
    align-items:center;
    justify-content: flex-end;
    margin: 20px 0 10px 0;
}
.forum_view .list_search .search_view{
    display:flex;
    align-items:center;
}
.forum_view .list_search .search_view .search_label{
    font-size:16px;
    white-space: nowrap;
}
.forum_view .list_search .search_view .search_box{
}
.forum_view .list_search .search_view .search_box .el-input__wrapper{
    box-shadow:none;
    padding: 0;
}
.forum_view .list_search .search_view .search_box .search_inp{
    padding:0 10px;
    border:1px solid #ddd;
    font-size:16px;
    background: #fff;
    height:38px;
}
.forum_view .list_search .search_btn_view .search_btn{
    background: var(--theme);
    color: rgb(255, 255, 255);
    border:0;
    border-radius:0;
    height:38px;
}
.forum_view .list_search .search_btn_view .search_btn:hover{
    background: var(--theme);
}
.forum_view .list_search .search_btn_view .add_btn{
    background: #f49843;
    color: rgb(255, 255, 255);
    border:0;
    border-radius:0;
    height:38px;
}
.forum_view .list_search .search_btn_view .add_btn:hover{
    background: #000;
}

/* 分类 */
.forum_view .category_view {
    width: 100%;
    display: flex;
    gap: 12px;
    padding: 15px 0;
    margin: 0 0 20px 0;
    justify-content: flex-start;
    flex-wrap: nowrap;
    overflow-x: auto;
}

.forum_view .category {
    background: #fff;
    padding: 10px 20px;
    text-align: center;
    cursor:pointer;
    border-radius: 20px;
    border: 1px solid #ddd;
    margin: 0;
    font-size: 14px;
    white-space: nowrap;
    flex-shrink: 0;
}

.forum_view .category.categoryActive,.forum_view .category:hover {
    color: #fff;
    background: var(--theme);
}

/*列表盒子*/
.forum_view .forum_list{
    width: 100%;
    margin: 20px auto;
    padding: 0px;
    display: flex;
    flex-wrap: wrap;
    justify-content:space-between;
    flex:1;
}
/*item*/
.forum_view .forum_list .forum_item{
    width: calc(50% - 10px);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 30px;
    cursor: pointer;
    color: rgba(54, 49, 53, 1);
    height: auto;
    border-width: 0px 0px 0px;
    border-style: solid;
    border-color: rgb(238, 238, 238);
    border-image: initial;
    font-size: 16px;
    margin-bottom: 20px;
    background: #fff;
    border: 0px dashed #ddd;
    border-radius: 12px;
}
.forum_view .forum_list .forum_item:last-child{
}
.forum_view .forum_list .forum_item:hover{
    color: var(--theme);
}
/*左边内容盒子*/
.forum_view .forum_list .forum_item .forum_item_left{
    display: flex;
    align-items: center;
}
.forum_view .forum_list .forum_item .forum_item_left .el-image{
    width: auto;
    height: auto;
    margin-right: 10px;
}
.forum_view .forum_list .forum_item .forum_item_left .el-image img{
    width: 110px;
    height: 110px;
    object-fit: cover;
}

/*标题*/
.forum_view .forum_list .forum_item .forum_item_left .forum_item_title{
    font-size: 16px;
    /* color: var(--theme); */
    font-weight: 600;
}
/*发布人*/
.forum_view .forum_list .forum_item .forum_item_left .forum_item_name{
    color: rgb(153, 153, 153);
}
/*时间*/
.forum_view .forum_list .forum_item .forum_time{
    font-size: 15px;
    color: #000;
    padding: 10px;
    background: none;
}
/*按钮盒子*/
.forum_view .forum_list .forum_item .forum_item_btn_box{
    width:auto;
}
/*修改*/
.forum_view .forum_list .forum_item .forum_item_btn_box .forum_edit_btn{
    margin: 0px 10px 0px 0px;
    padding: 0px 24px;
    width: auto;
    height: 40px;
    font-size: 14px;
    color: rgb(255, 255, 255);
    border-radius: 4px;
    border: 0px;
    background: var(--theme);
    cursor: pointer;
}
/*删除*/
.forum_view .forum_list .forum_item .forum_item_btn_box .forum_del_btn{
    margin: 0px 10px 0px 0px;
    padding: 0px 24px;
    width: auto;
    height: 40px;
    font-size: 14px;
    color: rgb(255, 255, 255);
    border-radius: 4px;
    border: 0px;
    background: rgba(254, 66, 66, 0.8);
    cursor: pointer;
}

/*详情盒子*/
.forum_view .forum_detail{
    width: 100%;
    margin: 20px 0px 0;
    background: #fff;
    padding: 0 0 20px;
    display: flex;
    flex-wrap: wrap;
    align-items: flex-start;
    align-content: flex-start;
}

/* 轮播 */
.forum_view .el-carousel{
    width: 50%;
    margin: 0 auto;
    order:-1;
}
.forum_view .el-carousel .el-carousel__container{
    position: relative;  
    height: 300px;
}
.forum_view .el-carousel .el-carousel__container .el-carousel__item{
    
}
.forum_view .el-carousel .el-carousel__container .el-carousel__item img{
    width: 100%;
    height: 100%;
    object-fit: contain !important;
}

/*标题*/
.forum_view .forum_detail .forum_title{
    width: 100%;
    text-align: center;
    font-size: 18px;
    font-weight: bold;
    color: #333;
    margin-top: 20px;
}
/*info盒子*/
.forum_view .forum_detail .forum_info{
    width: 100%;
    text-align: center;
    color: rgb(153, 153, 153);
    font-size: 16px;
    margin: 20px 0px 0px;
    display: flex;
    justify-content: space-between;
    padding: 0 20px;
}
/*发布人*/
.forum_view .forum_detail .forum_info .forum_name{
    margin: 0px 10px 0px 0px;
}
/*时间*/
.forum_view .forum_detail .forum_info .forum_time{
    margin: 0px 10px 0px 0px;
}
/*分割线*/
.forum_view .forum_detail .el-divider--horizontal{
    display: block;
    height: 0px;
    width: 100%;
    margin: 24px 0;
}

/*赞踩*/
.forum_view .thumbs_view{
    width: 100%;
}
.forum_view .thumbs_view .zan_view{
    border: 1px solid #ddd;
    padding: 10px 20px;
    border-radius: 30px;
}
.forum_view .thumbs_view .iconfont{
    margin-right: 5px;
}
.forum_view .thumbs_view .can_view{
    border: 1px solid #ddd;
    padding: 10px 20px;
    border-radius: 30px;
}

/*收藏*/
.forum_view .collect_view{
    width: 100%;
    padding:0 20px;
}
.forum_view .collect_view .iconfont{
    margin-right: 5px;
}


/*内容区*/
.forum_view .forum_detail .forum_content{
    width: 100%;
    text-align: left;
    font-size: 16px;
    color: rgb(102, 102, 102);
    /* text-indent: 2rem; */
    padding: 0 50px;
}

/*一级评论 盒子*/
.forum_view .forum_comment_box{
    margin: 0px 0px 0px;
    width: 100%;
    padding: 20px;
    border: 0px solid rgb(238, 238, 238);
    box-shadow: none;
    border-radius: 0px;
}
.forum_view .forum_comment_box .el-card__body{
    padding: 0px;
}
/*列表盒子*/
.forum_view .forum_comment_box .forum_comment_list{
    width: 100%;
    text-align: left;
}
/*item*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment{
    width: 100%;
    padding: 0px;
    border: 0px solid rgb(238, 238, 238);
    margin: 0px 0px 20px;
}
/*用户盒子*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_user{
    display: flex;
    align-items: center;
    background: var(--theme);
    padding: 5px 10px;
}
/*头像*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_user .forum_comment_user_avatar{
    width: 40px;
    height: 40px;
    border-radius: 50%;
    margin: 0px 10px 0px 0px;
}
/*用户名*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_user .forum_comment_username{
    font-size: 16px;
    color: #000;
}
/*内容*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_content{
    width: 100%;
    padding: 20px 30px 0px 30px;
    font-size: 16px;
}
/*按钮盒子*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_reply_view{
    width: 100%;
    height: 30px;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    padding: 0px 20px 0px 0px;
    box-sizing: border-box;
}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_reply_view .forum_comment_del{
    font-size: inherit;
    color: rgb(255, 255, 255);
    cursor: pointer;
    margin: 0px 0px 0px 10px;
    background: rgba(197, 197, 197, 1);
    padding: 5px 10px;
    border-radius: 5px;
}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_reply_view .forum_comment_reply{
    font-size: inherit;
    color: rgb(255, 255, 255);
    cursor: pointer;
    margin: 0px 0px 0px 10px;
    background: var(--theme);
    padding: 5px 10px;
        border-radius: 5px;
}

/*二级评论 盒子*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list{
    width:100%;
    padding:20px;
    background: #E5F0E9;
    margin-top:10px;
}
/*线*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second_divider{
    display: block;
    height: 1px;
    width: 100%;
    margin: 24px 0;
}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second_divider .el-divider__text{
    font-size: 16px;
}
/*item*/

.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second:last-child{
    border-width: 0px 0px 0px;
}

/*用户盒子*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second .forum_comment_second_user{
    display: flex;
    align-items: center;
}
/*头像*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second .forum_comment_second_user .forum_comment_second_user_avatar{
    width: 50px;
    height: 50px;
    border-radius: 50%;
    margin: 0px 10px 0px 0px;
}
/*用户名*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second .forum_comment_second_user .forum_comment_second_username{
    font-size: 16px;
}
/*内容*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second .forum_comment_second_content{
    width: calc(100% - 60px);
    margin: 0px 0px 0px 60px;
    padding: 20px 0px 0px;
    color:#999;
    font-size: 16px;
}
/*按钮盒子*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second .forum_comment_second_reply_view{
    width: 100%;
    height: 30px;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    padding: 0px 20px 20px 0px;
    box-sizing: border-box;
    border-bottom:2px solid #DEE6E1;
}
/*删除*/
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second .forum_comment_second_reply_view .forum_comment_second_del{
    font-size: inherit;
    color: rgb(255, 255, 255);
    cursor: pointer;
    margin: 0px 0px 0px 10px;
    background: rgba(197, 197, 197, 1);
    padding: 5px 10px;
    border-radius:5px;
}


.forum_view .title:before {
    position: absolute;
    content: '';
    width: 40px;
    height: 40px;
    top: -10px;
    left: 0;
    background: url(http://clfile.zggen.cn/20241205/28785da1592b4ff2b775a168e4b4bb3c.png);
    background-size: 100% 100%;
}

.forum_view button.el-button.comment_add {margin-left: auto;}

.forum_view .comment_add_box {
    display: flex;
    padding: 10px;
}

.forum_view .comment_divider.el-divider.el-divider--horizontal {
    background: var(--theme)!important;
}

.forum_view .el-divider__text {
    color: var(--theme);
    border: 1px solid rgba(66, 66, 66, 1);
}

.forum_view button.el-button.comment_add {
    background: var(--theme);
    color: #fff;
    border: none;
    height: 50px;
border-radius: 5px 5px 5px 5px;
    width:100%;
}

/* nf9详情结构 */
/* 轮播图 */
.forum_view .el-carousel.el-carousel--horizontal.forum_swiper {
    display:block;
}

.forum_view .forum_detail .forum_info{
background: #F7F7F7;
border-radius: 0px 0px 0px 0px;
border: 1px solid #DDDDDD;
padding:10px;
order:10
}
.forum_view .forum_detail .forum_title{
    order:1;
    margin-bottom:30px;
}
.forum_view .forum_detail .forum_content{
    order:2;
     margin-bottom:100px;
}
.forum_view .forum_detail .el-divider--horizontal{
    display:none;
}
.forum_view .forum_detail .forum_content{
    order:3;
}
.forum_view .thumbs_view{
    order:4
}
.forum_view .collect_view{
    order:5
}

.forum_view .operate-row {
    order:6
}
/* 评论列表分割 */
.forum_view .el-divider.el-divider--horizontal.comment_divider {
    display:none;
}

.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second_divider{
    display:none;
}
.forum_view .forum_detail {
   border: 1px solid #DDDDDD;
    border-bottom: 0px solid #DDDDDD;
}
.forum_view .forum_comment_box{
 border: 1px solid #DDDDDD;
    border-top: 0px solid #DDDDDD;
}
.forum_view .forum_comment_box .forum_comment_list .forum_comment{
   background: none;
border-radius: 0px 0px 0px 0px;

}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_user{
background: none;
border-radius: 0px 0px 0px 0px;
padding-top:20px;
padding-left:20px;
}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_content{
   background: none;
border-radius: 0px 0px 0px 0px;

}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_reply_view{
   background: none;
border-radius: 0px 0px 0px 0px;
   padding-bottom:20px;
    border-bottom:2px solid #DEE6E1;
}
.forum_view .forum_comment_box .forum_comment_list .forum_comment .forum_comment_second_list .forum_comment_second{
background: none;
border-radius: 0px 0px 0px 0px;
   margin-bottom:20px;
   padding:20px;
}

/* 表格形式样式 */
.forum_view .table-card {
    width: 100%;
    background: #fff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    margin-bottom: 20px;
}

.forum_view .table-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f0f0f0;
}

.forum_view .table-header h3 {
    margin: 0;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    color: #333;
}

.forum_view .table-header i {
    color: #667eea;
    font-size: 20px;
}

.forum_view .refresh-btn {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: #fff;
    height: 32px;
    padding: 0 16px;
    border-radius: 8px;
}

.forum_view .refresh-btn:hover {
    opacity: 0.9;
}

.forum_view .data_table {
    border-radius: 8px;
    overflow: hidden;
}

.forum_view .title-cell {
    color: #667eea;
    cursor: pointer;
    font-weight: 500;
}

.forum_view .title-cell:hover {
    text-decoration: underline;
}

.forum_view .name-cell {
    color: #333;
}

.forum_view .time-cell {
    color: #666;
    font-size: 13px;
}

.forum_view .no-data {
    color: #ccc;
}

.forum_view .del-text {
    color: #ff4d4f;
}
</style>