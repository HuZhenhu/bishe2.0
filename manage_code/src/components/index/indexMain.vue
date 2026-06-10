<template>
	<div style="height: 100%;">
		<el-main class="main_view main-container index_transition" :class="collapse?'main_view-collapse':''">
			<index-header :collapse="collapse" @collapseChange="collapseChange"></index-header>
			<index-aside></index-aside>
			<index-tags></index-tags>
			<router-view v-slot="{Component}">
				<keep-alive>
					<transition name="el-fade-in-linear" mode="out-in">
						<component :is="Component" />
					</transition>
				</keep-alive>
			</router-view>
		</el-main>
	</div>
</template>

<script setup>
	import IndexAside from '@/components/index/indexMenu'
	import IndexHeader from '@/components/index/indexTop'
	import IndexTags from '@/components/index/indexTags'
	import menu from "@/utils/menu";
	import router from '../../router'
	import {
		ref,
		getCurrentInstance
	} from 'vue'
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const menuList = ref(null)
	const role = ref('')
	const collapse = ref(false)
	const collapseChange = () => { collapse.value = !collapse.value }
	const init = () => {
		const menus = menu.list()
		if (menus) {
			menuList.value = menus
		}
		role.value = context?.$toolUtil.storageGet('role')
		for (let i = 0; i < menuList.value.length; i++) {
			if (menuList.value[i].roleName == role.value) {
				menuList.value = menuList.value[i].backMenu;
				break;
			}
		}
		let arr = makeMenu(menuList.value)

		router.addRoute(arr)
	}
	const makeMenu = (menu) => {
		let brr = {
			path: '/1',
			component: () => import('../../views/index'),
			children: []
		}
		for (let x in menu) {
			for (let i in menu[x].child) {
				brr.children.push({
					path: '/' + menu[x].child[i].tableName,
					name: menu[x].child[i].menu,
					component: () => import(`../../views/${menu[x].child[i].tableName}/list.vue`)
				})
			}
		}
		return brr
	}
	// init()
</script>
<style lang="scss" scoped>
	.index_transition{
		transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
		background: #f0f2f5;
	}
</style>
