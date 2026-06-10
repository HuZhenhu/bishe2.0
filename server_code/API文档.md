# 医疗健康数据分析系统 API 文档

## 概述

本文档描述了医疗健康数据分析系统的REST API接口。所有API都遵循统一的响应格式：

```json
{
  "code": 0,
  "msg": "success",
  "data": {}
}
```

其中：
- `code`: 状态码，0表示成功，非0表示错误
- `msg`: 状态消息
- `data`: 响应数据

## 基础分析API

### 1. 服务状态查询

获取分析服务状态和配置信息。

- **URL**: `GET /api/analytics/v1/status`
- **参数**: 无
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "status": {
      "status": "healthy",
      "available_services": ["trend_analysis", "anomaly_detection", "risk_assessment"],
      "cache_enabled": true
    },
    "config": {
      "cache_enabled": true,
      "cache_timeout": 300,
      "enabled_services": ["trend_analysis", "anomaly_detection", "risk_assessment"],
      "max_concurrent_requests": 10
    },
    "timestamp": "2024-01-01T10:00:00"
  }
}
```

### 2. 异常检测API

检测患者健康数据中的异常点。

- **URL**: `GET /api/analytics/v1/anomalies`
- **参数**:
  - `patient_id` (必需): 患者ID（用户账号）
  - `timeframe` (可选): 时间范围（7d/30d/90d/all，默认all）
  - `severity_filter` (可选): 异常等级过滤（all/高危/中危/低危，默认all）
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "patient_id": "patient_001",
    "patient_name": "张三",
    "timeframe": "30d",
    "total_anomalies": 5,
    "anomalies": [
      {
        "metric": "blood_pressure_systolic",
        "value": 180,
        "normal_range": "90-140",
        "timestamp": "2024-01-01 08:00:00",
        "severity": "高危"
      }
    ],
    "summary": "检测到5项异常数据，其中3项高危异常"
  }
}
```

### 3. 一键智能分析API

综合性的患者健康分析，包括趋势、异常、风险评估。

- **URL**: `GET /api/analytics/v1/smart-analysis`
- **参数**:
  - `patient_id` (必需): 患者ID（用户账号）
  - `timeframe` (可选): 时间范围（7d/30d/90d，默认90d）
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "patient_id": "patient_001",
    "patient_name": "张三",
    "analysis_time": "2024-01-01 10:00:00",
    "health_metrics": {
      "blood_pressure_status": "高血压",
      "blood_sugar_status": "正常",
      "bmi_status": "超重"
    },
    "trend_analysis": {
      "blood_pressure_systolic": {"trend": "上升", "rate": 0.5},
      "blood_sugar": {"trend": "稳定", "rate": 0.1}
    },
    "anomalies": [...],
    "risk_assessment": {
      "risk_level": "中风险",
      "risk_score": 65,
      "top_risks": ["心血管疾病", "糖尿病"]
    },
    "ai_suggestions": {
      "suggestions": [
        {
          "title": "血压管理建议",
          "content": "血压持续偏高，建议低盐饮食、适度运动",
          "type": "warning",
          "priority": "高"
        }
      ]
    },
    "summary": "健康状况需要关注：检测到多项异常数据，综合评估为中风险"
  }
}
```

### 4. 趋势分析API

分析患者健康指标的趋势变化。

- **URL**: `GET /api/analytics/v1/trends`
- **参数**:
  - `patient_id` (必需): 患者ID
  - `timeframe` (可选): 时间范围（7d/30d/90d/all，默认all）
  - `metrics` (可选): 指标列表，JSON数组格式
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "patient_info": {...},
    "timeframe": "90d",
    "trends": {
      "blood_pressure_systolic": {
        "data_points": [...],
        "trend": "上升",
        "slope": 0.8,
        "r_squared": 0.75
      },
      "blood_sugar": {
        "data_points": [...],
        "trend": "稳定",
        "slope": 0.1,
        "r_squared": 0.15
      }
    }
  }
}
```

### 5. 风险评估API

评估患者健康风险等级。

- **URL**: `GET /api/analytics/v1/risks`
- **参数**:
  - `patient_id` (必需): 患者ID
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "risk_level": "中风险",
    "risk_score": 65,
    "risk_factors": [
      {"factor": "血压偏高", "score": 25, "contribution": 38.5},
      {"factor": "BMI超标", "score": 20, "contribution": 30.8},
      {"factor": "血脂异常", "score": 15, "contribution": 23.1}
    ],
    "prediction": {
      "cardiovascular_risk": 0.35,
      "diabetes_risk": 0.22,
      "stroke_risk": 0.18
    },
    "recommendations": [
      "定期监测血压",
      "控制体重，BMI目标<24",
      "低脂饮食，减少饱和脂肪摄入"
    ]
  }
}
```

### 6. 患者聚类分析API

对患者群体进行聚类分析，发现患者亚群。

- **URL**: `GET /api/analytics/v1/clusters`
- **参数**:
  - `patient_ids` (可选): 患者ID列表，逗号分隔
  - `cluster_count` (可选): 聚类数量，默认3
  - `limit` (可选): 患者数量限制，默认50
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "cluster_count": 3,
    "clusters": {
      "cluster_0": {
        "size": 15,
        "center": {
          "age": 45.2,
          "blood_pressure_systolic": 135.5,
          "blood_sugar": 6.2
        },
        "characteristics": "中年患者，血压轻度偏高",
        "patient_ids": ["patient_001", "patient_002", ...]
      },
      "cluster_1": {
        "size": 22,
        "center": {
          "age": 62.8,
          "blood_pressure_systolic": 148.3,
          "blood_sugar": 7.8
        },
        "characteristics": "老年患者，高血压和高血糖",
        "patient_ids": ["patient_003", "patient_004", ...]
      }
    },
    "summary": "识别出3个患者群体：健康群体(15人)、风险群体(22人)、慢性病群体(13人)"
  }
}
```

### 7. 统计分析API

对健康数据进行统计分析。

- **URL**: `GET /api/analytics/v1/statistics`
- **参数**:
  - `model` (可选): 模型名称，默认"jiankangshuju"
  - `x_column` (必需): X轴列名
  - `y_column` (可选): Y轴列名
  - `stat_type` (可选): 统计类型（sum/avg/max/min/count，默认sum）
  - `time_stat_type` (可选): 时间统计类型（day/month/year）
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "stat_type": "avg",
    "x_column": "addtime",
    "y_column": "xueyashousuoya",
    "time_stat_type": "month",
    "results": [
      {"period": "2024-01", "value": 128.5, "count": 45},
      {"period": "2024-02", "value": 130.2, "count": 52},
      {"period": "2024-03", "value": 132.8, "count": 48}
    ],
    "summary": {
      "mean": 130.5,
      "std": 8.2,
      "min": 115.0,
      "max": 155.0,
      "count": 145
    }
  }
}
```

### 8. 报告生成API

生成健康报告。

- **URL**: `GET /api/analytics/v1/reports`
- **参数**:
  - `patient_id` (必需): 患者ID
  - `report_type` (可选): 报告类型（health_summary/detailed/comparison，默认health_summary）
  - `format` (可选): 报告格式（pdf/html/docx，默认pdf）
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "report_id": "report_20240101_001",
    "report_type": "health_summary",
    "format": "pdf",
    "download_url": "/api/reports/download/report_20240101_001.pdf",
    "generation_time": "2024-01-01T10:00:00",
    "metadata": {
      "patient_id": "patient_001",
      "patient_name": "张三",
      "period": "2023年1月-12月",
      "pages": 8
    }
  }
}
```

### 9. 缓存管理API

管理分析服务的缓存。

- **URL**: `GET /api/analytics/v1/cache`
- **参数**:
  - `action` (可选): 操作（clear/status，默认status）
  - `service_name` (可选): 服务名称（clear操作时使用）
- **响应示例** (status):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "action": "status",
    "cache_enabled": true,
    "cache_timeout": 300,
    "cache_prefix": "analytics_",
    "service_stats": {
      "trend_analysis": {"hits": 245, "misses": 32, "hit_rate": 0.88},
      "anomaly_detection": {"hits": 189, "misses": 41, "hit_rate": 0.82}
    }
  }
}
```

## 机器学习API

### 10. 机器学习服务状态

获取机器学习服务状态和可用算法。

- **URL**: `GET /api/analytics/v1/ml/status`
- **参数**: 无
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "status": {
      "status": "healthy",
      "available_algorithms": ["kmeans", "dbscan", "isolation_forest", "random_forest_classifier"],
      "libraries": {
        "scikit-learn": true,
        "statsmodels": true,
        "pmdarima": false
      }
    },
    "ml_service_available": true,
    "timestamp": "2024-01-01T10:00:00"
  }
}
```

### 11. 机器学习算法列表

获取所有可用的机器学习算法及其描述。

- **URL**: `GET /api/analytics/v1/ml/algorithms`
- **参数**: 无
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "algorithms": ["kmeans", "dbscan", "hierarchical", "isolation_forest", "local_outlier_factor", "random_forest_classifier", "random_forest_regressor", "linear_regression", "arima", "exponential_smoothing", "pca"],
    "categorized_algorithms": {
      "clustering": [
        {"name": "kmeans", "description": "K-means聚类算法，用于患者分群", "available": true},
        {"name": "dbscan", "description": "基于密度的聚类算法", "available": true},
        {"name": "hierarchical", "description": "层次聚类算法", "available": true}
      ],
      "anomaly_detection": [
        {"name": "isolation_forest", "description": "孤立森林异常检测", "available": true},
        {"name": "local_outlier_factor", "description": "局部异常因子检测", "available": true}
      ],
      "classification": [
        {"name": "random_forest_classifier", "description": "随机森林分类器，用于疾病风险预测", "available": true},
        {"name": "gradient_boosting_classifier", "description": "梯度提升分类器", "available": true}
      ],
      "regression": [
        {"name": "random_forest_regressor", "description": "随机森林回归器", "available": true},
        {"name": "linear_regression", "description": "线性回归", "available": true}
      ],
      "time_series": [
        {"name": "arima", "description": "ARIMA时间序列预测", "available": true},
        {"name": "exponential_smoothing", "description": "指数平滑时间序列预测", "available": true}
      ],
      "dimensionality_reduction": [
        {"name": "pca", "description": "主成分分析降维", "available": true}
      ]
    },
    "total_algorithms": 11,
    "libraries": {
      "scikit-learn": true,
      "statsmodels": true,
      "pmdarima": false
    },
    "ml_service_available": true,
    "timestamp": "2024-01-01T10:00:00"
  }
}
```

### 12. 训练机器学习模型

训练机器学习模型。

- **URL**: `POST /api/analytics/v1/ml/train`
- **请求体** (JSON):
```json
{
  "algorithm": "random_forest_classifier",
  "data": [
    {"feature1": 1.0, "feature2": 2.0, "feature3": 3.0, "label": 0},
    {"feature1": 1.5, "feature2": 2.5, "feature3": 3.5, "label": 1},
    {"feature1": 0.5, "feature2": 1.5, "feature3": 2.5, "label": 0}
  ],
  "params": {
    "n_estimators": 100,
    "max_depth": 10
  },
  "save_model": true
}
```
- **参数说明**:
  - `algorithm` (必需): 算法名称
  - `data` (必需): 训练数据，JSON数组格式
  - `params` (可选): 算法参数，JSON对象
  - `save_model` (可选): 是否保存模型，默认true
- **响应示例**:
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "model_id": "random_forest_classifier_20240101_100000",
    "algorithm": "random_forest_classifier",
    "metrics": {
      "accuracy": 0.85,
      "precision": 0.82,
      "recall": 0.88,
      "f1_score": 0.85
    },
    "feature_importance": {
      "feature1": 0.45,
      "feature2": 0.35,
      "feature3": 0.20
    },
    "training_time": "2024-01-01T10:00:00",
    "params": {
      "n_estimators": 100,
      "max_depth": 10
    }
  }
}
```

### 13. 使用模型进行预测

使用已训练的模型进行预测。

- **URL**: `POST /api/analytics/v1/ml/predict`
- **请求体** (JSON):
```json
{
  "model_id": "random_forest_classifier_20240101_100000",
  "data": [
    {"feature1": 1.2, "feature2": 2.3, "feature3": 3.1},
    {"feature1": 0.8, "feature2": 1.9, "feature3": 2.8}
  ]
}
```
- **参数说明**:
  - `model_id` (必需): 模型ID
  - `data` (必需): 预测数据，JSON数组格式
- **响应示例** (分类):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "predictions": [0, 1],
    "probabilities": [[0.85, 0.15], [0.22, 0.78]],
    "algorithm": "random_forest_classifier",
    "model_id": "random_forest_classifier_20240101_100000"
  }
}
```
- **响应示例** (聚类):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "clusters": [0, 1, 0, 2],
    "algorithm": "kmeans",
    "model_id": "kmeans_20240101_100000"
  }
}
```
- **响应示例** (异常检测):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "anomalies": [false, true, false, false],
    "algorithm": "isolation_forest",
    "model_id": "isolation_forest_20240101_100000"
  }
}
```

### 14. 评估机器学习模型

评估已训练模型的性能。

- **URL**: `POST /api/analytics/v1/ml/evaluate`
- **请求体** (JSON):
```json
{
  "model_id": "random_forest_classifier_20240101_100000",
  "test_data": [
    {"feature1": 1.0, "feature2": 2.0, "feature3": 3.0},
    {"feature1": 1.5, "feature2": 2.5, "feature3": 3.5}
  ],
  "true_labels": [0, 1]
}
```
- **参数说明**:
  - `model_id` (必需): 模型ID
  - `test_data` (必需): 测试数据，JSON数组格式
  - `true_labels` (可选): 真实标签，分类/回归必需
- **响应示例** (分类):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "algorithm_type": "classification",
    "algorithm_name": "random_forest_classifier",
    "metrics": {
      "accuracy": 0.82,
      "precision": 0.80,
      "recall": 0.85,
      "f1_score": 0.82
    },
    "evaluation_time": "2024-01-01T10:00:00"
  }
}
```
- **响应示例** (回归):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "algorithm_type": "regression",
    "algorithm_name": "random_forest_regressor",
    "metrics": {
      "mae": 0.25,
      "mse": 0.10,
      "rmse": 0.32,
      "r2": 0.78
    },
    "evaluation_time": "2024-01-01T10:00:00"
  }
}
```
- **响应示例** (聚类):
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "algorithm_type": "clustering",
    "algorithm_name": "kmeans",
    "metrics": {
      "silhouette_score": 0.65,
      "davies_bouldin_score": 0.82,
      "cluster_count": 3,
      "samples_count": 100
    },
    "evaluation_time": "2024-01-01T10:00:00"
  }
}
```

## 错误处理

所有API都遵循统一的错误响应格式：

```json
{
  "code": 500,
  "msg": "错误描述",
  "data": {}
}
```

常见错误码：
- `400`: 请求参数错误
- `401`: 未授权
- `403`: 禁止访问
- `404`: 资源不存在
- `500`: 服务器内部错误
- `503`: 服务不可用

## 认证与授权

大多数API需要用户认证。认证通过HTTP头部或会话cookie实现：

```
Authorization: Bearer <token>
```

或者使用会话认证（Django默认）。

## 速率限制

API有速率限制：
- 普通用户：60请求/分钟
- 高级用户：120请求/分钟
- 管理员：300请求/分钟

超过限制会返回429状态码。

## 数据格式

- 所有日期时间使用ISO 8601格式：`YYYY-MM-DDTHH:MM:SS`
- 数值使用浮点数或整数
- 布尔值使用true/false
- 空值使用null

## 版本控制

API版本通过URL路径控制：`/api/analytics/v1/`

未来版本将使用v2、v3等。

## 兼容性

为了保持向后兼容，系统同时支持新旧API：
- 旧API：`/health_analytics/anomalies`
- 新API：`/api/analytics/v1/anomalies`

建议新开发使用新API格式。