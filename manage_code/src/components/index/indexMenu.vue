<template>
	<div class="menu_wrapper" :class="{'menu_wrapper_collapse':collapse}">
		<el-menu :default-openeds="[]" :unique-opened="true" :default-active="menuIndex" class="menu_view"
				 mode="horizontal"  :ellipsis="false">
			<el-menu-item class="first-item" index="/" @click="menuHandler('')">
				<i class="iconfont icon-zhuye2"></i>
				<span>首页</span>
			</el-menu-item>
			<template v-for=" (item,index) in menuList.backMenu" :key="item.menu">
				<el-sub-menu class="first-item" :index="item.menu" popper-class="menu_popper">
					<template #title>
						<i class="iconfont" :class="item.fontClass"></i>
						<span>{{ item.menu }}</span>
					</template>
					<el-menu-item class="second-item" v-for=" (child,sort) in item.child" :key="sort"
						:index="getPath(child.classname||child.tableName,child.menuJump)"
						@click="menuHandler(child.classname||child.tableName,child.menuJump)">{{ child.menu }}
					</el-menu-item>
				</el-sub-menu>
			</template>
		</el-menu>
	</div>
</template>

<script setup>
	import menu from '@/utils/menu'
	import {
		ref,
		toRefs,
		getCurrentInstance,
		nextTick,
        watch
	} from 'vue';
	import { useStore } from 'vuex'
	const store = useStore()
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	//props
	const props = defineProps({
		collapse: Boolean
	})
	const {
		collapse
	} = toRefs(props)
	//data
	const menuList = ref([])
	const role = ref('')
	//权限验证
	const btnAuth = (e,a)=>{
		return context?.$toolUtil.isAuth(e,a)
	}
	const init = () => {
		const menus = menu.list()
		if (menus) {
			menuList.value = menus
		}
		role.value = context?.$toolUtil.storageGet('role')

		for (let i = 0; i < menuList.value.length; i++) {
			if (menuList.value[i].roleName == role.value) {
				menuList.value = menuList.value[i];
				menuList.value.backMenu = menuList.value.backMenu.filter(item=>{
					return item.child.length && item.child[0].tableName!="board"
				})
				break;
			}
		}
	}
    // 默认菜单index
    const menuIndex = ref('')
    watch(() => context.$router.currentRoute.value,(value, oldValue) => {
        menuIndex.value = decodeURIComponent(value.fullPath)
    },{
        immediate:true
    })
	const getPath = (name,menuJump) => {
        if(name == 'center'){
            return `/${role.value}Center`
        }else if(name == 'storeup'){
            return `/storeup?type=${menuJump}`
        }else if(name == 'exampaper' && menuJump == '12'){
            return '/exampaperlist'
        }else if(name == 'examrecord' && menuJump == '22'){
            return '/examfailrecord'
        }else{
            return `/${name}${menuJump?'?menuJump='+menuJump:''}`
        }
	}
    const menuHandler = (name,menuJump) => {
        let url = getPath(name,menuJump)
        context.$router.push(url)
    }
	init()
</script>

<style>
.menu_wrapper{
    background: #fff;
    border-bottom: 1px solid #f1f5f9;
}
ul.el-menu.el-menu--horizontal.menu_view {
    width: calc(100% - 0px);
    margin: 0 auto;
    font-size: 14px;
    line-height: 52px;
    height: 52px;
    background: #fff;
    overflow-y: hidden;
    overflow-x: auto;
    padding: 0 24px;
    border: none;
}
.el-menu--horizontal.el-menu {
    border-bottom: 0px;
}
/** 首页 **/
.el-menu--horizontal>.el-menu-item {
    background: transparent;
border-radius: 8px;
    margin-right: 4px;
    align-items: center;
    border-bottom: 0px solid transparent;
    color: #64748b;
    font-size: 14px;
    font-weight: 500;
    padding: 0 16px;
    height: 40px;
    line-height: 40px;
    transition: all 0.2s;
}
.el-menu--horizontal>.el-menu-item:hover{
    background: #f0f7ff !important;
    color: #3b82f6 !important;
}
.el-menu--horizontal>.el-menu-item.is-active{
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%) !important;
    color: #fff !important;
    border-radius: 8px;
    margin-right: 4px;
    font-weight: 600;
    box-shadow: 0 2px 8px rgba(59, 130, 246, 0.2);
}
/** 其他 **/
.menu_view .first-item{
    position: relative;
}
.menu_view .first-item .el-sub-menu__title{
    color: #64748b;
    font-size: 14px;
    font-weight: 500;
    background: transparent;
border-radius: 8px;
    margin-right: 4px;
    padding: 0 16px;
    height: 40px;
    line-height: 40px;
    transition: all 0.2s;
}
.menu_view .first-item .el-sub-menu__title:hover{
    background: #f0f7ff !important;
    color: #3b82f6 !important;
}
.el-menu--horizontal>.el-sub-menu.is-active .el-sub-menu__title{
    background: none !important;
    color: #3b82f6 !important;
    font-weight: 600;
}
.el-menu--horizontal>.el-menu-item.is-active,.el-menu--horizontal>.el-sub-menu.is-active .el-sub-menu__title {
    color: #3b82f6 !important;
    font-size: inherit;
    font-weight: 600;
}
.el-menu--horizontal .el-menu-item:not(.is-disabled):focus, .el-menu--horizontal .el-menu-item:not(.is-disabled):hover {
    background: var(--theme-light4);
}

.menu_wrapper {
    --el-menu-bg-color: none;
    --el-menu-active-color: var(--theme-dark);
}
.el-menu--horizontal>.el-menu-item .el-sub-menu__icon-more{
    color: #94a3b8;
}

i.el-icon.el-sub-menu__icon-arrow {
    display:none;

}
/** 二级盒子 **/
.el-popper.is-light, .el-popper.is-light>.el-popper__arrow:before {
    background: var(--el-bg-color-overlay);
    border: 0px solid var(--el-border-color-light);
}
.el-menu--popup {
width: 180px;
background: #fff!important;
border-radius: 12px;
    border: 1px solid #e2e8f0 !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
    min-width: 180px;
    padding: 8px;
    z-index: 100;
    top:-4px;
}
.el-menu--popup .second-item{
    background: none !important;
    color: #475569 !important;
    width: 100%!important;
    margin: 0;
    padding: 0 12px;
    height: 36px;
    line-height: 36px;
    border-radius: 8px;
    font-size: 14px;
    transition: all 0.15s;
}
.el-menu--popup .second-item:hover{
    background: #f0f7ff !important;
    color: #3b82f6 !important;
    border-radius: 8px;
    border-left: none;
    border-right: none;
}
/* 定义整个滚动条 */
.menu_wrapper ::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

/* 滚动条轨道（背景） */
.menu_wrapper ::-webkit-scrollbar-track {
  background: transparent;
  border-radius: 10px;
}

/* 滚动条滑块（滑动部分） */
.menu_wrapper ::-webkit-scrollbar-thumb {
 background: #cbd5e1;
  border-radius: 10px;
}

/* 滚动条滑块（悬停时） */
.menu_wrapper ::-webkit-scrollbar-thumb:hover {
background: #94a3b8;
}
</style>