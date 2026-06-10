const config = {
    get() {
        return {
            url : process.env.VUE_APP_BASE_API_URL + process.env.VUE_APP_BASE_API + '/',
            name: process.env.VUE_APP_BASE_API,
			menuList:[
				{
					name: '用药指导',
					icon: 'icon-common44',
					child:[
						{
							name:'公告',
                            url:'/index/newsList'

						},
					]
				},

				{
					name: '社区互动',
					icon: 'icon-common5',
					child:[
						{
							name:'社区互动',
                            url:'/index/forumList'

						},
					]
				},

			]
        }
    },
    getProjectName(){
        return {
            projectName: `基于Python的医疗健康数据分析系统的设计与实现`
        } 
    }
}
export default config
