<template>
    <div class="forum_view">
        <div class="breadcrumb-wrapper" style="width: 100%;">
            <div class="bread_view">
                <el-breadcrumb separator="Ξ" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb" :to="{ path: '/index/forumList' }">{{formName}}</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb">内容</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
            <div class="back_view">
                <el-button class="back_btn" @click="backClick">返回</el-button>
            </div>
        </div>
        <div class="forum_detail">
            <div class="forum_title">
                <span>{{detailForm.title}}</span>
            </div>
            <div class="forum_info">
					<span class="forum_name">
                        发布人：{{detailForm.isAnonymous==1&&detailForm.userid!=user.id?'匿名':detailForm.username}}
                    </span>
                <span class="forum_time">发布时间：{{detailForm.addtime}}</span>
            </div>
            <el-divider />
            <div class="forum_content" v-html="detailForm.content"></div>
            <el-carousel class="forum_swiper" v-if="detailForm.imgUrls">
                <el-carousel-item v-for="item in detailForm.imgUrls">
                    <img :src="item" style="width: 100%;height: 100%;object-fit: cover;">
                </el-carousel-item>
            </el-carousel>
            <div class="operate-row">
                <div class="report-btn" style="cursor: pointer;" @click="toReport()">
                    <el-icon><EditPen /></el-icon>举报
                </div>
            </div>
        </div>
        <el-card class="forum_comment_box">
            <el-divider class="comment_divider" content-position="center">评论列表</el-divider>
            <div class="comment_add_box">
                <el-button class="comment_add" @click="commentClick" type="success">发表评论</el-button>
            </div>
            <div class="forum_comment_list">
                <div class="forum_comment" v-for="(item,index) in detailForm.childs" :key="index"
                    @mouseenter="commentEnter(index)" @mouseleave="commentLeave">
                    <div class="forum_comment_user">
                        <img v-if="item.avatarurl" class="forum_comment_user_avatar"
                            :src="baseUrl + item.avatarurl.split(',')[0]" alt="">
                        <img v-else class="forum_comment_user_avatar" src="@/assets/avatar.png" alt="">
                        <span class="forum_comment_username">{{item.username}}</span>
                    </div>
                    <div class="forum_comment_content" v-html="item.content"></div>
                    <div class="forum_comment_reply_view">
                        <div class="forum_comment_del" v-if="commentShowIndex==index&&item.userid==user.id"
                            @click="commentDelClick(item.id)">删除</div>
                        <div class="forum_comment_reply" v-if="commentShowIndex==index"
                            @click="commentReplyClick(item.id)">回复</div>
                    </div>
                    <div class="forum_comment_second_list" v-if="item.childs">
                        <el-divider class="forum_comment_second_divider" content-position="center">回复</el-divider>
                        <div class="forum_comment_second" v-for="(items,indexs) in item.childs" :key="indexs"
                            @mouseenter="commentEnter1(indexs)" @mouseleave="commentLeave1">
                            <div class="forum_comment_second_user">
                                <img v-if="items.avatarurl" class="forum_comment_second_user_avatar"
                                    :src="baseUrl + items.avatarurl.split(',')[0]" alt="">
                                <img v-else class="forum_comment_second_user_avatar" src="@/assets/avatar.png" alt="">
                                <span class="forum_comment_second_username">{{items.username}}</span>
                            </div>
                            <div class="forum_comment_second_content" v-html="items.content"></div>
                            <div class="forum_comment_second_reply_view">
                                <div class="forum_comment_second_del"
                                    v-if="commentShowIndex==index&&items.userid==user.id&&commentShowIndex1==indexs"
                                    @click="commentDelClick(items.id)">删除</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </el-card>
    </div>
    <el-dialog v-model="commentVisible" :title="'发表评论'" width="50%" destroy-on-close>
        <el-form class="add_form" :model="commentForm" label-width="120px">
            <el-row>
                <el-col :span="24">
                    <el-form-item prop="content" label="内容">
                        <editor :value="commentForm.content" placeholder="请输入评论"
                                class="list_editor" @change="commentChange"></editor>
                    </el-form-item>
                </el-col>
            </el-row>
        </el-form>
        <template #footer>
				<span class="formModel_btn_box">
					<el-button class="formModel_cancel" @click="commentVisible=false">关闭</el-button>
					<el-button class="formModel_confirm" type="primary" @click="commentSave">发表</el-button>
				</span>
        </template>
    </el-dialog>
    <el-dialog title="举报" v-model="reportVisible">
        <el-form :model="reportForm" :rules="reportRules" ref="reportFormRef">
            <el-form-item label="举报原因" label-width="80px" prop="reason">
                <el-input type="textarea" v-model="reportForm.reason" :rows="5"></el-input>
            </el-form-item>
            <el-form-item label="补充截图" label-width="80px">
                <uploads
                    action="file/upload"
                    tip="请上传封面"
                    style="width: 100%;text-align: left;"
                    :fileUrls="reportForm.images?reportForm.images:''"
                    @change="uploadSuccess">
                </uploads>
            </el-form-item>
        </el-form>
        <div slot="footer" class="dialog-footer" style="text-align: right;">
            <el-button @click="reportVisible = false">取 消</el-button>
            <el-button type="primary" @click="reportSave()">确 定</el-button>
        </div>
    </el-dialog>
</template>
<script setup>
import {
    ref,
    nextTick,
    getCurrentInstance,
    onMounted,
    computed,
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
import Img from "@/components/img.vue";
const context = getCurrentInstance()?.appContext.config.globalProperties;
//基础信息
const tableName = 'forum'
const formName = '论坛交流'
const router = useRouter()
const route = useRoute()
const sessionTable = localStorage.getItem('frontSessionTable')
const baseUrl = ref(context.$config.url)
//权限验证
const btnAuth = (e, a) => {
    if(context?.$toolUtil.isAuth(e, a)){
        return true
    }
    if(centerType.value){
        return context?.$toolUtil.isBackAuth(e,a)
    }
}
//返回
const backClick = () => {
    router.go(-1)
}
const detailForm = ref({})
const getDetail = () => {
    context?.$http({
        url: `forum/detail/${route.query.id}`,
        method: 'get'
    }).then(res => {
        detailForm.value = res.data.data
        if(detailForm.value.cover){
            detailForm.value.imgUrls = detailForm.value.cover.split(',').map(url=>{
                if(url && url.substr(0,4)=='http'){
                    return url
                }else{
                    return baseUrl.value + url
                }
            })
        }
    }).catch(err => {
        console.error('获取详情数据失败:', err)
    })
}
//评论
const commentForm = ref({
    content: '',
    parentid: '',
    userid: '',
    username: '',
    avatarurl: '',
})
const commentVisible = ref(false)
//重置评论
const resetCommentForm = () => {
    commentForm.value = {
        content: '',
        parentid: '',
        userid: user.value.id,
        username: context?.$toolUtil.storageGet('frontName'),
        avatarurl: context?.$toolUtil.storageGet('headportrait') ? context?.$toolUtil.storageGet('headportrait') : '',
    }
}
//发表评论
const commentClick = () => {
    resetCommentForm()
    commentForm.value.parentid = detailForm.value.id
    commentVisible.value = true
}
//回复按钮显示
const commentShowIndex = ref(-1)
const commentShowIndex1 = ref(-1)
const commentEnter = (index) => {
    commentShowIndex.value = index
}
const commentLeave = () => {
    commentShowIndex.value = -1
}
const commentEnter1 = (index) => {
    commentShowIndex1.value = index
}
const commentLeave1 = () => {
    commentShowIndex1.value = -1
}
//评论内容回调
const commentChange = (e)=>{
    commentForm.value.content = e
}
const sensitiveWordsArr = ref([])
const getSensitiveWords = ()=>{
    context.$http.get('sensitiveword/detail/1').then(res=>{
        if(res.data.data.content){
            sensitiveWordsArr.value = res.data.data.content.split(',')
        }
    })
}
getSensitiveWords()
//发表保存
const commentSave = () => {
    if(commentForm.value.content==''){
        context?.$toolUtil.message(`请输入内容`, 'error')
        return false
    }
    commentForm.value.title = detailForm.value.title
    for (var i = 0; i < sensitiveWordsArr.value.length; i++) {
        //全局替换
        var reg = new RegExp(sensitiveWordsArr.value[i], "g");
        //判断内容中是否包括敏感词
        if (commentForm.value.content.indexOf(sensitiveWordsArr.value[i]) > -1) {
            // 将敏感词替换为 **
            commentForm.value.content = commentForm.value.content.replace(reg, "**");
        }
    }
    context?.$http({
        url: 'forum/add',
        method: 'post',
        data: commentForm.value
    }).then(res => {
        context.$message.success(`发表成功`)
        getDetail()
        commentVisible.value = false
    })
}
//评论删除
const commentDelClick = (id = null) => {
    if (id) {
        ElMessageBox.confirm(`是否删除选中评论`, '提示', {
            confirmButtonText: '是',
            cancelButtonText: '否',
            type: 'warning',
        }).then(() => {
            context?.$http({
                url: `forum/delete`,
                method: 'post',
                data: [id]
            }).then(res => {
                context.$message.success('删除成功')
                getDetail()
            })
        }).catch(_ => {})
    }
}
//评论回复
const commentReplyClick = (id = null) => {
    if (id) {
        resetCommentForm()
        commentForm.value.parentid = id
        commentVisible.value = true
    }
}
const reportVisible = ref(false)
const reportFormRef = ref()
const reportForm = ref({
    forumId: '',
    title: '',
    userid:user.value.id,
    reportUserid: user.value.id,
    reportUsername: context?.$toolUtil.storageGet('frontName'),
    reportedUserid: '',
    reportedUsername: '',
    reason: '',
    images: '',
    suggestion: '',
    status: '待处理',
    reporttype: '主题帖举报'
})
const reportRules = ref({
    reason: [
        { required: true, message: '请输入举报理由', trigger: 'blur' }
    ]
})
//上传回调
const uploadSuccess=(e)=>{
    reportForm.value.images = e
}
const toReport = ()=>{
    if(!user.value.id)return context.$message.warning("请先登录")
    if(detailForm.value.userid == user.value.id)return context.$message.error("不能举报自己！")
    reportForm.value = {
        forumId: detailForm.value.id,
        title: detailForm.value.title,
        userid:user.value.id,
        reportUserid: user.value.id,
        reportUsername: context?.$toolUtil.storageGet('frontName'),
        reportedUserid: detailForm.value.userid,
        reportedUsername: detailForm.value.username,
        reason: '',
        images: '',
        suggestion: '',
        status: '待处理',
        reporttype: '主题帖举报'
    }
    reportVisible.value = true
}
const reportSave = ()=>{
    reportFormRef.value.validate((valid) => {
        if (valid) {
            context.$http.post('forumreport/add', reportForm.value).then(res => {
                if (res.data.code == 0) {
                    context.$message.success('举报信息已提交!');
                    reportVisible.value = false
                }
            });
        } else {
            return false;
        }
    });
}
// 判断是否从个人中心跳转
const centerType = ref(false)
const init = () => {
    if(route.query.centerType !== undefined && route.query.centerType !== ''){
        centerType.value = true
    }
    getDetail()
}
onMounted(()=>{
    init()
})
</script>
<style scoped lang="scss">
.operate-row{
    text-align: right;
    width: 100%;
    padding: 10px;
}
.report-btn{
    margin-left: auto;
    color: #999;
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
    width: 200px;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    padding: 20px 0;
    margin: 0 30px 0 0;
    border-radius: 0 0 8px 8px;
    box-shadow:0px 2px 4px -3px #ddd;
}

.forum_view .category {
    width: 100%;
    background: #fff;
    padding: 15px 10px;
    text-align: center;
    cursor:pointer;
    border-radius: 30px;
    border: 1px solid #ddd;
    margin: 0;
    font-size: 16px;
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
</style>