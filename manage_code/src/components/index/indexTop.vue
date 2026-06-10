<template>
	<div class="top_view">
		<div class="projectName">{{projectName}}</div>



			<el-dropdown class="avatar-container" trigger="hover">
				<div class="avatar-wrapper">
					<div class="nickname">欢迎 {{showName}}</div>
					<img class="user-avatar" :src="store.getters['user/avatar']">
					<el-icon class="el-icon-arrow-down">
						<arrow-down />
					</el-icon>
				</div>
				<template #dropdown>
					<el-dropdown-menu class="user-dropDown" slot="dropdown">
						<el-dropdown-item class="center" @click="centerClick" >
							个人中心
						</el-dropdown-item>
						<el-dropdown-item class="password" @click="updatepasswordClick">
							修改密码
						</el-dropdown-item>
						<el-dropdown-item class="front">
							<span style="display:block;" @click="frontClick">系统前台</span>
						</el-dropdown-item>
						<el-dropdown-item v-if="btnAuth('board','查看')">
							<span style="display:block;" @click="boardClick">数据看板</span>
						</el-dropdown-item>
						<el-dropdown-item class="backUp" v-if="role=='users'">
							<span style="display:block;" @click="backUp">数据备份</span>
						</el-dropdown-item>
						<el-dropdown-item class="loginOut">
							<span style="display:block;" @click="onLogout">退出登录</span>
						</el-dropdown-item>
					</el-dropdown-menu>
				</template>
			</el-dropdown>


		<el-dialog :title="remindForm.title" :append-to-body="true" v-model="remindVisibie" width="60%">
			<div v-html="remindForm.content"></div>
		</el-dialog>
	</div>
</template>

<script setup>
	import axios from 'axios'
	const moment = window.moment
	import {
		toRefs,
		defineEmits,
		getCurrentInstance,
		ref,
		onBeforeUnmount,
		onMounted,
		computed,
	} from 'vue';
	import {
		useRouter,
		useRoute
	} from 'vue-router';
	const route = useRoute()
	const router = useRouter()
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const baseUrl = ref(context.$config.url)
	const projectName = context.$project.projectName
	const emit = defineEmits(['collapseChange'])
	const role = context.$toolUtil.storageGet('sessionTable')
	const adminName = context.$toolUtil.storageGet('adminName')
	//权限验证
	const btnAuth = (e,a)=>{
		return context?.$toolUtil.isAuth(e,a)
	}

	const props = defineProps({
		collapse: Boolean
	})
	const {collapse} = toRefs(props)

	//获取用户信息
	import { useStore } from 'vuex'
	const store = useStore()
	const user = computed(()=>store.getters['user/session'])
	const avatar = ref(store.state.user.avatar)
	const showName = computed(()=>{
		return adminName
	})
	store.dispatch('user/getSession').then(()=>{
		avatar.value = store.state.user.avatar
	})
	const toggleClick = () => {
		emit('collapseChange')
	}
	// 数据备份
	const backUp = () =>{
		ElMessageBox.confirm(`是否备份数据库?`, '数据备份提示', {
			confirmButtonText: '是',
			cancelButtonText: '否',
			type: 'warning',
		}).then(()=>{
			axios.get(process.env.VUE_APP_BASE_API + '/mysqldump', {
			    headers: {
			      token: context?.$toolUtil.storageGet("Token")
			    },
			    responseType: "blob"
			  }).then(({data})=>{
				const binaryData = [];
				binaryData.push(data);
				const objectUrl = window.URL.createObjectURL(new Blob(binaryData, {
				    type: 'application/pdf;chartset=UTF-8'
				}))
				const a = document.createElement('a')
				a.href = objectUrl
				a.download = 'mysql.dmp'
				// a.click()
				// 下面这个写法兼容火狐
				a.dispatchEvent(new MouseEvent('click', {
				    bubbles: true,
				    cancelable: true,
				    view: window
				}))
				window.URL.revokeObjectURL(data)
				message.message("数据备份成功")
			})
		}).catch(_ => {})
	}
	// 退出登录
	const onLogout = () => {
		let toolUtil = context?.$toolUtil
		store.dispatch('delAllCachedViews')
		store.dispatch('delAllVisitedViews')
        store.dispatch('user/loginOut')
		toolUtil.storageClear()
		router.replace({
			name: "login"
		});
	}
	// 跳转前台
	const frontClick = () => {
        window.open(`${context.$config.url}client/index.html#/index/home`,'_blank')
	}
	// 跳转看板
	const boardClick = () => {
		router.push(`/dashBoard`)
	}
	// 个人中心
	const centerClick = () => {
		router.push(`/${role}Center`)
	}
	// 修改密码
	const updatepasswordClick = () => {
		router.push(`/updatepassword`)
	}
    const remindVisibie = ref(false)
    const remindForm = ref({})
    const timesAll = ref(null)
    const timesOnce = ref(null)
    const getRecommendAll = async ()=>{
        let res = await context.$http.get('popupremind/list',{
            params: {
                type: '全局'
            }
        })
        let list = res.data.data.list
        for (let x in list) {
            if (new Date()>new Date(list[x].remindTime)) {
                let obj = await context.$http.get('storeup/page',{
                    params: {
                        refid: list[x].id,
                        tablename: 'popupremind',
                        type: '61',
                    }
                })
                if (!obj.data.data.list.length) {
                    context.$notify({
                        title: list[x].title,
                        dangerouslyUseHTMLString: true,
                        message: list[x].brief,
                        duration: 0,
                        position: 'bottom-right',
                        onClick() {
                            remindForm.value = list[x]
                            remindVisibie.value = true
                        }
                    })
                    context.$http.post('storeup/add',{
                        userid: store.getters['user/session'].id,
                        refid: list[x].id,
                        tablename: 'popupremind',
                        name: list[x].title,
                        type: '61',
                        picture:''
                    })
                }
            }
        }
        timesAll.value = setTimeout(() => {
            getRecommendAll()
        }, 10000)
    }
    const getRecommendOnce = async ()=>{
        let res = await context.$http.get('popupremind/page',{
            params: {
                type: '私人'
            }
        })
        let list = res.data.data.list
        for (let x in list) {
            if (new Date()>new Date(list[x].remindTime)) {
                let obj = await context.$http.get('storeup/page',{
                    params: {
                        refid: list[x].id,
                        tablename: 'popupremind',
                        type: '61',
                    }
                })
                if (!obj.data.data.list.length) {
                    context.$notify({
                        title: list[x].title,
                        dangerouslyUseHTMLString: true,
                        message: list[x].brief,
                        duration: 0,
                        position: 'top-right',
                        onClick() {
                            remindForm.value = list[x]
                            remindVisibie.value = true
                        }
                    })
                    context.$http.post('storeup/add',{
                        userid: store.getters['user/session'].id,
                        refid: list[x].id,
                        tablename: 'popupremind',
                        name: list[x].title,
                        type: '61',
                        picture:''
                    })
                }
            }
        }
        timesOnce.value = setTimeout(() => {
            getRecommendOnce()
        }, 10000)
    }

    if(context.$toolUtil.storageGet('sessionTable') != 'users'){
        getRecommendAll()
        getRecommendOnce()
    }

    onBeforeUnmount(()=>{
        clearTimeout(timesAll.value)
        clearTimeout(timesOnce.value)
    })
</script>

<style lang="scss" scoped>
</style>
<style lang="scss">
/* 消息徽标容器 */
.message-badge-wrapper {
    margin-right: 15px;
    order: 10;
    position: relative;
    display: flex;
    align-items: center;
    cursor: pointer;
}

.message-badge-wrapper .message-icon {
    color: inherit;
    transition: opacity 0.3s;
}

.message-badge-wrapper:hover .message-icon {
    opacity: 0.8;
}

.message-badge-wrapper .message-badge {
    display: flex;
    align-items: center;
}

/* 徽标数字样式 */
.message-badge-wrapper :deep(.el-badge__content) {
    border: 2px solid #fff;
    font-size: 12px;
    font-weight: bold;
}
.top_view {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    padding: 16px 24px;
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%);
    font-size: 16px;
    color: #fff;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    position: relative;
    z-index: 100;
}

.top_view .projectName {
    position: relative;
    padding: 0 12px;
    line-height: 40px;
    margin-right: auto;
    font-size: 18px;
    color: #fff;
    font-weight: 600;
    letter-spacing: 0.5px;
}

.top_view .projectName:before {
    content: '';
    width: 40px;
    height: 40px;
    background: url(http://clfile.zggen.cn/20250721/e30a40d7f4074c2cb2b8c1f8775a5a39.webp);
    position: absolute;
    left: -8px;
    display: none;
    border-radius: 8px;
}

.top_view .currentDate {
    margin: 0 10px;
    color: rgba(255, 255, 255, 0.7);
    font-size: 13px;
}

.top_view .notice-btn {
    margin: 0 10px;
    background: none;
    border: none;
    color: rgba(255, 255, 255, 0.8);
}

.top_view img.user-avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    border: 2px solid rgba(255, 255, 255, 0.2);
}

.top_view .avatar-wrapper {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 12px;
    border-radius: 10px;
    transition: background 0.2s;
    cursor: pointer;
}
.top_view .avatar-wrapper:hover {
    background: rgba(255, 255, 255, 0.1);
}

.top_view .el-dropdown{
    color: inherit;
}
.top_view .el-dropdown .nickname {
    order: 2;
    color: #fff;
    font-size: 14px;
    font-weight: 500;
}

.top_view .avatar-wrapper>.el-icon {
    order: 3;
    color: rgba(255, 255, 255, 0.6);
}
.top_view iframe {
    width: 220px;
    height: 18px;
    color: rgba(255, 255, 255, 0.7);
}
.icon-xiaoxi1:before{
color: rgba(255, 255, 255, 0.8);
}

/* 重置顺序 */
.el-dropdown-menu{
    display: flex;
    flex-wrap: wrap;
    flex-direction: column;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
    padding: 6px;
}
.el-dropdown-menu__item {
    border-radius: 8px;
    padding: 8px 16px;
    font-size: 14px;
    transition: all 0.15s;
}
.el-dropdown-menu__item:hover {
    background: #f0f7ff;
    color: #3b82f6;
}
/* 个人中心 */
li.center.el-dropdown-menu__item {
    order: 3;
}
/* 修改密码 */
li.password.el-dropdown-menu__item {
    order: 4;
}
/* 数据备份 */
li.backUp.el-dropdown-menu__item {
    order: 2;
}
/* 数据分析 */
li.dataAnalysis.el-dropdown-menu__item {
    order: 1;
}
/* 退出登录 */
li.loginOut.el-dropdown-menu__item {
    order: 11;
    color: #ef4444;
}
li.loginOut.el-dropdown-menu__item:hover {
    background: #fef2f2;
    color: #ef4444;
}

</style>