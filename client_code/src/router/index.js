import { createRouter, createWebHashHistory } from 'vue-router'
import index from '../views'
import home from '../views/pages/home.vue'

const routes = [{
		path: '/',
		redirect: '/index/home'
	},
	{
		path: '/index',
		component: index,
		children: [{
			path: 'home',
			component: home
		}
		, {
			path: 'newsList',
			component: ()=>import('@/views/pages/news/list')
		}
	    , {
	        path: 'forumList',
	        component: ()=>import('@/views/pages/forum/list')
	    }
	    , {
	        path: 'forumDetail',
	        component: () => import('../views/pages/forum/detail')
	    }
		, {
			path: 'forumTypeList',
			component: ()=>import('@/views/pages/forumType/list')
		}, {
			path: 'forumTypeDetail',
			component: ()=>import('@/views/pages/forumType/formModel')
		}, {
			path: 'forumTypeAdd',
			component: ()=>import('@/views/pages/forumType/formAdd')
		}
		, {
			path: 'forumReportList',
			component: ()=>import('@/views/pages/forumReport/list')
		}, {
			path: 'forumReportDetail',
			component: ()=>import('@/views/pages/forumReport/formModel')
		}, {
			path: 'forumReportAdd',
			component: ()=>import('@/views/pages/forumReport/formAdd')
		}
		, {
			path: 'chathelperList',
			component: ()=>import('@/views/pages/chathelper/list')
		}, {
			path: 'chathelperDetail',
			component: ()=>import('@/views/pages/chathelper/formModel')
		}, {
			path: 'chathelperAdd',
			component: ()=>import('@/views/pages/chathelper/formAdd')
		}
		, {
			path: 'syslogList',
			component: ()=>import('@/views/pages/syslog/list')
		}, {
			path: 'syslogDetail',
			component: ()=>import('@/views/pages/syslog/formModel')
		}, {
			path: 'syslogAdd',
			component: ()=>import('@/views/pages/syslog/formAdd')
		}
		, {
			path: 'popupRemindList',
			component: ()=>import('@/views/pages/popupRemind/list')
		}, {
			path: 'popupRemindDetail',
			component: ()=>import('@/views/pages/popupRemind/formModel')
		}, {
			path: 'popupRemindAdd',
			component: ()=>import('@/views/pages/popupRemind/formAdd')
		}
		, {
			path: 'sensitiveWordList',
			component: ()=>import('@/views/pages/sensitiveWord/list')
		}, {
			path: 'sensitiveWordDetail',
			component: ()=>import('@/views/pages/sensitiveWord/formModel')
		}, {
			path: 'sensitiveWordAdd',
			component: ()=>import('@/views/pages/sensitiveWord/formAdd')
		}
		, {
			path: 'yonghuList',
			component: ()=>import('@/views/pages/yonghu/list')
		}, {
			path: 'yonghuDetail',
			component: ()=>import('@/views/pages/yonghu/formModel')
		}, {
			path: 'yonghuAdd',
			component: ()=>import('@/views/pages/yonghu/formAdd')
		}
		, {
			path: 'yonghuCenter',
			component: ()=>import('@/views/pages/yonghu/center')
		}
		, {
			path: 'yishengList',
			component: ()=>import('@/views/pages/yisheng/list')
		}, {
			path: 'yishengDetail',
			component: ()=>import('@/views/pages/yisheng/formModel')
		}, {
			path: 'yishengAdd',
			component: ()=>import('@/views/pages/yisheng/formAdd')
		}
		, {
			path: 'yishengCenter',
			component: ()=>import('@/views/pages/yisheng/center')
		}
		, {
			path: 'yishengSuifangjihuaList',
			component: ()=>import('@/views/pages/yisheng/suifangjihua/list')
		}
		, {
			path: 'yishengSuifangjihuaDetail',
			component: ()=>import('@/views/pages/yisheng/suifangjihua/formModel')
		}
		, {
			path: 'yishengSuifangjihuaAdd',
			component: ()=>import('@/views/pages/yisheng/suifangjihua/formAdd')
		}
		, {
			path: 'gerenjiankangxinxiList',
			component: ()=>import('@/views/pages/gerenjiankangxinxi/list')
		}, {
			path: 'gerenjiankangxinxiDetail',
			component: ()=>import('@/views/pages/gerenjiankangxinxi/formModel')
		}, {
			path: 'gerenjiankangxinxiAdd',
			component: ()=>import('@/views/pages/gerenjiankangxinxi/formAdd')
		}
		, {
			path: 'jiankangshujuList',
			component: ()=>import('@/views/pages/jiankangshuju/list')
		}, {
			path: 'jiankangshujuDetail',
			component: ()=>import('@/views/pages/jiankangshuju/formModel')
		}, {
			path: 'jiankangshujuAdd',
			component: ()=>import('@/views/pages/jiankangshuju/formAdd')
		}
		, {
			path: 'jiankangbaogaoList',
			component: ()=>import('@/views/pages/jiankangbaogao/list')
		}, {
			path: 'jiankangbaogaoDetail',
			component: ()=>import('@/views/pages/jiankangbaogao/formModel')
		}, {
			path: 'jiankangbaogaoAdd',
			component: ()=>import('@/views/pages/jiankangbaogao/formAdd')
		}, {
			path: 'jiankangbaogaoUpload',
			component: ()=>import('@/views/pages/jiankangbaogao/uploadReport')
		}
		, {
			path: 'patientAnalysisDetail',
			component: ()=>import('@/views/pages/patientDetail/index')
		}
		, {
			path: 'suifangjihuaList',
			component: ()=>import('@/views/pages/suifangjihua/list')
		}, {
			path: 'suifangjihuaDetail',
			component: ()=>import('@/views/pages/suifangjihua/formModel')
		}, {
			path: 'suifangjihuaAdd',
			component: ()=>import('@/views/pages/suifangjihua/formAdd')
		}
		, {
			path: 'tijianbaogaoshangchuanList',
			component: ()=>import('@/views/pages/tijianbaogaoshangchuan/list')
		}, {
			path: 'tijianbaogaoshangchuanDetail',
			component: ()=>import('@/views/pages/tijianbaogaoshangchuan/formModel')
		}, {
			path: 'tijianbaogaoshangchuanAdd',
			component: ()=>import('@/views/pages/tijianbaogaoshangchuan/formAdd')
		}
		, {
			path: 'doctorDashboard',
			component: ()=>import('@/views/pages/doctorDashboard/index')
		}
		, {
			path: 'doctorDashboardList',
			component: ()=>import('@/views/pages/doctorDashboard/index')
		}
		, {
			path: 'patientDetail',
			component: ()=>import('@/views/pages/patientDetail/index')
		}
		, {
			path: 'smartReportList',
			component: ()=>import('@/views/pages/jiankangbaogao/smartReport')
		}
		, {
			path: 'healthVisualizationList',
			component: ()=>import('@/views/pages/patientAnalysis/detail')
		}
		, {
			path: 'aiAssistantList',
			component: ()=>import('@/views/pages/chathelper/list')
		}
		]
	},
	{
		path: '/login',
		component: ()=>import('../views/pages/login.vue')
	}
	,{
		path: '/yonghuRegister',
		component: ()=>import('@/views/pages/yonghu/register')
	}
]

const router = createRouter({
  history: createWebHashHistory(process.env.BASE_URL),
  routes
})
// 全局后置钩子，路由跳转后执行
router.afterEach(() => {
    // 滚动到顶部
    window.scrollTo(0, 0)
})

export default router
