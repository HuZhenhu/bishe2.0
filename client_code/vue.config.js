// var webpack = require('webpack');
const path = require('path')

function resolve(dir) {
	return path.join(__dirname, dir)
}

function publicPath() {
	if (process.env.NODE_ENV == 'production') {
		return "././";
	} else {
		return "/";
	}
}
// vue.config.js
module.exports = {
	// publicPath:"././",
	publicPath: publicPath(),
	configureWebpack: config => {
        // 生产环境优化配置
        if (process.env.NODE_ENV === 'production') {
            config.optimization = {
                ...(config.optimization || {}),
                minimize: true, // 启用代码压缩
                minimizer: [
                    // 使用Terser进行JS压缩
                    '...', // 保留默认的Terser配置
                ],
                // 代码分割配置
                splitChunks: {
                    chunks: 'all',
                    minSize: 20000, // 生成块的最小大小（字节）
                    maxSize: 244000, // 尝试将大于maxSize的块拆分为较小的部分
                    minChunks: 1, // 共享模块的最小块数
                    maxAsyncRequests: 30, // 按需加载时的最大并行请求数
                    maxInitialRequests: 30, // 入口点的最大并行请求数
                    automaticNameDelimiter: '~',
                    cacheGroups: {
                        // 提取第三方库
                        vendors: {
                            test: /[\\/]node_modules[\\/]/,
                            priority: -10,
                            name(module) {
                                // 获取第三方包名称
                                const match = module.context.match(/[\\/]node_modules[\\/](.*?)([\\/]|$)/);
                                if (!match) return 'vendor';
                                const packageName = match[1];
                                return `vendor.${packageName.replace('@', '')}`;
                            },
                        },
                        // 提取Element Plus
                        elementPlus: {
                            name: 'vendor.element-plus',
                            test: /[\\/]node_modules[\\/]element-plus[\\/]/,
                            priority: 20, // 优先级高于vendors
                        },
                        // 提取ECharts（如果使用）
                        echarts: {
                            name: 'vendor.echarts',
                            test: /[\\/]node_modules[\\/]echarts[\\/]/,
                            priority: 20,
                        },
                        // 提取公共模块
                        common: {
                            name: 'common',
                            minChunks: 2,
                            priority: -20,
                            reuseExistingChunk: true,
                        },
                        // 提取样式文件
                        styles: {
                            name: 'styles',
                            test: /\.(css|scss|sass|less)$/,
                            chunks: 'all',
                            enforce: true,
                        },
                    },
                },
                // 运行时块
                runtimeChunk: {
                    name: 'runtime',
                },
            };

            // 启用性能提示
            config.performance = {
                hints: 'warning',
                maxEntrypointSize: 512000, // 入口点最大大小（字节）
                maxAssetSize: 512000, // 资源最大大小（字节）
            };
        } else {
            // 开发环境配置
            config.optimization = {
                ...(config.optimization || {}),
                minimize: false, // 开发环境不压缩
            };
        }

        config.resolve = {
            ...config.resolve,
            fallback: {
                path: require.resolve("path-browserify")
            },
            // 别名配置，优化导入
            alias: {
                '@': resolve('src'),
                'assets': resolve('src/assets'),
                'components': resolve('src/components'),
                'views': resolve('src/views'),
                'utils': resolve('src/utils'),
            }
        };

        // 生产环境特定插件
        if (process.env.NODE_ENV === 'production') {
            // 可以在这里添加生产环境特定插件
        }
    },
	lintOnSave: false,
	devServer: {
		client:{
            overlay: {
                errors:true,
                runtimeErrors:false,
                warnings:false
            },
        },
		open:true,
		host: "localhost", //指定使用一个 host。默认是 localhost，这里默认值即可
		port: 8082, //指定端口
		hot: true, // 开启热更新
		https: false, // 是否开启https模式
		proxy: { // 请求代理服务器
			[process.env.VUE_APP_BASE_API]: { //带上api前缀的
				target: process.env.VUE_APP_BASE_API_URL, //代理目标地址
				changeOrigin: true,
				secure: false,
				pathRewrite: { // 在发出请求后将/api替换为''空值，这样不影响接口请求
					['^' + process.env.VUE_APP_BASE_API]: process.env.VUE_APP_BASR_API_PREFIX
				}
			}
		}
	},
	chainWebpack(config) {
		config.module
			.rule('svg')
			.exclude.add(resolve('src/icons'))
			.end()
		config.module
			.rule('icons')
			.test(/\.svg$/)
			.include.add(resolve('src/icons'))
			.end()
			.use('svg-sprite-loader')
			.loader('svg-sprite-loader')
			.options({
				symbolId: 'icon-[name]'
			})
			.end()
		config.plugin('define').tap((definitions) => {
			Object.assign(definitions[0], {
				__VUE_OPTIONS_API__: 'true',
				__VUE_PROD_DEVTOOLS__: 'false',
				__VUE_PROD_HYDRATION_MISMATCH_DETAILS__: 'false'
			})
			return definitions
		})
	}
}
