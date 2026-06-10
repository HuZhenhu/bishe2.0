import {
	createRouter,
	createWebHashHistory
} from 'vue-router'
import login from '@/views/login.vue'
import index from '@/views/index.vue'
import HomeView from '@/views/HomeView.vue'
export const routes = [{
		path: '/login',
		name: 'login',
        meta: { title: '登录' },
		component: login
	},{
		path: '/',
		name: '首页',
        meta: { title: '首页' },
		component: index,
		children: [{
			path: '/',
			name: 'home',
			component: HomeView,
			meta: {
				affix: true,
                title: '首页'
			}
		}, {
			path: '/updatepassword',
			name: 'updatepassword',
            meta: { title: '修改密码' },
			component: () => import('../views/updatepassword.vue')
		}

		,{
			path: '/usersCenter',
			name: 'usersCenter',
            meta: { title: '管理员个人中心' },
			component: ()=>import('@/views/users/center')
		}
		,{
			path: '/yishengCenter',
			name: 'yishengCenter',
            meta: { title: '医生个人中心' },
			component: ()=>import('@/views/yisheng/center')
		}
		,{
			path: '/news',
			name: 'news',
            meta: { title: '公告' },
			component: ()=>import('@/views/news/list')
		}
		,{
			path: '/jiankangshuju',
			name: 'jiankangshuju',
            meta: { title: '健康数据' },
			component: ()=>import('@/views/jiankangshuju/list')
		}
		,{
			path: '/forumReport',
			name: 'forumReport',
            meta: { title: '论坛举报' },
			component: ()=>import('@/views/forumReport/list')
		}
		,{
			path: '/forumType',
			name: 'forumType',
            meta: { title: '论坛类型' },
			component: ()=>import('@/views/forumType/list')
		}
		,{
			path: '/syslog',
			name: 'syslog',
            meta: { title: '操作日志' },
			component: ()=>import('@/views/syslog/list')
		}
        ,{
            path: '/menu',
            name: 'menu',
            meta: { title: '菜单权限管理' },
            component: ()=>import('@/views/menu_manage/list')
        }
		,{
			path: '/users',
			name: 'users',
            meta: { title: '管理员' },
			component: ()=>import('@/views/users/list')
		}
		,{
			path: '/gerenjiankangxinxi',
			name: 'gerenjiankangxinxi',
            meta: { title: '个人健康信息' },
			component: ()=>import('@/views/gerenjiankangxinxi/list')
		}
		,{
			path: '/jiankangbaogao',
			name: 'jiankangbaogao',
            meta: { title: '健康报告' },
			component: ()=>import('@/views/jiankangbaogao/list')
		}
				,{
			path: '/forum',
			name: 'forum',
            meta: { title: '社区互动' },
			component: ()=>import('@/views/forum/list')
		}
		,{
			path: '/sensitiveWord',
			name: 'sensitiveWord',
            meta: { title: '敏感词' },
			component: ()=>import('@/views/sensitiveWord/list')
		}
		// AI客服功能已移除（仅患者端使用）
		,{
			path: '/yonghu',
			name: 'yonghu',
            meta: { title: '用户' },
			component: ()=>import('@/views/yonghu/list')
		}
		,{
			path: '/suifangjihua',
			name: 'suifangjihua',
            meta: { title: '随访计划' },
			component: ()=>import('@/views/suifangjihua/list')
		}
		,{
			path: '/suifangjihuaDetail',
			name: 'suifangjihuaDetail',
            meta: { title: '随访计划详情' },
			component: ()=>import('@/views/suifangjihua/formModel')
		}
		,{
			path: '/tijianbaogaoshangchuan',
			name: 'tijianbaogaoshangchuan',
            meta: { title: '体检报告上传' },
			component: ()=>import('@/views/tijianbaogaoshangchuan/list')
		}
		,{
			path: '/popupRemind',
			name: 'popupRemind',
            meta: { title: '弹窗提醒' },
			component: ()=>import('@/views/popupRemind/list')
		}
		,{
			path: '/config',
			name: 'config',
            meta: { title: '轮播图' },
			component: ()=>import('@/views/config/list')
		}
		,{
			path: '/yisheng',
			name: 'yisheng',
            meta: { title: '医生' },
			component: ()=>import('@/views/yisheng/list')
		}
		]
	},
	{
		path: '/yishengRegister',
		name: 'yishengRegister',
        meta: { title: '医生注册' },
		component: ()=>import('@/views/yisheng/register')
	},
	{
	path: '/dashBoard',
	name: 'dashBoard',
	meta: { title: '看板' },
	component: () => import('../views/dashBoard.vue')
	},
]

const router = createRouter({
	history: createWebHashHistory(process.env.BASE_URL),
	routes
})

export default router
