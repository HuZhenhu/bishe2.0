<template>
    <div class="center-page">
        <div class="breadcrumb-wrapper">
            <div class="bread_view">
                <el-breadcrumb separator=">" class="breadcrumb">
                    <el-breadcrumb-item class="first_breadcrumb" :to="{ path: '/' }">首页</el-breadcrumb-item>
                    <el-breadcrumb-item class="second_breadcrumb">{{formName}}</el-breadcrumb-item>
                </el-breadcrumb>
            </div>
        </div>

        <div class="center_view">
            <div class="usersView">
                <div class="usersTabView">
                    <div class="usersTab" :class="tabIndex=='center'?'usersTabActive':''" @click="tabClick({tableName:'center'})">个人中心</div>
                    <div class="usersTab" :class="tabIndex=='updatePassword'?'usersTabActive':''" @click="tabClick({tableName:'updatePassword'})">修改密码</div>
                    <template v-for="(item,index) in menuList">
                        <div v-if="item.child.length>1" class="usersTab" @mouseenter="usersTabHover(index)" @mouseleave="usersTabLeave">
                            {{item.menu}}
                            <el-collapse-transition>
                                <div class="usersTabHoverView" v-if="usersTabIndex==index">
                                    <div class="usersTabHoverTab" v-for="(items,indexs) in item.child" @click="tabClick(items)">
                                        {{items.menu}}
                                    </div>
                                </div>
                            </el-collapse-transition>
                        </div>
                        <div v-else-if="hasBack(item.child[0])" class="usersTab" @click="tabClick(item.child[0])">
                            {{item.child[0].menu}}
                        </div>
                    </template>
                </div>
                <div class="usersBox updateInfo" v-if="tabIndex=='center'">
                    <div class="form-card">
                        <div class="card-header">
                            <h3><i class="el-icon-user"></i> 个人信息</h3>
                        </div>
                        <el-form class="usersForm" ref="userFormRef" :model="userForm" label-width="120px" :rules="rules">
                            <el-row :gutter="20">
                                <el-col :span="12">
                                    <el-form-item prop="yonghuzhanghao" label="用户账号">
                                        <el-input class="list_inp" v-model="userForm.yonghuzhanghao" placeholder="用户账号" readonly></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item prop="yonghuxingming" label="用户姓名">
                                        <el-input class="list_inp" v-model="userForm.yonghuxingming" placeholder="用户姓名"></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item label="性别" prop="xingbie">
                                        <el-select class="list_sel" v-model="userForm.xingbie" placeholder="请选择性别" style="width:100%;">
                                            <el-option v-for="(item,index) in xingbieLists" :label="item" :value="item"></el-option>
                                        </el-select>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item prop="shoujihaoma" label="手机号码">
                                        <el-input class="list_inp" v-model="userForm.shoujihaoma" placeholder="手机号码"></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item prop="nianling" label="年龄">
                                        <el-input class="list_inp" v-model="userForm.nianling" placeholder="年龄"></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item prop="jinjilianxiren" label="紧急联系人">
                                        <el-input class="list_inp" v-model="userForm.jinjilianxiren" placeholder="紧急联系人"></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="24">
                                    <el-form-item prop="touxiang" label="头像">
                                        <uploads action="file/upload" tip="请上传头像" style="width: 100%;text-align: left;" :fileUrls="userForm.touxiang?userForm.touxiang:''" @change="touxiangUploadSuccess"></uploads>
                                    </el-form-item>
                                </el-col>
                            </el-row>
                            <div class="formModel_btn_box">
                                <el-button class="formModel_confirm" @click="updateSession">更新信息</el-button>
                                <el-button class="formModel_cancel" @click="loginout" type="danger">退出登录</el-button>
                            </div>
                        </el-form>
                    </div>
                </div>
                <div class="usersBox updatePassword" v-if="tabIndex=='updatePassword'">
                    <div class="form-card">
                        <div class="card-header">
                            <h3><i class="el-icon-lock"></i> 修改密码</h3>
                        </div>
                        <el-form class="usersForm" ref="passwordFormRef" :model="passwordForm" label-width="120px" :rules="passwordRules">
                            <el-row :gutter="20">
                                <el-col :span="12">
                                    <el-form-item label="原密码" prop="mima">
                                        <el-input class="list_inp" v-model="passwordForm.mima" placeholder="原密码" type="password"></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item label="新密码" prop="newmima">
                                        <el-input class="list_inp" v-model="passwordForm.newmima" placeholder="新密码" type="password"></el-input>
                                    </el-form-item>
                                </el-col>
                                <el-col :span="12">
                                    <el-form-item label="确认密码" prop="newmima2">
                                        <el-input class="list_inp" v-model="passwordForm.newmima2" placeholder="确认密码" type="password"></el-input>
                                    </el-form-item>
                                </el-col>
                            </el-row>
                            <div class="formModel_btn_box">
                                <el-button class="formModel_confirm" @click="updatePassword">修改密码</el-button>
                            </div>
                        </el-form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
const moment = window.moment
import { ref, getCurrentInstance, watch, onUnmounted, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useStore } from 'vuex'
const store = useStore()
import menu from '@/utils/menu'
const context = getCurrentInstance()?.appContext.config.globalProperties;
const baseUrl = ref(context.$config.url)
const route = useRoute()
const router = useRouter()
const tableName = 'yonghu'
const formName = '个人中心'
const uploadUrl = context.$config.url + 'file/upload'
const userFormRef = ref(null)
const userForm = ref({})
const btnAuth = (e, a) => {
    return context?.$toolUtil.isBackAuth(e, a)
}
const passwordFormRef = ref(null)
const passwordForm = ref({ mima: '', newmima: '', newmima2: '' })
const passwordRules = ref({
    mima: [{ required: true, message: '请输入', trigger: 'blur' }],
    newmima: [{ required: true, message: '请输入', trigger: 'blur' }],
    newmima2: [{ required: true, message: '请输入', trigger: 'blur' }],
})
const rules = ref({
    yonghuzhanghao: [{ required: true, message: '请输入', trigger: 'blur' }],
    mima: [{ required: true, message: '请输入', trigger: 'blur' }],
    touxiang: [],
    yonghuxingming: [{ required: true, message: '请输入', trigger: 'blur' }],
    xingbie: [{ required: true, message: '请输入', trigger: 'blur' }],
    shoujihaoma: [{ validator: context.$toolUtil.validator.mobile, trigger: 'blur' }],
    nianling: [],
    jinjilianxiren: [],
    sfsh: [],
    shhf: [],
})
const getSession = () => {
    context?.$http({
        url: `${context?.$toolUtil.storageGet('frontSessionTable')}/session`,
        method: 'get'
    }).then(res => {
        context?.$toolUtil.storageSet('userid', res.data.data.id)
        context?.$toolUtil.storageSet("frontName", res.data.data.yonghuxingming || res.data.data.yonghuzhanghao)
        context?.$toolUtil.storageSet('headportrait', res.data.data.touxiang || '')
        userForm.value = res.data.data
    })
}
const tabIndex = ref('center')
const tabClick = (item) => {
    if (item.tableName == 'center') { tabIndex.value = 'center'; return }
    if (item.tableName == 'updatePassword') {
        passwordForm.value = { mima: '', newmima: '', newmima2: '' }
        tabIndex.value = 'updatePassword'; return
    }
    if (item.tableName == 'examrecord' && item.menuJump == '22') { router.push(`/index/examfailrecord?centerType=1`); return }
    if (item.tableName == 'forum' && item.menuJump == '14') { router.push(`/index/forumList?centerType=1&myType=1`); return }
    router.push(`/index/${item.classname || item.tableName}List?centerType=1${item.menuJump ? '&menuJump=' + item.menuJump : ''}`)
}
const hasBack = (menu) => { return true }
const updatePassword = async () => {
    passwordFormRef.value.validate(async (valid) => {
        if (valid) {
            var nowpassword = ''
            await context?.$http({ url: 'encrypt/md5?text=' + passwordForm.value.mima, method: 'get' }).then(res => { nowpassword = res.data.data })
            if (nowpassword != userForm.value.mima) { context?.$toolUtil.message('原密码不正确', 'error'); return false }
            if (passwordForm.value.newmima != passwordForm.value.newmima2) { context?.$toolUtil.message('两次输入密码不一致', 'error'); return false }
            if (passwordForm.value.mima == passwordForm.value.newmima) { context?.$toolUtil.message('新密码不能与原密码相同', 'error'); return false }
            userForm.value.mima = passwordForm.value.newmima
            store.dispatch('user/update', userForm.value).then(res => {
                if (res?.data && res.data.code == 0) {
                    context?.$toolUtil.message('更新成功', 'success')
                    passwordForm.value = { mima: '', newmima: '', newmima2: '' }
                    getSession()
                }
            })
        }
    })
}
const menuList = ref([])
const role = ref('')
const touxiangUploadSuccess = (e) => { userForm.value.touxiang = e }
const xingbieLists = ref([])
const init = () => {
    const menus = menu.list()
    let arr = []
    if (menus) { menuList.value = menus }
    role.value = context?.$toolUtil.storageGet('frontRole')
    for (let i = 0; i < menuList.value.length; i++) {
        if (menuList.value[i].roleName == role.value) { arr = menuList.value[i].backMenu; break }
    }
    menuList.value = arr
    xingbieLists.value = "男,女".split(',')
    getSession()
}
const usersTabIndex = ref(-1)
const usersTabHover = (index) => { usersTabIndex.value = index }
const usersTabLeave = () => { usersTabIndex.value = -1 }
const editorChange = (e, name) => { userForm.value[name] = e }
const updateSession = () => {
    userFormRef.value.validate((valid) => {
        if (valid) {
            if (userForm.value.touxiang != null) { userForm.value.touxiang = userForm.value.touxiang.replace(new RegExp(context?.$config.url, "g"), ""); }
            store.dispatch('user/update', userForm.value).then(res => {
                if (res?.data && res.data.code == 0) { context?.$toolUtil.message('更新成功', 'success'); getSession() }
            })
        }
    })
}
const loginout = () => {
    context?.$toolUtil.message('退出成功', 'success')
    context?.$toolUtil.storageClear()
    router.replace('/index/home')
}
init()
</script>

<style lang="scss" scoped>
.center-page {
    padding: 20px;
    background: #f5f7fa;
    min-height: 100vh;
    box-sizing: border-box;
}
.breadcrumb-wrapper { margin-bottom: 20px; }
.bread_view .breadcrumb { display: flex; align-items: center; }
.center_view { width: 100%; }
.center_view .usersView { display: flex; gap: 20px; align-items: flex-start; }
.center_view .usersView .usersBox { flex: 1; min-height: 500px; }
.form-card {
    background: #fff;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    min-height: 450px;
}
.card-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 24px;
    padding-bottom: 16px;
    border-bottom: 1px solid #f0f0f0;
}
.card-header h3 { margin: 0; display: flex; align-items: center; gap: 8px; font-size: 18px; font-weight: 600; color: #333; }
.card-header i { color: #667eea; font-size: 22px; }
.center_view .usersView .usersBox .usersForm { width: 100%; }
.usersForm .el-form-item { margin-bottom: 20px; }
.usersForm .el-form-item .el-form-item__label { font-size: 14px; color: #666; font-weight: 500; }
.usersForm .el-input__wrapper { border-radius: 8px; box-shadow: none; border: 1px solid #e8e8e8; }
.usersForm .el-input__wrapper:hover, .usersForm .el-input__wrapper.is-focus { border-color: #667eea; box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1); }
.formModel_btn_box { display: flex; gap: 12px; margin-top: 30px; padding-top: 20px; border-top: 1px solid #f0f0f0; }
.formModel_confirm { height: 40px; padding: 0 30px; border-radius: 8px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border: none; color: #fff; }
.formModel_confirm:hover { opacity: 0.9; }
.formModel_cancel { height: 40px; padding: 0 30px; border-radius: 8px; background: #ff4d4f; border: none; color: #fff; }
.formModel_cancel:hover { opacity: 0.9; }
.usersTabView {
    width: 220px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 16px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    flex-shrink: 0;
    box-shadow: 0 4px 20px rgba(102, 126, 234, 0.3);
    min-height: 400px;
}
.usersTabView .usersTab {
    padding: 12px 16px;
    cursor: pointer;
    color: rgba(255, 255, 255, 0.8);
    text-align: center;
    border-radius: 8px;
    transition: all 0.3s;
    font-size: 14px;
}
.usersTabView .usersTab:hover { background: rgba(255, 255, 255, 0.15); color: #fff; }
.usersTabView .usersTab.usersTabActive { background: rgba(255, 255, 255, 0.95); color: #667eea; font-weight: 600; }
.usersTabView .usersTabHoverView { background: rgba(0, 0, 0, 0.2); border-radius: 8px; margin-top: 4px; }
.usersTabView .usersTabHoverTab { padding: 10px 16px; font-size: 13px; color: rgba(255, 255, 255, 0.9); }
.usersTabView .usersTabHoverTab:hover { color: #fff; }
@media (max-width: 992px) {
    .center_view .usersView { flex-direction: column; }
    .usersTabView { width: 100%; flex-direction: row; flex-wrap: wrap; }
    .usersTab { flex: 1; min-width: 120px; }
}
@media (max-width: 768px) {
    .center-page { padding: 12px; }
    .form-card { padding: 16px; border-radius: 12px; }
    .card-header h3 { font-size: 16px; }
    .usersForm :deep(.el-col) { width: 100% !important; }
    .formModel_btn_box { flex-direction: column; }
    .formModel_confirm, .formModel_cancel { width: 100%; }
}
</style>