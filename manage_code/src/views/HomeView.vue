<template>
	<div class="home_view">


		<div class="countList">
			<el-collapse-transition v-if="btnAuth('gerenjiankangxinxi','首页总数')">
				<el-card v-show="countTypeList.closegerenjiankangxinxiCountType" class="count-item">
					<template #header>
						<div class="card_head_title">
							个人健康信息
						</div>
						<div class="card_head_right">
							<el-icon @click="countTypeClick('hiddengerenjiankangxinxiCountType')" class="showIcons"
								:class="countTypeList.hiddengerenjiankangxinxiCountType?'showIcons1':''">
								<ArrowUpBold />
							</el-icon>
							<el-icon @click="countTypeClick('closegerenjiankangxinxiCountType')" class="closeIcons">
								<CloseBold />
							</el-icon>
						</div>
					</template>
					<el-collapse-transition>
						<div class="count_item" v-show="countTypeList.hiddengerenjiankangxinxiCountType">
							<div class="count_title"><span>个人健康信息总数</span></div>
							<div class="count_num"><countTo :startVal="0" :endVal="gerenjiankangxinxiCount" :duration="1000"></countTo></div>
						</div>
					</el-collapse-transition>
				</el-card>
			</el-collapse-transition>
			<el-collapse-transition v-if="btnAuth('jiankangshuju','首页总数')">
				<el-card v-show="countTypeList.closejiankangshujuCountType" class="count-item">
					<template #header>
						<div class="card_head_title">
							健康数据
						</div>
						<div class="card_head_right">
							<el-icon @click="countTypeClick('hiddenjiankangshujuCountType')" class="showIcons"
								:class="countTypeList.hiddenjiankangshujuCountType?'showIcons1':''">
								<ArrowUpBold />
							</el-icon>
							<el-icon @click="countTypeClick('closejiankangshujuCountType')" class="closeIcons">
								<CloseBold />
							</el-icon>
						</div>
					</template>
					<el-collapse-transition>
						<div class="count_item" v-show="countTypeList.hiddenjiankangshujuCountType">
							<div class="count_title"><span>健康数据总数</span></div>
							<div class="count_num"><countTo :startVal="0" :endVal="jiankangshujuCount" :duration="1000"></countTo></div>
						</div>
					</el-collapse-transition>
				</el-card>
			</el-collapse-transition>
		</div>

<div class="row3">

		<div class="home_news">
			<div class="title">公告</div>
<div class="list">
    <div class="item" v-for="(item,index) in newsList" :key="index"  @click="newsDetailClick(item)">
         <div class="imgbox">
            <img :src="item.imgUrl" >
         </div>
        <div class="content">
            <div class="row1">
                <div class="t1">{{item.title}}</div>
                <div class="time">{{moment(item.addtime).format('YYYY-MM-DD')}}</div>
            </div>
            <div class="row2">{{item.introduction}}</div>
        </div>
    </div>
</div>
		</div>
		<el-dialog v-model="newsDialog.visible" title="公告" :append-to-body="true" width="60%" class="home_newsDialog">
			<div class="newsTitle" style="text-align: center;font-size: 20px;padding: 0 0 20px;color:#000;font-weight: bold;">{{newsDialog.detail.title}}</div>
			<div class="newImg" v-if="newsDialog.detail.picture">
				<img :src="newsDialog.detail.imgUrl" style="width:100%;height: 100%;object-fit: cover;max-height: 200px;"/>
			</div>
			<div class="newContent">
				<span v-html="newsDialog.detail.content"></span>
			</div>
		</el-dialog>

</div>
		<div class="chartList">
			<el-collapse-transition v-if="btnAuth('jiankangshuju','首页统计')">
				<el-card v-show="cardTypeList.closejiankangshujuChartType1" class="chart-item">
					<template #header>
						<div class="card_head_title">
							健康数据
						</div>
						<div class="card_head_right">
							<el-icon @click="cardTypeClick('hiddenjiankangshujuChartType1')" class="showIcons"
									 :class="cardTypeList.hiddenjiankangshujuChartType1?'showIcons1':''">
								<ArrowUpBold />
							</el-icon>
							<el-icon @click="cardTypeClick('closejiankangshujuChartType1')" class="closeIcons">
								<CloseBold />
							</el-icon>
						</div>
					</template>
					<el-collapse-transition>
						<div class="card_item" v-show="cardTypeList.hiddenjiankangshujuChartType1">
							<div class="chart-header">
								<div class="chart-title"><span>每日患者数趋势</span></div>
								<el-radio-group v-model="dailyChartRange" size="small" @change="handleDailyRangeChange">
									<el-radio-button label="30">近一个月</el-radio-button>
									<el-radio-button label="all">全部</el-radio-button>
								</el-radio-group>
							</div>
							<div id="jiankangshujuDailyEchart" class="Echart" style="width: 100%;height: 400px;"></div>
						</div>
					</el-collapse-transition>
				</el-card>
			</el-collapse-transition>
		</div>





	</div>
</template>

<script setup>
	import {
		inject,
		nextTick,
		ref,
		getCurrentInstance,
		computed,
		onMounted,
	} from 'vue';
	import {
		useStore
	} from 'vuex';
	const moment = window.moment
	const store = useStore()
	const context = getCurrentInstance()?.appContext.config.globalProperties;
	const projectName = context.$project.projectName
	const user = computed(()=>store.getters['user/session'])
	//权限验证
	const btnAuth = (e,a)=>{
		return context?.$toolUtil.isAuth(e,a)
	}
	const newsList = ref([])
	const newsDialog = ref({
		visible:false,
		detail:{}
	})
	const getNewsList = () => {
		context.$http({
			url: 'news/list',
			method: 'get',
			params: {
				page: 1,
				limit: 8,
				sort: 'id',
				order: 'desc',
			}
		}).then(res => {
			newsList.value = res.data.data.list
			newsList.value.forEach(item => {
				item.imgUrl = context.$config.url + item.picture.split(',')[0]
			})
		})
	}
	const newsDetailClick = (item) => {
		newsDialog.value.detail = item
		newsDialog.value.visible = true
	}
	//获取列表数据
	getNewsList()
	import countTo from '@/components/count-to/vue-countTo.vue';
	const countTypeList = ref({
	})
	const getCountList=()=>{
		countTypeList.value.closegerenjiankangxinxiCountType = true
		countTypeList.value.hiddengerenjiankangxinxiCountType = true
		if(btnAuth('gerenjiankangxinxi','首页总数')){
			getgerenjiankangxinxiCount()
		}
		countTypeList.value.closejiankangshujuCountType = true
		countTypeList.value.hiddenjiankangshujuCountType = true
		if(btnAuth('jiankangshuju','首页总数')){
			getjiankangshujuCount()
		}
	}
	const gerenjiankangxinxiCount = ref(0)
	const getgerenjiankangxinxiCount = () => {
		context?.$http({
			url:'gerenjiankangxinxi/count',
			method: 'get'
		}).then(res=>{
			gerenjiankangxinxiCount.value = res.data.data
		})
	}
	const jiankangshujuCount = ref(0)
	const getjiankangshujuCount = () => {
		context?.$http({
			url:'jiankangshuju/count',
			method: 'get'
		}).then(res=>{
			jiankangshujuCount.value = res.data.data
		})
	}
	const countTypeClick = (e) => {
		countTypeList.value[e] = !countTypeList.value[e]
	}
	//获取总数
	getCountList()
	const cardTypeClick = (e) =>{
		cardTypeList.value[e] = !cardTypeList.value[e]
		setTimeout(()=>{
			getChartList()
		},1000)
	}
	const cardTypeList = ref({
		closejiankangshujuChartType1: true,
		hiddenjiankangshujuChartType1: true,
	})
	//判断是否有统计图筛选权限
	const changeStatQuery = (arr)=>{
		if(!arr){	//不传限制条件，默认都可见
			return true
		}
		let role = localStorage.getItem('role')
		for(let x in arr){
			if(arr[x] == role) {
				return true
			}
		}
		return false
	}
	import '@/assets/js/echarts-theme'
	const getgerenjiankangxinxiChart1 = () => {
		nextTick(async ()=>{
			var xuetangEchart1 = echarts.init(document.getElementById("gerenjiankangxinxixuetangEchart1"),'theme');
			let params = {}
			context?.$http({
				url: "gerenjiankangxinxi/group/xuetang?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].xuetang);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].xuetang				    })
				}
				var option = {};
				option = {
    title: {
        show:false,
        text: '血糖',
        left: 'center'
    },
    grid:{
        containLabel:true
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c}'
    },
    xAxis: {
        data: xAxis.slice(0,12),
        type: 'category',
        axisLabel: {
        "interval": 0,
        "rotate": 30
        }
    },
    yAxis: {
        type: 'value',
        "minInterval": 1
    },
    series:{
        data: yAxis,
        type: 'line'
    }
}
				xuetangEchart1.clear()
				// 使用刚指定的配置项和数据显示图表。
				xuetangEchart1.setOption(option);
				//根据窗口的大小变动图表
				xuetangEchart1.resize();
			})
		})
	}
	const getgerenjiankangxinxiChart2 = () => {
		nextTick(async ()=>{
			var xueyaEchart2 = echarts.init(document.getElementById("gerenjiankangxinxixueyaEchart2"),'theme');
			let params = {}
			context?.$http({
				url: "gerenjiankangxinxi/group/xueya?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].xueya);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].xueya				    })
				}
				var option = {};
				option = {
    title:{
        show:false,
        text: '血压',
        left: 'center'
    },
    legend: {
        orient: 'horizontal',
        type: 'scroll', // 启用滚动条
        left: 'center',
        padding:[20,0,0,0]
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c} ({d}%)'
    },
    series: [
        {
            left: '10%',
            type: 'pie',
            radius: '55%',
            center: ['50%', '60%'],
            data: dataList.slice(0,12),
            emphasis: {
                itemStyle: {
                  shadowBlur: 10,
                  shadowOffsetX: 0,
                  shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
            }
        }
    ]
}
				xueyaEchart2.clear()
				// 使用刚指定的配置项和数据显示图表。
				xueyaEchart2.setOption(option);
				//根据窗口的大小变动图表
				xueyaEchart2.resize();
			})
		})
	}
	const getgerenjiankangxinxiChart3 = () => {
		nextTick(async ()=>{
			var xuezhiEchart3 = echarts.init(document.getElementById("gerenjiankangxinxixuezhiEchart3"),'theme');
			let params = {}
			context?.$http({
				url: "gerenjiankangxinxi/group/xuezhi?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].xuezhi);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].xuezhi				    })
				}
				var option = {};
				option = {
    title: {
        show:false,
        text: '血脂',
        left: 'center'
    },
    grid:{
        containLabel:true
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c}'
    },
    dataZoom: [{
        type: 'inside'  // 允许缩放
    }],
    xAxis: {
        data: xAxis.slice(0,12),
        type: 'category',
        axisLabel: {
        "interval": 0, //强制显示X轴所有名称
        "rotate": 30
        }
    },
    yAxis: {
        type: 'value',
        "minInterval": 1
    },
    series:{
        data: yAxis,
        type: 'bar',
        colorBy:'data',
        barMaxWidth: 40 // 只限制最大宽度
    }
}
				xuezhiEchart3.clear()
				// 使用刚指定的配置项和数据显示图表。
				xuezhiEchart3.setOption(option);
				//根据窗口的大小变动图表
				xuezhiEchart3.resize();
			})
		})
	}
	const getjiankangshujuChart1 = () => {
		nextTick(async ()=>{
			var xingmingEchart1 = echarts.init(document.getElementById("jiankangshujuxingmingEchart1"),'theme');
			let params = {}
			context?.$http({
				url: "jiankangshuju/group/xingming?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].xingming);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].xingming				    })
				}
				var option = {};
				option = {
    title: {
        show:false,
        text: '姓名统计',
        left: 'center'
    },
    grid:{
        containLabel:true
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c}'
    },
    dataZoom: [{
        type: 'inside'  // 允许缩放
    }],
    xAxis: {
        data: xAxis.slice(0,12), 
        type: 'category',
        axisLabel: {
        "interval": 0, //强制显示X轴所有名称
        "rotate": 30
        }
    },
    yAxis: {
        type: 'value',
        "minInterval": 1
    },
    series:{
        data: yAxis,
        type: 'bar',
        colorBy:'data',
        barMaxWidth: 40 // 只限制最大宽度
    }
}
				xingmingEchart1.clear()
				// 使用刚指定的配置项和数据显示图表。
				xingmingEchart1.setOption(option);
				//根据窗口的大小变动图表
				xingmingEchart1.resize();
			})
		})
	}
	const getjiankangshujuChart2 = () => {
		nextTick(async ()=>{
			var xingbieEchart2 = echarts.init(document.getElementById("jiankangshujuxingbieEchart2"),'theme');
			let params = {}
			context?.$http({
				url: "jiankangshuju/group/xingbie?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].xingbie);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].xingbie				    })
				}
				var option = {};
				option = {
    title: {
        show:false,
        text: '性别统计',
        left: 'center'
    },
    grid:{
        containLabel:true
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c}'
    },
    xAxis: {
        data: xAxis.slice(0,12), 
        type: 'category',
        axisLabel: {
        "interval": 0,
        "rotate": 30
        }
    },
    yAxis: {
        type: 'value',
        "minInterval": 1
    },
    series:{
        data: yAxis,
        type: 'line'
    }
}
				xingbieEchart2.clear()
				// 使用刚指定的配置项和数据显示图表。
				xingbieEchart2.setOption(option);
				//根据窗口的大小变动图表
				xingbieEchart2.resize();
			})
		})
	}
	const getjiankangshujuChart3 = () => {
		nextTick(async ()=>{
			var jiuzhenkeshiEchart3 = echarts.init(document.getElementById("jiankangshujujiuzhenkeshiEchart3"),'theme');
			let params = {}
			context?.$http({
				url: "jiankangshuju/group/jiuzhenkeshi?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].jiuzhenkeshi);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].jiuzhenkeshi				    })
				}
				var option = {};
                dataList = dataList.slice(0,4)
                option = {
  title: {
    show:false,
    text: '就诊科室统计',
    left: 'center'
  },
  tooltip: {
    trigger: 'item',
    formatter: '{b} : {c}'
  },
  series:{
    type: 'gauge',
    startAngle: 90,  //定义仪表起始位置
    endAngle: -270,
    pointer: {
      show: false,     //是否带指针
    },
    progress: {   //进度条
      show: true,
      overlap: false,   //重叠
      roundCap: true, //圆角
      itemStyle: {
        borderColor: '#464646'
      }
    },
    axisLine: {   //进度条轨道
      lineStyle: {
        width: 40
      }
    },
    splitLine: {  //关键刻度
      show: false,
      distance: 0,
      length: 10
    },
    axisTick: { //刻度
      show: false
    },
    axisLabel: {  //刻度
      show: false,
      distance: 50  //向内偏移
    },
    title: {
      fontSize: 12,
      // color:'#000'
    },
    detail: {
      width: 40,
      height: 8,
      fontSize: 14,
      borderColor: 'inherit',
      // color:'#000'
      borderRadius: 20,
      borderWidth: 1,
      formatter: '{value}',
      valueAnimation: true,
    },
    data: dataList.map((item,i)=>{
      return{
        ...item,
        title: {
          offsetCenter: ['-30%', Math.pow(-1,i)*Math.ceil(i/2)*100/dataList.length+(dataList.length+1)%2*100/dataList.length/2+'%']
          // offsetCenter: ['0%', Math.pow(-1,i)*Math.ceil(i/2)*100/dataList.length+(dataList.length+1)%2*100/dataList.length/2-12+'%']
          // offsetCenter: [Math.pow(-1,i)*Math.ceil(i/2)*200/dataList.length+(dataList.length+1)%2*200/dataList.length/2+'%','130%']
        },
        detail: {
          offsetCenter: ['10%', Math.pow(-1,i)*Math.ceil(i/2)*100/dataList.length+(dataList.length+1)%2*100/dataList.length/2+'%']
          // offsetCenter: ['0%', Math.pow(-1,i)*Math.ceil(i/2)*100/dataList.length+(dataList.length+1)%2*100/dataList.length/2+'%']
          // offsetCenter: [Math.pow(-1,i)*Math.ceil(i/2)*200/dataList.length+(dataList.length+1)%2*200/dataList.length/2+'%','110%']
        }
      }
    }),
  }
}
				jiuzhenkeshiEchart3.clear()
				// 使用刚指定的配置项和数据显示图表。
				jiuzhenkeshiEchart3.setOption(option);
				//根据窗口的大小变动图表
				jiuzhenkeshiEchart3.resize();
			})
		})
	}
	const getjiankangshujuChart4 = () => {
		nextTick(async ()=>{
			var xiyanshiEchart4 = echarts.init(document.getElementById("jiankangshujuxiyanshiEchart4"),'theme');
			let params = {}
			context?.$http({
				url: "jiankangshuju/group/xiyanshi?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].xiyanshi);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].xiyanshi				    })
				}
				var option = {};
				option = {
    title:{
        show:false,
        text: '吸烟统计',
        left: 'center'
    },
    legend: {
        orient: 'horizontal',
        type: 'scroll', // 启用滚动条
        left: 'center',
        padding:[20,0,0,0]
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c} ({d}%)'
    },
    series: [
        {
            left: '10%',
            type: 'pie',
            radius: '55%',
            center: ['50%', '60%'],
            data: dataList.slice(0,12), 
            emphasis: {
                itemStyle: {
                  shadowBlur: 10,
                  shadowOffsetX: 0,
                  shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
            }
        }
    ]
}
				xiyanshiEchart4.clear()
				// 使用刚指定的配置项和数据显示图表。
				xiyanshiEchart4.setOption(option);
				//根据窗口的大小变动图表
				xiyanshiEchart4.resize();
			})
		})
	}
	const getjiankangshujuChart5 = () => {
		nextTick(async ()=>{
			var yinjiushiEchart5 = echarts.init(document.getElementById("jiankangshujuyinjiushiEchart5"),'theme');
			let params = {}
			context?.$http({
				url: "jiankangshuju/group/yinjiushi?order=desc",
				method: "get",
				params
			}).then(obj=>{
				let res = obj.data.data
				let xAxis = [];
				let yAxis = [];
				let dataList = []
				for(let i=0;i<res.length;i++){
				    xAxis.push(res[i].yinjiushi);
				    yAxis.push(parseFloat((res[i].total)));
					dataList.push({
				        value: parseFloat((res[i].total)),
				        name: res[i].yinjiushi				    })
				}
				var option = {};
				option = {
    title: {
        show:false,
        text: '饮酒史统计',
        left: 'center'
    },
    grid:{
        containLabel:true
    },
    tooltip: {
        trigger: 'item',
        formatter: '{b} : {c}'
    },
    dataZoom: [{
        type: 'inside'  // 允许缩放
    }],
    xAxis: {
        data: xAxis.slice(0,12), 
        type: 'category',
        axisLabel: {
        "interval": 0, //强制显示X轴所有名称
        "rotate": 30
        }
    },
    yAxis: {
        type: 'value',
        "minInterval": 1
    },
    series:{
        data: yAxis,
        type: 'bar',
        colorBy:'data',
        barMaxWidth: 40 // 只限制最大宽度
    }
}
				let yAxis_steppingStone = []
                let total = 0
                yAxis.forEach(item=>{
                    yAxis_steppingStone.push(total)
                    total += Number(item)
                })
                //添加透明柱体作为地基
                if(!Array.isArray(option.series)){
                    option.series = [option.series]
                }
                option.series.unshift({
                    name: '',
                    type: 'bar',
                    stack: 'Total',
                    itemStyle: {
                        borderColor: 'transparent',
                        color: 'transparent'
                    },
                    emphasis: {
                        itemStyle: {
                            borderColor: 'transparent',
                            color: 'transparent'
                        }
                    },
                    data: yAxis_steppingStone
                })
                //原系列改为与透明柱体堆叠显示
                option.series[1].stack = 'Total'
				option.tooltip.trigger = 'axis'
                //以系列1作为tooltip显示值
                option.tooltip.formatter = function (params) {
                    return `${params[1].name} : ${params[1].value}`;
                }
				yinjiushiEchart5.clear()
				// 使用刚指定的配置项和数据显示图表。
				yinjiushiEchart5.setOption(option);
				//根据窗口的大小变动图表
				yinjiushiEchart5.resize();
			})
		})
	}
	const getjiankangshujuChart6 = () => {
		nextTick(async ()=>{
			var xingbieEchart6 = echarts.init(document.getElementById("jiankangshujuxingbieEchart6"),'theme');
			let params = {
                limit:99999,
            }
            let allList_res = await context.$http.get(`jiankangshuju/lists`)
            const allList = allList_res.data.data
            context.$http.get(`jiankangshuju/page`,{params:params}).then(res=>{
                const list = res.data.data.list
                const xingbieList = [...new Set(allList.map(item=>item.xingbie))].splice(0,300)
                const xingmingList = [...new Set(allList.map(item=>item.xingming))].splice(0,300)
				let data = []
				xingbieList.forEach(item=>{
					xingmingList.forEach(item1=>{
						data.push([item,item1,null])
					})
				})
				list.forEach(item=>{
					let xingbieIndex = xingbieList.indexOf(item.xingbie)
					let xingmingIndex = xingmingList.indexOf(item.xingming)
					if(xingbieIndex>=0 && xingmingIndex>=0){
						let index = xingbieIndex*xingmingList.length + xingmingIndex
						data[index][2] += item.kangfupingfen
					}
				})
				let totalArr = data.map(item=>item[2])
				const min = Math.min(...totalArr)
				const max = Math.max(...totalArr)
				let option = {
    tooltip: {
        position: 'top',
        /*
        axisPointer:{     //指示线
            type: 'cross',
        },
        */
    },
    grid: {},
    xAxis: {
        type: 'category',
        data: xingbieList,
        splitArea: {
            show: true
        }
    },
    yAxis: {
        type: 'category',
        data: xingmingList,
        splitArea: {
            show: true
        }
    },
    visualMap: {
        min: min,
        max: max,
        calculable: true,
        orient: 'horizontal',
        left: 'center',
        /*
        type: 'piecewise',  //视觉映射类型
        splitNumber: 5, //分段数量
        inRange: {  //配色
          color: [
            '#313695',
            '#4575b4',
            '#74add1',
            '#abd9e9',
            '#e0f3f8',
            '#ffffbf',
            '#fee090',
            '#fdae61',
            '#f46d43',
            '#d73027',
            '#a50026'
          ]
        }
        */
    },
    series: [
        {
            type: 'heatmap',
            data: data,
            label: {
                show: true
            },
            emphasis: {
                itemStyle: {
                    shadowBlur: 10,
                    shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
            }
        }
    ]
}
                // 使用刚指定的配置项和数据显示图表。
				xingbieEchart6.setOption(option);
                //根据窗口的大小变动图表
                window.onresize = function() {
					xingbieEchart6.resize();
                };
            })
		})
	}
	const dailyChartRange = ref('30')
	const handleDailyRangeChange = () => {
		getjiankangshujuDailyChart(dailyChartRange.value)
	}
	const getjiankangshujuDailyChart = (range = '30') => {
		nextTick(async ()=>{
			var dailyEchart = echarts.init(document.getElementById("jiankangshujuDailyEchart"),'theme');
			let params = {
				limit: 99999,
			}
			context?.$http({
				url: "jiankangshuju/lists",
				method: "get",
				params
			}).then(async res=>{
				let allList = res.data.data || []
				// 按日期分组统计患者数
				let dateCountMap = {}
				allList.forEach(item => {
					if (item.addtime) {
						let date = item.addtime.split(' ')[0]
						if (!dateCountMap[date]) {
							dateCountMap[date] = 0
						}
						dateCountMap[date]++
					}
				})
				let today = new Date()
				today.setHours(0, 0, 0, 0)

				let xAxis = []
				let yAxis = []

				if (range === 'all') {
					// 全部模式：直接用有数据的日期，跳过无数据的空日期
					let sortedDates = Object.keys(dateCountMap).sort()
					if (sortedDates.length === 0) {
						// 无数据，显示近30天
						for (let i = 29; i >= 0; i--) {
							let d = new Date(today)
							d.setDate(today.getDate() - i)
							let ds = d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')
							xAxis.push(ds)
							yAxis.push(0)
						}
					} else {
						// 从最早有数据的日期到今天，中间没有数据的日期也补0
						let earliest = new Date(sortedDates[0])
						earliest.setHours(0,0,0,0)
						let totalDays = Math.floor((today - earliest)/(1000*60*60*24)) + 1
						// 如果跨度超过365天，按月聚合
						if (totalDays > 365) {
							let monthMap = {}
							sortedDates.forEach(ds => {
								let mk = ds.substring(0,7) // YYYY-MM
								if(!monthMap[mk]) monthMap[mk] = 0
								monthMap[mk] += dateCountMap[ds]
							})
							xAxis = Object.keys(monthMap).sort()
							yAxis = xAxis.map(m => monthMap[m])
						} else {
							for (let i = 0; i < totalDays; i++) {
								let d = new Date(earliest)
								d.setDate(earliest.getDate() + i)
								let ds = d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')
								xAxis.push(ds)
								yAxis.push(dateCountMap[ds] || 0)
							}
							// 去掉开头连续为0的日期
							let firstNonZero = yAxis.findIndex(v => v > 0)
							if (firstNonZero > 0) {
								xAxis = xAxis.slice(firstNonZero)
								yAxis = yAxis.slice(firstNonZero)
							}
						}
					}
				} else {
					// 近30天模式
					for (let i = 29; i >= 0; i--) {
						let d = new Date(today)
						d.setDate(today.getDate() - i)
						let ds = d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')
						xAxis.push(ds)
						yAxis.push(dateCountMap[ds] || 0)
					}
				}

				var option = {
					title: {
						show: false,
						text: '每日患者数趋势',
						left: 'center'
					},
					grid: {
						containLabel: true
					},
					tooltip: {
						trigger: 'axis',
						formatter: '{b} : {c} 人'
					},
					xAxis: {
						data: xAxis,
						type: 'category',
						axisLabel: {
							"interval": 0,
							"rotate": 30,
							formatter: (value) => {
								return value.substring(5) // 只显示月-日
							}
						}
					},
					yAxis: {
						type: 'value',
						"minInterval": 1
					},
					series: [{
						data: yAxis,
						type: 'line',
						smooth: true,
						areaStyle: {
							color: {
								type: 'linear',
								x: 0, y: 0, x2: 0, y2: 1,
								colorStops: [
									{ offset: 0, color: '#83ccff' },
									{ offset: 1, color: '#ffffff' }
								]
							}
						},
						lineStyle: { color: '#409eff', width: 2 },
						itemStyle: { color: '#409eff' }
					}]
				}
				dailyEchart.clear()
				dailyEchart.setOption(option);
				dailyEchart.resize();
			})
		})
	}
	const getChartList = () => {
		if(btnAuth('jiankangshuju','首页统计')){
			getjiankangshujuDailyChart()
		}
	}
	//获取统计图数据
	getChartList()
</script>
<style lang="scss" scoped>
	// 首页盒子
	.home_view {
        background: #f0f2f5 !important;
	}

	.showIcons {
		transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
		margin-right: 10px;
	}

	.showIcons1 {
		transform: rotate(-180deg);
	}
</style>
<style>
.condition-box {
	display: flex;
	gap: 10px;
	justify-content: center;
}

.condition-box>* {
	max-width: 300px;
}
.home_view {
    width: 100%;
    padding: 24px;
    background: #f0f2f5 !important;
    height: auto;
    min-height: 100vh;
}
/* 轮播图 */
.home_view .el-carousel{
    width: 100%;
    display: block;
    margin: 0 0 24px !important;
}
.home_view .el-carousel .el-carousel__container{
    height: 260px !important;

}
.home_view .el-carousel .el-carousel__container .el-carousel__item{
    border-radius: 12px;
}
.home_view .el-carousel .el-carousel__container .el-carousel__item img{
    border-radius: 12px;
}

.home_view .projectTitle{
    font-size: 24px;
    color: #1e293b;
    margin-bottom: 24px;
    text-align: center;
    font-weight: 600;
}

.home_view .countList {
    width: 100%;
    margin: 0;
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    justify-content: center;
}
.home_view .count-item {
    min-width: calc(25% - 15px);
    position: relative;
    border-radius: 16px;
    border: none;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    background: #fff !important;
    background-size:100% 100%!important;
    overflow: hidden;
    transition: all 0.3s;
}
.home_view .count-item:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08);
}
.home_view .count-item:nth-child(4n+1) {
    background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%) !important;
}
.home_view .count-item:nth-child(4n+2) {
    background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%) !important;
}
.home_view .count-item:nth-child(4n+3) {
    background: linear-gradient(135deg, #fefce8 0%, #fef9c3 100%) !important;
}
.home_view .count-item:nth-child(4n+4) {
    background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 100%) !important;
}


.home_view .el-card__header {
    display: none;
}

.home_view .count_title {
    color: #475569;
    font-size: 14px;
    font-weight: 500;
}

.home_view .count_num {
    font-size: 36px;
    font-weight: 700;
    line-height: 50px;
    color: #1e293b;
}

.home_view .count-item:before {
    display: none;
}

.home_view {
    padding: 24px;
}

.home_view .chartList {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    margin-top: 24px;
}

.home_view .chartList .chart-item {
    flex: 1;
    min-width: 40%;
    background: #fff;
    border-radius: 16px;
    border: none !important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06) !important;
}
.home_view .chartList .chart-item .chart-title{
     font-size: 18px;
     color: #1e293b;
     font-weight: 600;
     margin-bottom: 12px;
     padding-bottom: 12px;
     border-bottom: 1px solid #f1f5f9;
}

.home_view .row3 {
    display: flex;
    margin-top: 24px;
    gap: 24px;
}
.home_view .el-carousel img {
    object-fit: cover;
}

.home_view .el-carousel {
    margin-bottom: 20px;
}

/* 新闻详情 */
.home_view .home_newsDialog .newImg{
    text-align: center;
    margin-bottom: 12px;
}
.home_view .home_newsDialog .newImg img{
    width: auto !important;
    height: auto !important;
    max-width: 100%;
    max-height: 360px !important;
    border-radius: 8px;
}
.home_view .home_newsDialog .newContent{
    line-height: 1.6;
    color: #475569;
}

/* nb19 */
/* 轮播图 */
.home_view .el-carousel.el-carousel--horizontal.el-carousel--card {
    display:none;
}

/* 总数 */
.home_view .count-item {
    min-width: calc(25% - 15px);
    height: 160px;
    margin: 0;
    position: relative;
    border-radius: 16px;
    border: none!important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    background: #fff !important;
}
.home_view .count-item:before{
    display:none;
}
/* 统计图 */
.home_view .chartList .chart-item .chart-title{
    font-weight: 600;
    font-size: 18px;
    position: relative;
    padding-left: 20px;
}
.home_view .chartList .chart-item .chart-title::before{
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 4px;
    height: 100%;
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    border-radius: 2px;
}
.home_view .chartList .chart-item .chart-header{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    padding-bottom: 12px;
    border-bottom: 1px solid #f1f5f9;
}
.home_view .chartList .chart-item .chart-header .chart-title{
    margin-bottom: 0;
    padding-bottom: 0;
    border-bottom: none;
}

/* 后台首页新闻详情图片*/
.home_newsDialog .newImg{
    width: 100%;
    text-align: center;
    margin: 0 0 12px;
}
.home_newsDialog .newImg img{
    width: auto !important;
    height: auto !important;
    object-fit: contain !important;
    max-height: 400px !important;
    max-width: 100%;
    border-radius: 8px;
}
.home-calendar{
    border: 0px solid #e2e8f0;
    margin: 0px auto 0px;
    width: calc(50% - 12px);
    min-width: 480px;
    height: auto;
    background: #fff;
    border-radius: 16px;
    padding:16px 0px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    flex:1.1;
}
.home-calendar .header{
    width: 100%;
    height: auto;
    background: none;
    padding: 10px 20px 10px 10px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    border-radius: 8px;
    border-width: 0px 0px 0px;
    border-style: solid;
    border-color: #f1f5f9;
}
.home-calendar .header .btn{
  cursor: pointer;
  border: 0px solid #e2e8f0;
  padding: 0px 0px 0px 12px;
  align-items: center;
  color: #64748b;
  font-weight: 600;
  border-radius: 8px;
  display: flex;
  width: auto;
  font-size: inherit;
  justify-content: space-between;
}
.home-calendar .header .title{
  padding: 0px 10px;
  font-size: 24px;
  align-items: center;
  justify-content: center;
  display: flex;
  color: #1e293b;
  flex:1;
}
.home-calendar table{
  width: 100%;
  padding: 0px 0px 0px;
  height: auto;
  background: #fff;
}
.home-calendar tbody,.home-calendar thead{
  width: 100%;
}
.home-calendar tr{
  width: 100%;
  align-items: center;
  justify-content: center;
  display: flex;
}
.home-calendar th{
  align-items: center;
  flex: 1;
  display: flex;
  line-height: 50px;
  justify-content: center;
  color: #64748b;
  font-weight: 500;
  font-size: 13px;
}
.home-calendar td{
  cursor: pointer;
  padding:12px 8px;
  flex: 1;
  display: flex;
  justify-content: center;
  text-align: center;
}

.home-calendar .header .btn.lastYear,.home-calendar .header .btn.nextYear {
    display: none;
}

.home-calendar .btn.lastMonth {
    margin-left: auto;
}

.home-calendar:before {
    content: '日历';
    font-size: 16px;
    color: #1e293b;
    line-height: 40px;
    font-weight: 600;
    display: block;
    padding: 0 20px;
}

.home-calendar .header .btn .text {
    display: none;
}

.home-calendar .lastMonth .iconfont {
    transform: rotate(180deg);
}

.home-calendar .iconfont {
    font-size: 16px;
    background: none;
    border-radius: 50%;
}
/*节日*/
.home-calendar td.festival{
  padding: 8px 5px;
  background: #eff6ff;
  border-radius:8px;
}
.home-calendar td.festival .text .old{
    white-space: nowrap;
}
/*今天*/
.home-calendar table td.today{
    padding: 8px 5px;
    background: var(--theme);
    color: #fff;
    border-radius: 8px;
}

/* nb19 */
.home-calendar:before{
    margin-left:80px;
    font-weight: 600;
font-size: 30px;
color: #1e293b;
}
/* 日历年份 */
.home-calendar .header{
    display:none;
}
.home-calendar table td.today .text {
    background: var(--theme);
    border: none;
    box-shadow: none;
    border-radius: 50%;
    color:#fff;
    padding:0px 10px;
}
.home-calendar table td.today {
    background:none!important;
}


.home-calendar .text{
    padding:0px 10px;
}
.home_view .home-calendar:before {
    content: '日历';
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-weight: 700;
    font-size: 30px;
    text-align: justify;
    font-style: normal;
    text-transform: none;
    float: left;
    color: #1e293b;
}
.home_news .list {
    width: 100%;
    margin: 12px 0 0;
    height:440px;
    overflow-y:auto;
  scrollbar-width: none;
  -ms-overflow-style: none;
}
.home_news {
    width: calc(50% - 12px);
    padding: 20px 24px 16px;
    background: #fff;
    border-radius: 16px;
    height:auto;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    flex:1.02;
}

.home_news .title {
    font-size: 18px;
    color: #1e293b;
    line-height: 1.5;
    font-weight: 600;
}

.home_news .list {
    width: 100%;
    margin: 12px 0 0;
}

.home_news .list .el-carousel{
    width: 100%;
}
.home_news .list .el-carousel .el-carousel__container{
    height: 320px !important;
}
.home_news .list .el-carousel .el-carousel__container .el-carousel__item img{
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.home_news .item {
    width: 100%;
    background: none;
    border-radius: 0px;
    border-top: 1px solid #f1f5f9;
    padding:12px 0 0;
    margin-bottom: 12px;
    display: flex;
    transition: background 0.2s;
}
.home_news .item:hover {
    cursor: pointer;
    background: #f8fafc;
    border-radius: 8px;
}
.home_news .item .imgbox{
    margin-right: 16px;
    flex-shrink: 0;
}
.home_news .item .imgbox img{
    width: 80px;
    height: 80px;
    border-radius: 8px;
    object-fit: cover;
}

.home_news .item .content{
}
.home_news .item .content .row1 {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
}
.home_news .item .content .row1 .t1 {
    width: 100%;
    font-size: 15px;
    color: #1e293b;
    font-weight: 500;
}
.home_news .item .content .row1 .time {
    font-size: 13px;
    color: #94a3b8;
    white-space: nowrap;
    flex-shrink: 0;
}
.home_news .item .content .row2 {
    width: 100%;
    color: #64748b;
    margin-top: 8px;
    display: block;
    display:-webkit-box;
    text-overflow:ellipsis;
    overflow:hidden;
    -webkit-box-orient:vertical;
    -webkit-line-clamp:2;
    font-size: 14px;
    line-height: 1.5;
}
/* nb19 */
.home_view .home_news .title::before {
    display: none;
}
.home_view .home_news .title {
    text-align: left;
    font-weight: 600;
    font-size: 18px;
    color: #1e293b;
    position: relative !important;
    padding-left: 0;
    display: flex;
    align-items: center;
    gap: 8px;
}
.home_view .home_news .title::after {
    content: "";
    width: 4px;
    height: 18px;
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    border-radius: 2px;
    flex-shrink: 0;
}
.home_news .item .content .row1 .time{
    padding-right:0;
    position:relative;
}
.home_news .item .content .row1 .time::before {
    display: none;
}
.home_news .item{
box-shadow: none;
border-radius: 0;
border-left: none;
padding-left:0;
border-top: 1px solid #f1f5f9;
}
</style>