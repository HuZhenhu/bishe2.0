<template>
	<router-view />
</template>
<script setup>
	import {
		provide
	} from "vue";
	provide("baseUrl", process.env.VUE_APP_BASE_API)
	const debounce = (fn, delay) => {
		let timer = null;
		return function() {
			let context = this;
			let args = arguments;
			clearTimeout(timer);
			timer = setTimeout(function() {
				fn.apply(context, args);
			}, delay);
		}
	}
	
	const _ResizeObserver = window.ResizeObserver;
	window.ResizeObserver = class ResizeObserver extends _ResizeObserver {
		constructor(callback) {
			callback = debounce(callback, 16);
			super(callback);
		}
	}
</script>
<style lang="scss">
	#app {
		font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
		-webkit-font-smoothing: antialiased;
		-moz-osx-font-smoothing: grayscale;
		color: #334155;
		line-height: 1.5;
	}
	body {
		margin: 0;
		background: #f0f2f5;
	}
	* {
		box-sizing: border-box;
	}
	.el-select .el-input {
		font-size: inherit;
	}
	.el-input__inner {
		color: inherit;
	}
	/* Element Plus 按钮圆角统一 */
	.el-button {
		border-radius: 8px;
		font-weight: 500;
		transition: all 0.2s;
	}
	/* Element Plus 对话框美化 */
	.el-dialog {
		border-radius: 16px;
		overflow: hidden;
	}
	.el-dialog__header {
		padding: 20px 24px 16px;
		border-bottom: 1px solid #f1f5f9;
		margin-right: 0;
	}
	.el-dialog__title {
		font-weight: 600;
		color: #1e293b;
	}
	.el-dialog__body {
		padding: 24px;
	}
	/* Element Plus 分页美化 */
	.el-pagination {
		--el-pagination-button-bg-color: #fff;
	}
	.el-pagination .el-pager li {
		border-radius: 8px;
		margin: 0 2px;
	}
	/* Element Plus 消息框美化 */
	.el-message-box {
		border-radius: 16px;
	}
	/* Element Plus 表单标签 */
	.el-form-item__label {
		color: #475569;
		font-weight: 500;
	}
	/* Element Plus 输入框聚焦 */
	.el-input__wrapper:hover,
	.el-textarea__inner:hover {
		box-shadow: 0 0 0 1px #cbd5e1 inset;
	}
	nav {
		padding: 30px;

		a {
			font-weight: bold;
			color: #334155;

			&.router-link-exact-active {
				color: #3b82f6;
			}
		}
	}
</style>