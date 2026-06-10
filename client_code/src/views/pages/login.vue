<template>
    <div class="login_view">
<div class="box">
   
    <div class="form" style="z-index: 1;">
        <div class="logo"></div>
        <div class="tip">Welcome</div>
        <div class="projectName">{{projectName}}</div>
        <div class="form-inner">
				<div class="form-item userName" v-if="loginType==1">
					<div class="label">
						账号：
					</div>
					<el-input class="item-input" v-model="loginForm.username" placeholder="请输入账号" name="username" />
				</div>

				<div class="form-item password" v-if="loginType==1">
					<div class="label">
						密码：
					</div>
					<el-input class="item-input" v-model="loginForm.password" type="password" show-password placeholder="请输入密码"  />
				</div>

				
				<div class="remember_view" v-if="loginType==1">
					<el-checkbox v-model="rememberPassword" label="记住密码" size="large" :true-label="true"
						:false-label="false" />
				</div>

				<div class="form-item roles" v-if="userList.length>1">
					<div class="role" :style="{'width':'calc(100% / '+userList.length+')'}"
						:class="loginForm.role==item.roleName?'tabActive':''" v-for="(item,index) in userList"
						:key="index" @click="tabClick(item.roleName)">{{item.roleName}}</div>
				</div>

				<el-button class="login" v-if="loginType==1" @click="handleLogin">登录</el-button>


            <div class="forget-row">
                <div class="register-row">
                    <el-button class="register" @click="handleRegister('yonghu')">注册用户</el-button>

                </div>

            </div>
        </div>
    </div>
</div>
    </div>
</template>
<script setup>
	import {
		ref,
		getCurrentInstance,
		nextTick,
		onMounted,
	} from "vue";
	import {
		useStore
	} from 'vuex';
	const store = useStore()
    const projectName = ref(`基于Python的医疗健康数据分析系统的设计与实现`)
	import menu from '@/utils/menu'
	const userList = ref([])
	const menus = ref([])
	const loginForm = ref({
		role: '',
		username: '',
		password: ''
	})
	const tableName = ref('')
	const loginType = ref(1)
	//是否记住密码
	const rememberPassword = ref(false)
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	//注册
    const handleRegister = (tableName) => {
    	context?.$router.push(`/${tableName}Register`)
    }
	//登录用户tab切换
	const tabClick = (role) => {
		loginForm.value.role = role
	}
	const handleLogin = () => {
		if (!loginForm.value.username) {
			context?.$toolUtil.message('请输入用户名', 'error')
			return;
		}
		if (!loginForm.value.password) {
			context?.$toolUtil.message('请输入密码', 'error')
			return;
		}
		if (userList.value.length > 1) {
			if (!loginForm.value.role) {
				context?.$toolUtil.message('请选择角色', 'error')
				return;
			}
			for (let i = 0; i < menus.value.length; i++) {
				if (menus.value[i].roleName == loginForm.value.role) {
					tableName.value = menus.value[i].pathName||menus.value[i].tableName;
				}
			}
		} else {
			tableName.value = userList.value[0].pathName||userList.value[0].tableName;
			loginForm.value.role = userList.value[0].roleName;
		}
				login()
	}
	const login = () => {
		// Build login params based on table type
		let loginParams = '';
		if (tableName.value === 'yonghu') {
			loginParams = `yonghuzhanghao=${loginForm.value.username}&mima=${loginForm.value.password}`;
		} else if (tableName.value === 'yisheng') {
			loginParams = `zhanghao=${loginForm.value.username}&mima=${loginForm.value.password}`;
		} else {
			loginParams = `username=${loginForm.value.username}&password=${loginForm.value.password}`;
		}
		context?.$http({
			url: `${tableName.value}/login?${loginParams}`,
			method: 'post'
		}).then(res => {
			//是否保存当前账号密码至缓存
			if (rememberPassword.value) {
				let loginForm1 = JSON.parse(JSON.stringify(loginForm.value))
				context?.$toolUtil.storageSet("frontLoginForm", JSON.stringify(loginForm1));
			} else {
				context?.$toolUtil.storageRemove("frontLoginForm")
			}
			context?.$toolUtil.storageSet("frontToken", res.data.token);
			context?.$toolUtil.storageSet("frontRole", loginForm.value.role);
			context?.$toolUtil.storageSet("frontSessionTable", tableName.value);
			store.dispatch('user/getSession')
			let path = context?.$toolUtil.storageGet('toPath')
			if (path && path!='/login') {
				context?.$router.replace(path)
				context?.$toolUtil.storageRemove('toPath')
				return
			}
			context?.$router.replace(`/index/${tableName.value}Center`)
		},err=>{
		})
	}
	//获取菜单
	const getMenu= async ()=> {
		let arr = menu.list()
		if(!arr){
			let res = await context?.$http.get("menu/list")
			context?.$toolUtil.storageSet("menus", res.data.data.list[0].menujson);
			arr = JSON.parse(res.data.data.list[0].menujson)
		}
		menus.value = arr
		for (let i = 0; i < menus.value.length; i++) {
			if (menus.value[i].hasFrontLogin=='是') {
				userList.value.push(menus.value[i])
			}
		}
    }
	//初始化
	const init = async () => {
		await getMenu();
		//获取缓存是否有保存的账号密码
		let form = context?.$toolUtil.storageGet('frontLoginForm')
		if (form) {
			loginForm.value = JSON.parse(form)
            rememberPassword.value = false
		}else {
			loginForm.value.role = userList.value[0].roleName
		}
	}
	onMounted(()=>{
		init()

	})
</script>

<style lang="scss">
	.login_view {
        background-image: url("http://clfile.zggen.cn/20250922/64395de4f30b4749945948e32b6c0d0b.png")!important;
	}
.login_view {
  background:url() no-repeat center top / 100% 100%;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content:flex-end;
    position: relative;
    overflow: hidden;
}

.login_view .form {
    background: none;
    padding: 30px;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    position: relative;
    overflow: hidden;
    flex: 1;
    
}

.login_view .projectName {
    font-size: 24px;
    width: 100%;
    text-align: center;
    margin-top: 0px;
    font-weight: 700;
    margin-bottom: 30px;
}

.login_view .tip {
    width: 100%;
    text-align: center;
    margin-top: 0px;
    color: #000;
    font-size: 26px;
    font-weight: 700;
}

.login_view .form-item {
    width: 100%;
    display: flex;
    align-items: center;
    margin-top: 20px;
    background: #f8f8f8;
    border: 1px solid #999;
    padding: 0 10px;
    border-radius: 6px;
    line-height: 50px;
}

.login_view .el-input__wrapper {
    border: none;
    outline: none;
    box-shadow: none!important;
    background: none;
}

.login_view .label {
    color: var(--theme);
    padding: 0 10px;
    white-space: nowrap;
    width: 60px;
    text-align: center;
    flex-shrink: 0;
}

.login_view .code-info {
    width: 120px;
    background-image: linear-gradient(135deg, #98D7C2 0%, #E8C7C7 100%);
    flex-shrink: 0;
    display: flex;
    justify-content: space-around;
    font-size: 20px;
    position: absolute;
    right: -140px;
    border-radius: 10px;
}

.login_view .form-item.code {
    margin-right: 140px;
    position: relative;
    width: calc(100% - 140px);
}

.login_view .form-item.roles {
    position: relative;
    background: none;
    border: none;
    display: flex;
    gap: 20px;
    padding: 0;
    margin-top: 50px;
}

.login_view .el-radio.role {
    background: #fff;
    border: 1px solid #eee;
    padding: 10px;
    flex: 1;
    margin-right: 0;
    border-radius: 8px;
}

.login_view .form-item.roles:before {
    content: '';
    background-image: url(http://clfile.zggen.cn/20250817/34e3cbe2ea38413a9001923a84ce77fe.webp);
    background-size: contain;
    background-position: center;
    height: 30px;
    position: absolute;
    top: -40px;
    left: 0;
    text-align: center;
    width: 100%;
}

.login_view .login {
    width: 100%;
    margin-top: 20px;
    height: 50px;
    background: var(--theme);
    border: none;
    color: #fff;
    font-size: 18px;
}
.login_view .el-button.face{
    width: 100%;
    margin-top: 20px;
    height: 50px;
    background: var(--theme);
    border: none;
    color: #fff;
    font-size: 18px;
    margin-left: 0;
}

.login_view .forget-row {
    width: 100%;
    display: flex;
    justify-content: space-between;
    margin-top: 20px;
}

.login_view .register {
    background: none;
    border: none;
}

.login_view .forget {
    background: none;
    border: 0;
    position: relative;
}

.login_view .logo {
    background-image: url(http://clfile.zggen.cn/20250817/c7f4917b88074efa96eed5ca0b734ac4.webp);
    background-size: 100% 100%;
    width: 50px;
    height: 50px;
}

.login_view .img {
    background: url(http://clfile.zggen.cn/20250817/80398b9b44024bfc8516fe0de27cacf6.webp);
    height: 100%;
    background-size: contain;
    background-repeat: no-repeat;
    background-color: #ebead6;
    flex: 1;
}

.login_view .box {
    display: flex;

    width: 66.15vw;
    height: 700px;
    overflow: hidden;
}

.login_view .form-inner {
    width: 520px;
    background: #FFFFFF;
box-shadow: 0px 0px 10px 0px rgba(1,153,132,0.3);
border-radius: 0px 0px 0px 0px;
    padding:40px;
}

.login_view .form-item:hover {
    border-color: var(--theme);
}

.login_view .role {
    text-align: center;
    background: #f8f8f8;
    border: 1px solid #999;
    line-height: 30px;
    color: #999;
    border-radius: 6px;
}

.login_view .role.tabActive {
    color: var(--theme);
    border-color: var(--theme);
}

.login_view .remember_view {
    height: 20px;
    text-align: center;
}


.login_view .logo {
    display:none;
}

.login_view .tip{
    display:none;
}
</style>