module.exports = {
  presets: [
    [
      '@vue/cli-plugin-babel/preset',
      {
        // 按需加载polyfill，减少打包体积
        useBuiltIns: 'usage',
        corejs: 3,
        // 配置目标浏览器，避免不必要的polyfill
        targets: {
          browsers: [
            '> 1%',
            'last 2 versions',
            'not dead',
            'not ie 11'
          ],
          // 针对现代浏览器优化
          esmodules: true
        }
      }
    ]
  ],
  // 插件配置
  plugins: [
    // 按需加载Element Plus组件，减少打包体积
    [
      'import',
      {
        libraryName: 'element-plus',
        customStyleName: (name) => {
          // 按需导入Element Plus样式
          return `element-plus/theme-chalk/${name}.css`;
        },
      },
      'element-plus'
    ],
    // 其他优化插件可以根据需要添加
  ]
}
