<template>
	<div class="login_view">

 <div class="form" style="z-index: 1;">
    <div class="logo"></div>
    <div class="projectName">{{projectName}}</div>
    <div class="tip">请登录以继续</div>

				<div class="form-item roles" v-if="userList.length>1">
					<div class="role" :style="{'width':'calc(100% / '+userList.length+')'}"
						:class="loginForm.role==item.roleName?'tabActive':''" v-for="(item,index) in userList"
						:key="index" @click="tabClick(item.roleName)">{{item.roleName}}</div>
				</div>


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
					<el-input class="item-input" v-model="loginForm.password" type="password" show-password placeholder="请输入密码" @keydown.enter.native="handleLogin"  />
				</div>



        <div class="forget-row" v-if="userList.some(u => u.pathName === 'yisheng' || u.tableName === 'yisheng')">
        <div class="register-row">
                    <el-button class="register" @click="handleRegister('yisheng')">注册医生</el-button>

        </div>

    </div>
				<el-button class="login" v-if="loginType==1" @click="handleLogin">登录</el-button>



    <div class="form-circle1"></div>
    <div class="form-circle2"></div>
</div>
<div class="circle1"></div>
<div class="circle2"></div>


	</div>
</template>
<script setup>
	import {
		ref,
		getCurrentInstance,
		nextTick,
		onMounted,
		onUnmounted,
	} from "vue";
	import { useStore } from 'vuex'
	const store = useStore()
	const projectName = ref(`基于Python的医疗健康数据分析系统的设计与实现`)
	const userList = ref([])
	const menus = ref([])
	const loginForm = ref({
		role: '',
		username: '',
		password: ''
	})
	const tableName = ref('')
	const loginType = ref(1)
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
		// 8081端口只允许管理员登录
		if (tableName.value !== 'users') {
			context?.$toolUtil.message('此端口仅限管理员登录，医生和用户请从其他端口登录', 'error')
			return;
		}
		login()
	}
	const login = () => {
		// 根据table类型设置登录参数
		let loginParams = ''
		if (tableName.value === 'yisheng') {
			loginParams = `zhanghao=${loginForm.value.username}&mima=${loginForm.value.password}`
		} else {
			loginParams = `username=${loginForm.value.username}&password=${loginForm.value.password}`
		}
		context?.$http({
			url: `${tableName.value}/login?${loginParams}`,
			method: 'post'
		}).then(res => {
			context?.$toolUtil.storageSet("Token", res.data.token);
			context?.$toolUtil.storageSet("role", loginForm.value.role);
			context?.$toolUtil.storageSet("sessionTable", tableName.value);
			context?.$toolUtil.storageSet("adminName", loginForm.value.username);
            //vuex中获取用户信息并保存
			store.dispatch('user/getSession').then(res=>{
				// 更新为真实姓名
				let session = store.getters['user/session']
				if(tableName.value == 'yonghu'){
					context?.$toolUtil.storageSet("adminName", session.yonghuxingming || loginForm.value.username);
				} else if(tableName.value == 'yisheng'){
					context?.$toolUtil.storageSet("adminName", session.xingming || loginForm.value.username);
				}
                context?.$router.push('/')
            })
		}, err => {
		})
	}
	//获取菜单
	const getMenu=()=> {
      let params = {
        page: 1,
        limit: 1,
        sort: 'id',
      }

      context?.$http({
        url: "menu/list",
        method: "get",
        params: params
      }).then(res => {
          menus.value = JSON.parse(res.data.data.list[0].menujson)
          for (let i = 0; i < menus.value.length; i++) {
            if (menus.value[i].hasBackLogin=='是') {
              // 8081端口只显示管理员角色
              if (menus.value[i].pathName === 'users' || menus.value[i].tableName === 'users') {
                userList.value.push(menus.value[i])
              }
            }
          }
          if (userList.value.length > 0) {
            loginForm.value.role = userList.value[0].roleName
          }
          context?.$toolUtil.storageSet("menus", JSON.stringify(menus.value));
      })
    }
	//初始化
	const init = () => {
		getMenu();
	}
	onMounted(()=>{
		init()


	})
</script>

<style lang="scss">
.login_view {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 50%, #1e40af 100%)!important;
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items:center;
    position: relative;
    overflow: hidden;
    background-size:100% 100%;
    background-repeat:no-repeat;
}

.login_view .form {
    width: 480px;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(20px);
    border-radius: 20px;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.3);
    display: block;
    overflow: auto;
    position: relative;
    padding: 48px 40px;
    z-index: 10;
}

.login_view .projectName {
    width: 100%;
    height: auto;
    font-weight: 700;
    font-size: 22px;
    color: #0f172a;
    line-height: 1.4;
    text-align: center;
    margin: 0 auto 8px;
    letter-spacing: -0.5px;
}

.login_view .tip {
    font-size: 14px;
    width: 100%;
    text-align: center;
    margin-top: 4px;
    margin-bottom: 32px;
    color: #64748b;
    display: block;
}

.login_view .form-item {
    display: flex;
    align-items: center;
    margin: 0 auto 16px;
    border: 1.5px solid #e2e8f0;
    padding: 0px;
    border-radius: 10px;
    line-height: 40px;
    width: 380px;
    height: 44px;
    transition: border-color 0.2s, box-shadow 0.2s;
    background: #fff;
}
.login_view .form-item:focus-within {
    border-color: #3b82f6;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.login_view .el-input__wrapper {
    border: none;
    outline: none;
    box-shadow: none!important;
    border-radius: 0 10px 10px 0;
}

.login_view .label {
    background: #f1f5f9;
    color: #475569;
    padding: 0 14px;
    font-size: 14px;
    font-weight: 500;
    border-right: 1.5px solid #e2e8f0;
    height: 100%;
    display: flex;
    align-items: center;
    white-space: nowrap;
    border-radius: 8px 0 0 8px;
}

.login_view .code-info {
    width: 120px;
    background-image: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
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
}

.login_view .form-item.roles {
    position: relative;
    background: none;
    border: none;
    display: flex;
    gap: 20px;
    padding: 0;
    margin-top: 20px;
    margin-bottom: 0;
}

.login_view .el-radio.role {
    background: #fff;
    border: 1.5px solid #e2e8f0;
    padding: 10px;
    flex: 1;
    margin-right: 0;
    border-radius: 10px;
}

.login_view .form-item.roles:before {
    content: '选择角色';
    position: absolute;
    top: -40px;
    left: 0;
    color: #64748b;
    font-weight: 500;
}

.login_view .login {
    width: 380px;
    margin: 24px auto 0;
    height: 48px;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    border: none;
    color: #fff;
    font-size: 16px;
    font-weight: 600;
    border-radius: 10px;
    display: block;
    transition: all 0.2s;
    letter-spacing: 2px;
}
.login_view .login:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 20px rgba(59, 130, 246, 0.3);
}
.login_view .el-button.face{
    width: 380px;
    margin: 20px auto 0;
    height: 48px;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    border: none;
    color: #fff;
    font-size: 16px;
    font-weight: 600;
    border-radius: 10px;
    margin-left:auto !important;
    margin-right:auto !important;
    display: block!important;
}

.login_view .forget-row {
    width: 380px;
    display: flex;
    justify-content: space-between;
    margin: 16px auto 0;
}

.login_view .register {
    background: none;
    border: none;
    color: #3b82f6;
    font-weight: 500;
}

.login_view .forget {
    background: none;
    border: 0;
    color: #3b82f6;
}

.login_view .form-circle1 {
    position: absolute;
    right: -34px;
    top: -32px;
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(59, 130, 246, 0.05) 100%);
    width: 140px;
    height: 140px;
    border-radius: 50%;
    z-index: -1;
}

.login_view .form-circle2 {
    position: absolute;
    left: -34px;
    bottom: -32px;
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.08) 0%, rgba(59, 130, 246, 0.03) 100%);
    width: 140px;
    height: 140px;
    border-radius: 50%;
    z-index: -1;
}

.login_view .logo {
    background: url(http://clfile.zggen.cn/20250725/889d208e5ddd4107bce6600713cdf6d1.webp);
    background-size: 100% 100%;
    width: 72px;
    height: 72px;
    margin: 0 auto 16px;
    display: block;
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
}

.login_view .circle1 {
    position: absolute;
    left: 10%;
    top: 15%;
    background: rgba(59, 130, 246, 0.06);
    width: 300px;
    height: 300px;
    border-radius: 50%;
    z-index: 1;
    animation: float 6s ease-in-out infinite;
}

.login_view .circle2 {
    position: absolute;
    right: 10%;
    bottom: 15%;
    background: rgba(59, 130, 246, 0.04);
    width: 400px;
    height: 400px;
    border-radius: 50%;
    z-index: 0;
    animation: float 8s ease-in-out infinite reverse;
}

@keyframes float{
    0%,100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-15px);
    }
 }


.circle1 {
    display:none;
}

.circle2 {
    display:none;
}

.login_view .projectName {
     width: 100%;
     height: auto;
     font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
     font-weight: 700!important;
     font-size: 22px;
     color: #0f172a;
     line-height: 1.4;
     text-align: center;
     font-style: normal;
     text-transform: none;
}

.login_view .form-item{
    width:380px!important;
    height:44px;
    margin:0 auto 16px;
    align-items: center;
    background: #fff;
    border: 1.5px solid #e2e8f0!important;
}

.login_view .label {
    height:44px!important;
}

.login_view svg {
    width:20px!important;

}

.login_view .el-input.item-input {
    height:44px!important;
}

.login_view button.el-button.login {
    width: 380px;
    height: 48px;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    border-radius: 10px;
    margin-left:auto!important;
    margin-right: auto!important;
    display: block!important;
}

.login_view button.el-button.face {
    width: 380px!important;
    height: 48px!important;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    border-radius: 10px!important;
    margin-left:auto !important;
    margin-right:auto !important;
    display: block!important;
}

.login_view .form-item.userName {
    margin: 20px auto 16px;
}

.login_view .code-info {
    width: 120px;
    background-image: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    flex-shrink: 0;
    display: flex;
    justify-content: space-around;
    font-size: 20px;
    position: absolute;
    right: -0px!important;
    border-radius:0px!important;
    height:44px!important;
}
.login_view button.el-button.login {
    margin-top:24px;

}

.login_view button.el-button.face {
    margin-top:24px!important;

}
.login_view .form-item{
    margin:0 auto 16px!important;
}

.login_view .projectName {
    margin:0 auto 4px auto!important;
}

.login_view .tip {
    margin-bottom: 28px;
}

.login_view .forget-row {
    width:380px!important;
    margin-left:auto;
    margin-right:auto;
    margin-top: 16px;
}



.login_view button.el-button.register {
    padding:0px;
    font-size: 14px;
}
.login_view .label {
    background:none!important;
    border: 1.5px solid #e2e8f0;
    border-right:none!important;
    background: #f8fafc;
    border-radius: 8px 0 0 8px;
    color: #475569;
    font-weight: 500;
}

.login_view .el-input.item-input {
    height:44px!important;
   border: none;
   border-left:none!important;
      border-radius: 0 8px 8px 0;
}

.login_view .code-info {
      border-radius: 8px 0 0 8px!important;
}
.login_view .wenzi {
    margin:16px auto 5px auto;
   width: 380px;
height: 13px;
font-weight: 400;
font-size: 13px;
color: #94a3b8;
line-height: 12px;
text-align: left;
font-style: normal;
text-transform: none;
}


.login_view ::before {
 display:none;
}


.login_view .form-item.roles {
 background: transparent;
border-radius: 10px;
border: none!important;
 width:380px!important;
 height:auto!important;
 padding: 0;
 gap: 10px;
}

.login_view .form-item.roles .label{

border:none!important;
}

.login_view .el-select {
 border:none!important;
 margin-top:auto;
 margin-bottom:auto;
}

.login_view .el-select__selection {
  border:none!important;
 margin-top:auto!important;
 margin-bottom:auto
}
.login_view i.el-icon {
color:#3b82f6;
}


.login_view .label {
    width:80px;
    color: #475569!important;
    font-size: 14px;
}

.login_view .form-item.roles {
margin-top:20px!important;
}

.login_view .form-item.userName {
    margin-top:20px!important;
}

.login_view .form-item.password {
    margin-top:16px!important;
}

.login_view .form-item.code {
    margin-top:16px!important;
}




.login_view button.el-button.face {

border-radius: 10px;
}
.login_view button.el-button.login span {
font-weight: 600;
font-size: 16px;
color: #FFFFFF;
line-height: 20px;
text-align: center;
font-style: normal;
text-transform: none;
letter-spacing: 2px;
}

.login_view button.el-button.face span{
font-weight: 600;
font-size: 16px;
color: #FFFFFF;
line-height: 20px;
text-align: center;
font-style: normal;
text-transform: none;
}
/* nb19 */
.login_view .form-item.roles {
    border:0px!important;
}

.login_view .form-item.roles .role {
    text-align:center;
    background: #f1f5f9;
border-radius: 10px;
color: #64748b;
font-weight: 500;
padding: 10px 0;
transition: all 0.2s;
}

.login_view .form-item.roles .role.tabActive {
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    color:#FFF;
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.25);
}

/* 父元素 */
.login_view .form-item.roles {
  display: flex !important;
  flex-wrap: nowrap;
  justify-content: flex-start;
  box-sizing: border-box;
  padding:4px;
  background: #f1f5f9;
  border-radius: 12px;
}

/* 每个子元素 */
.login_view .form-item.roles .role {
   flex-grow: 1;
  flex-shrink: 1;
  flex-basis: 0;
  max-width: 100%;
  box-sizing: border-box;
  padding: 10px 0;
  text-align: center;
  white-space: nowrap;
  border-radius: 10px;
}
.login_view .form{
    display:flex;
    flex-direction: column;
    align-items: center;
}

/* 装饰性背景元素 */
.login_view::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(59, 130, 246, 0.03) 0%, transparent 70%);
    z-index: 0;
}
</style>
