<template>
  <div class="chart-loader" :class="containerClass" :style="containerStyle">
    <!-- 加载状态 -->
    <div v-if="loading" class="loader-state loading-state">
      <div class="loader-content">
        <el-icon class="loader-icon" :class="loaderIconClass">
          <Loading v-if="!customLoaderIcon" />
          <component v-else :is="customLoaderIcon" />
        </el-icon>
        <div class="loader-text">{{ loadingText }}</div>
        <div v-if="loadingSubtext" class="loader-subtext">{{ loadingSubtext }}</div>
        <el-progress
          v-if="showProgress"
          :percentage="progress"
          :status="progressStatus"
          :stroke-width="6"
          :text-inside="true"
          style="width: 200px; margin-top: 16px;"
        />
      </div>
    </div>

    <!-- 空状态 -->
    <div v-else-if="isEmpty" class="loader-state empty-state">
      <div class="loader-content">
        <el-icon class="loader-icon" :class="emptyIconClass">
          <DataBoard v-if="!customEmptyIcon" />
          <component v-else :is="customEmptyIcon" />
        </el-icon>
        <div class="loader-text">{{ emptyText }}</div>
        <div v-if="emptySubtext" class="loader-subtext">{{ emptySubtext }}</div>
        <el-button
          v-if="showEmptyAction"
          type="primary"
          size="small"
          :loading="actionLoading"
          @click="handleEmptyAction"
          style="margin-top: 16px;"
        >
          {{ emptyActionText }}
        </el-button>
      </div>
    </div>

    <!-- 错误状态 -->
    <div v-else-if="error" class="loader-state error-state">
      <div class="loader-content">
        <el-icon class="loader-icon" :class="errorIconClass">
          <Warning v-if="!customErrorIcon" />
          <component v-else :is="customErrorIcon" />
        </el-icon>
        <div class="loader-text">{{ errorText }}</div>
        <div v-if="errorSubtext" class="loader-subtext">{{ errorSubtext }}</div>
        <div class="error-actions" style="margin-top: 16px;">
          <el-button
            type="primary"
            size="small"
            :loading="retryLoading"
            @click="handleRetry"
          >
            重试
          </el-button>
          <el-button
            v-if="showErrorDetails"
            type="text"
            size="small"
            @click="showErrorDetailsModal = true"
          >
            查看详情
          </el-button>
        </div>
      </div>
    </div>

    <!-- 成功状态（显示内容） -->
    <div v-else class="loader-content">
      <slot />
    </div>

    <!-- 错误详情弹窗 -->
    <el-dialog
      v-model="showErrorDetailsModal"
      title="错误详情"
      width="500px"
      destroy-on-close
    >
      <div class="error-details">
        <pre class="error-details-content">{{ errorDetails }}</pre>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="showErrorDetailsModal = false">关闭</el-button>
          <el-button type="primary" @click="copyErrorDetails">复制错误信息</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Loading, Warning, DataBoard } from '@element-plus/icons-vue'

// Props定义
const props = defineProps({
  // 加载状态
  loading: {
    type: Boolean,
    default: false
  },
  // 空状态
  isEmpty: {
    type: Boolean,
    default: false
  },
  // 错误状态
  error: {
    type: [String, Error, Object],
    default: ''
  },
  // 容器类名
  containerClass: {
    type: [String, Array, Object],
    default: ''
  },
  // 容器样式
  containerStyle: {
    type: [String, Object],
    default: 'min-height: 200px;'
  },
  // 加载文本
  loadingText: {
    type: String,
    default: '数据加载中...'
  },
  // 加载副文本
  loadingSubtext: {
    type: String,
    default: ''
  },
  // 空状态文本
  emptyText: {
    type: String,
    default: '暂无数据'
  },
  // 空状态副文本
  emptySubtext: {
    type: String,
    default: ''
  },
  // 错误状态文本
  errorText: {
    type: String,
    default: '数据加载失败'
  },
  // 错误状态副文本
  errorSubtext: {
    type: String,
    default: ''
  },
  // 自定义加载图标
  customLoaderIcon: {
    type: Object,
    default: null
  },
  // 自定义空状态图标
  customEmptyIcon: {
    type: Object,
    default: null
  },
  // 自定义错误图标
  customErrorIcon: {
    type: Object,
    default: null
  },
  // 是否显示进度条
  showProgress: {
    type: Boolean,
    default: false
  },
  // 进度值
  progress: {
    type: Number,
    default: 0,
    validator: (value) => value >= 0 && value <= 100
  },
  // 进度条状态
  progressStatus: {
    type: String,
    default: '',
    validator: (value) => ['', 'success', 'exception', 'warning'].includes(value)
  },
  // 是否显示空状态操作按钮
  showEmptyAction: {
    type: Boolean,
    default: false
  },
  // 空状态操作按钮文本
  emptyActionText: {
    type: String,
    default: '添加数据'
  },
  // 空状态操作加载状态
  actionLoading: {
    type: Boolean,
    default: false
  },
  // 是否显示错误详情
  showErrorDetails: {
    type: Boolean,
    default: true
  },
  // 重试加载状态
  retryLoading: {
    type: Boolean,
    default: false
  },
  // 加载器图标类名
  loaderIconClass: {
    type: [String, Array, Object],
    default: ''
  },
  // 空状态图标类名
  emptyIconClass: {
    type: [String, Array, Object],
    default: ''
  },
  // 错误图标类名
  errorIconClass: {
    type: [String, Array, Object],
    default: ''
  }
})

// 定义可触发的事件
const emit = defineEmits([
  'retry',
  'empty-action',
  'error-details-copied'
])

// 响应式状态
const showErrorDetailsModal = ref(false)

// 计算属性
const errorDetails = computed(() => {
  if (!props.error) return ''

  if (typeof props.error === 'string') {
    return props.error
  } else if (props.error instanceof Error) {
    return `${props.error.name}: ${props.error.message}\n\n${props.error.stack || 'No stack trace'}`
  } else if (typeof props.error === 'object') {
    try {
      return JSON.stringify(props.error, null, 2)
    } catch {
      return String(props.error)
    }
  }
  return String(props.error)
})

// 处理重试
const handleRetry = () => {
  emit('retry')
}

// 处理空状态操作
const handleEmptyAction = () => {
  emit('empty-action')
}

// 复制错误详情
const copyErrorDetails = async () => {
  try {
    await navigator.clipboard.writeText(errorDetails.value)
    emit('error-details-copied', errorDetails.value)
  } catch (err) {
    console.error('复制失败:', err)
  }
}
</script>

<style scoped>
.chart-loader {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

.loader-state {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: rgba(255, 255, 255, 0.9);
  z-index: 10;
}

.loader-content {
  text-align: center;
  max-width: 400px;
  padding: 20px;
}

.loader-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.loader-text {
  font-size: 16px;
  font-weight: 500;
  color: #303133;
  margin-bottom: 8px;
}

.loader-subtext {
  font-size: 14px;
  color: #909399;
  line-height: 1.5;
}

.loading-state .loader-icon {
  color: #409eff;
  animation: spin 1s linear infinite;
}

.empty-state .loader-icon {
  color: #909399;
}

.error-state .loader-icon {
  color: #f56c6c;
}

.error-actions {
  display: flex;
  gap: 8px;
  justify-content: center;
}

.error-details {
  background-color: #f5f7fa;
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  padding: 12px;
  max-height: 300px;
  overflow: auto;
}

.error-details-content {
  margin: 0;
  font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
  font-size: 12px;
  line-height: 1.5;
  color: #c7254e;
  background-color: #f9f2f4;
  padding: 10px;
  border-radius: 3px;
  white-space: pre-wrap;
  word-break: break-all;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
</style>
