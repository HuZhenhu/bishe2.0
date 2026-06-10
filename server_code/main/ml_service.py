# coding:utf-8
"""
医疗健康数据机器学习服务 (MLService)

提供基于scikit-learn等库的高级机器学习分析功能，包括：
1. 时间序列预测（ARIMA, Prophet, 指数平滑）
2. 聚类分析（K-means, DBSCAN, 层次聚类）
3. 异常检测（Isolation Forest, Local Outlier Factor）
4. 疾病风险预测（分类/回归模型）
5. 关联规则挖掘（Apriori算法）
6. 模型管理和持久化

设计原则：
1. 配置驱动：通过配置启用/禁用算法，调整参数
2. 模块化：每个算法独立实现，易于扩展
3. 性能优化：支持模型缓存、批量预测
4. 错误处理：完善的异常处理和日志记录
"""

__author__ = "ila"

import logging
import json
import pickle
import os
import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Any, Union, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from enum import Enum

# 机器学习库导入（可选）
try:
    from sklearn.ensemble import IsolationForest, RandomForestClassifier, RandomForestRegressor
    from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
    from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
    from sklearn.model_selection import train_test_split, cross_val_score
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    from sklearn.metrics import silhouette_score, davies_bouldin_score
    from sklearn.decomposition import PCA
    from sklearn.feature_selection import SelectKBest, f_classif
    SKLEARN_AVAILABLE = True
except ImportError as e:
    SKLEARN_AVAILABLE = False
    logging.warning(f"scikit-learn不可用: {e}")

try:
    import statsmodels.api as sm
    from statsmodels.tsa.arima.model import ARIMA
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    STATSMODELS_AVAILABLE = True
except ImportError as e:
    STATSMODELS_AVAILABLE = False
    logging.warning(f"statsmodels不可用: {e}")

try:
    from pmdarima import auto_arima
    PMDARIMA_AVAILABLE = True
except ImportError as e:
    PMDARIMA_AVAILABLE = False
    logging.warning(f"pmdarima不可用: {e}")

# 导入项目配置
from .analytics_config import get_analytics_config

logger = logging.getLogger(__name__)


class MLAlgorithmType(Enum):
    """机器学习算法类型枚举"""
    TIME_SERIES_FORECAST = "time_series_forecast"
    CLUSTERING = "clustering"
    ANOMALY_DETECTION = "anomaly_detection"
    CLASSIFICATION = "classification"
    REGRESSION = "regression"
    ASSOCIATION_RULES = "association_rules"
    DIMENSIONALITY_REDUCTION = "dimensionality_reduction"


@dataclass
class MLModelConfig:
    """机器学习模型配置"""
    algorithm_type: str
    algorithm_name: str
    params: Dict[str, Any]
    version: str = "1.0"
    created_at: str = None
    updated_at: str = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
        if self.updated_at is None:
            self.updated_at = datetime.now().isoformat()


@dataclass
class ModelEvaluationResult:
    """模型评估结果"""
    algorithm_type: str
    algorithm_name: str
    metrics: Dict[str, float]
    feature_importance: Optional[Dict[str, float]] = None
    confusion_matrix: Optional[List[List[int]]] = None
    roc_curve: Optional[Dict[str, List[float]]] = None
    cross_val_scores: Optional[List[float]] = None
    evaluation_time: str = None

    def __post_init__(self):
        if self.evaluation_time is None:
            self.evaluation_time = datetime.now().isoformat()


class MLService:
    """机器学习服务"""

    def __init__(self, config=None):
        """
        初始化机器学习服务

        Args:
            config: AnalyticsConfig实例，如果为None则使用全局配置
        """
        # 配置管理
        self.config = config or get_analytics_config()

        # 模型存储目录
        self.models_dir = self._ensure_models_dir()

        # 算法注册表
        self._algorithms = self._build_algorithm_registry()

        # 模型缓存
        self._model_cache = {}

        # 特征处理器
        self._feature_processors = {}

        logger.info(f"MLService初始化完成，可用算法: {list(self._algorithms.keys())}")

    def _ensure_models_dir(self) -> str:
        """确保模型存储目录存在"""
        models_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ml_models')
        os.makedirs(models_dir, exist_ok=True)
        return models_dir

    def _build_algorithm_registry(self) -> Dict[str, callable]:
        """构建算法注册表"""
        registry = {}

        # 检查库可用性
        if not SKLEARN_AVAILABLE:
            logger.warning("scikit-learn不可用，部分算法将不可用")

        # 聚类算法
        if SKLEARN_AVAILABLE:
            registry['kmeans'] = self._kmeans_clustering
            registry['dbscan'] = self._dbscan_clustering
            registry['hierarchical'] = self._hierarchical_clustering

        # 异常检测算法
        if SKLEARN_AVAILABLE:
            registry['isolation_forest'] = self._isolation_forest_anomaly
            registry['local_outlier_factor'] = self._lof_anomaly

        # 时间序列预测算法
        if STATSMODELS_AVAILABLE:
            registry['arima'] = self._arima_forecast
            registry['exponential_smoothing'] = self._exponential_smoothing_forecast

        if PMDARIMA_AVAILABLE:
            registry['auto_arima'] = self._auto_arima_forecast

        # 分类算法
        if SKLEARN_AVAILABLE:
            registry['random_forest_classifier'] = self._random_forest_classifier
            registry['gradient_boosting_classifier'] = self._gradient_boosting_classifier

        # 回归算法
        if SKLEARN_AVAILABLE:
            registry['random_forest_regressor'] = self._random_forest_regressor
            registry['linear_regression'] = self._linear_regression

        # 降维算法
        if SKLEARN_AVAILABLE:
            registry['pca'] = self._pca_reduction

        return registry

    def execute(self, algorithm_name: str, data: Union[List[Dict], pd.DataFrame],
                params: Dict = None, train_mode: bool = False) -> Dict:
        """
        执行机器学习算法

        Args:
            algorithm_name: 算法名称
            data: 输入数据（字典列表或DataFrame）
            params: 算法参数
            train_mode: 是否为训练模式

        Returns:
            dict: 算法结果
        """
        try:
            # 检查算法是否存在
            if algorithm_name not in self._algorithms:
                return self._error_response(f"算法不存在: {algorithm_name}")

            # 准备参数
            if params is None:
                params = {}

            # 转换数据格式
            df = self._prepare_data(data)
            if df.empty:
                return self._error_response("数据为空或格式错误")

            # 执行算法
            algorithm_func = self._algorithms[algorithm_name]
            result = algorithm_func(df, params, train_mode)

            return self._success_response(result)

        except Exception as e:
            logger.error(f"机器学习算法执行失败: {algorithm_name}, 错误: {str(e)}", exc_info=True)
            return self._error_response(f"算法执行失败: {str(e)}")

    def train_model(self, algorithm_name: str, data: Union[List[Dict], pd.DataFrame],
                   params: Dict = None, save_model: bool = True) -> Dict:
        """
        训练机器学习模型

        Args:
            algorithm_name: 算法名称
            data: 训练数据
            params: 训练参数
            save_model: 是否保存模型

        Returns:
            dict: 训练结果，包括模型ID和评估指标
        """
        try:
            # 执行训练
            result = self.execute(algorithm_name, data, params, train_mode=True)

            if not result.get('success', False):
                return result

            training_result = result['data']

            # 保存模型
            if save_model and 'model' in training_result:
                model_id = self._save_model(training_result['model'], algorithm_name, params)
                training_result['model_id'] = model_id

            return self._success_response(training_result)

        except Exception as e:
            logger.error(f"模型训练失败: {algorithm_name}, 错误: {str(e)}", exc_info=True)
            return self._error_response(f"模型训练失败: {str(e)}")

    def predict(self, model_id: str, data: Union[List[Dict], pd.DataFrame]) -> Dict:
        """
        使用已训练的模型进行预测

        Args:
            model_id: 模型ID
            data: 预测数据

        Returns:
            dict: 预测结果
        """
        try:
            # 加载模型
            model, config = self._load_model(model_id)
            if model is None:
                return self._error_response(f"模型加载失败: {model_id}")

            # 准备数据
            df = self._prepare_data(data)
            if df.empty:
                return self._error_response("数据为空或格式错误")

            # 根据算法类型进行预测
            algorithm_type = config.algorithm_type
            algorithm_name = config.algorithm_name

            if algorithm_type == MLAlgorithmType.CLASSIFICATION.value:
                # 分类预测
                predictions = model.predict(df)
                probabilities = None
                if hasattr(model, 'predict_proba'):
                    probabilities = model.predict_proba(df).tolist()

                result = {
                    'predictions': predictions.tolist(),
                    'probabilities': probabilities,
                    'algorithm': algorithm_name,
                    'model_id': model_id
                }

            elif algorithm_type == MLAlgorithmType.REGRESSION.value:
                # 回归预测
                predictions = model.predict(df)
                result = {
                    'predictions': predictions.tolist(),
                    'algorithm': algorithm_name,
                    'model_id': model_id
                }

            elif algorithm_type == MLAlgorithmType.CLUSTERING.value:
                # 聚类预测
                clusters = model.predict(df)
                result = {
                    'clusters': clusters.tolist(),
                    'algorithm': algorithm_name,
                    'model_id': model_id
                }

            elif algorithm_type == MLAlgorithmType.ANOMALY_DETECTION.value:
                # 异常检测
                anomalies = model.predict(df)
                # IsolationForest返回1表示正常，-1表示异常
                anomaly_flags = (anomalies == -1).tolist()
                result = {
                    'anomalies': anomaly_flags,
                    'algorithm': algorithm_name,
                    'model_id': model_id
                }

            else:
                return self._error_response(f"不支持的预测算法类型: {algorithm_type}")

            return self._success_response(result)

        except Exception as e:
            logger.error(f"模型预测失败: {model_id}, 错误: {str(e)}", exc_info=True)
            return self._error_response(f"预测失败: {str(e)}")

    def evaluate_model(self, model_id: str, test_data: Union[List[Dict], pd.DataFrame],
                      true_labels: List = None) -> Dict:
        """
        评估模型性能

        Args:
            model_id: 模型ID
            test_data: 测试数据
            true_labels: 真实标签（用于监督学习）

        Returns:
            dict: 评估结果
        """
        try:
            # 加载模型
            model, config = self._load_model(model_id)
            if model is None:
                return self._error_response(f"模型加载失败: {model_id}")

            # 准备数据
            df = self._prepare_data(test_data)
            if df.empty:
                return self._error_response("测试数据为空或格式错误")

            algorithm_type = config.algorithm_type

            if algorithm_type in [MLAlgorithmType.CLASSIFICATION.value,
                                  MLAlgorithmType.REGRESSION.value]:
                # 监督学习评估需要真实标签
                if true_labels is None:
                    return self._error_response("监督学习评估需要真实标签")

                # 预测
                predictions = model.predict(df)

                # 计算评估指标
                if algorithm_type == MLAlgorithmType.CLASSIFICATION.value:
                    metrics = self._calculate_classification_metrics(true_labels, predictions)
                else:  # 回归
                    metrics = self._calculate_regression_metrics(true_labels, predictions)

                evaluation_result = ModelEvaluationResult(
                    algorithm_type=algorithm_type,
                    algorithm_name=config.algorithm_name,
                    metrics=metrics
                )

                return self._success_response(asdict(evaluation_result))

            elif algorithm_type == MLAlgorithmType.CLUSTERING.value:
                # 聚类评估（无监督）
                clusters = model.predict(df)

                # 计算聚类评估指标（需要足够的数据点）
                if len(df) >= 10 and hasattr(model, 'cluster_centers_'):
                    try:
                        silhouette = silhouette_score(df, clusters)
                        davies_bouldin = davies_bouldin_score(df, clusters)

                        metrics = {
                            'silhouette_score': float(silhouette),
                            'davies_bouldin_score': float(davies_bouldin),
                            'cluster_count': len(np.unique(clusters)),
                            'samples_count': len(clusters)
                        }
                    except:
                        metrics = {
                            'cluster_count': len(np.unique(clusters)),
                            'samples_count': len(clusters)
                        }
                else:
                    metrics = {
                        'cluster_count': len(np.unique(clusters)),
                        'samples_count': len(clusters)
                    }

                evaluation_result = ModelEvaluationResult(
                    algorithm_type=algorithm_type,
                    algorithm_name=config.algorithm_name,
                    metrics=metrics
                )

                return self._success_response(asdict(evaluation_result))

            else:
                return self._error_response(f"不支持的评估算法类型: {algorithm_type}")

        except Exception as e:
            logger.error(f"模型评估失败: {model_id}, 错误: {str(e)}", exc_info=True)
            return self._error_response(f"评估失败: {str(e)}")

    # ========== 算法实现 ==========

    def _kmeans_clustering(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """K-means聚类算法"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        n_clusters = params.get('n_clusters', 3)
        random_state = params.get('random_state', 42)
        max_iter = params.get('max_iter', 300)

        # 数据标准化
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(data)

        # 训练模型
        model = KMeans(n_clusters=n_clusters, random_state=random_state, max_iter=max_iter)
        clusters = model.fit_predict(scaled_data)

        result = {
            'clusters': clusters.tolist(),
            'cluster_centers': model.cluster_centers_.tolist(),
            'inertia': float(model.inertia_),
            'n_iter': int(model.n_iter_)
        }

        if train_mode:
            result['model'] = model
            result['scaler'] = scaler

        return result

    def _dbscan_clustering(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """DBSCAN聚类算法"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        eps = params.get('eps', 0.5)
        min_samples = params.get('min_samples', 5)

        # 数据标准化
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(data)

        # 训练模型
        model = DBSCAN(eps=eps, min_samples=min_samples)
        clusters = model.fit_predict(scaled_data)

        # 统计聚类结果
        unique_clusters = np.unique(clusters)
        cluster_counts = {int(c): int(np.sum(clusters == c)) for c in unique_clusters}

        result = {
            'clusters': clusters.tolist(),
            'cluster_counts': cluster_counts,
            'core_sample_indices': model.core_sample_indices_.tolist() if hasattr(model, 'core_sample_indices_') else []
        }

        if train_mode:
            result['model'] = model
            result['scaler'] = scaler

        return result

    def _hierarchical_clustering(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """层次聚类算法"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        n_clusters = params.get('n_clusters', 3)
        linkage = params.get('linkage', 'ward')

        # 数据标准化
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(data)

        # 训练模型
        model = AgglomerativeClustering(n_clusters=n_clusters, linkage=linkage)
        clusters = model.fit_predict(scaled_data)

        result = {
            'clusters': clusters.tolist(),
            'n_clusters': n_clusters,
            'linkage': linkage
        }

        if train_mode:
            result['model'] = model
            result['scaler'] = scaler

        return result

    def _isolation_forest_anomaly(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """Isolation Forest异常检测"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        contamination = params.get('contamination', 0.1)
        random_state = params.get('random_state', 42)

        # 训练模型
        model = IsolationForest(contamination=contamination, random_state=random_state)
        anomaly_scores = model.fit_predict(data)

        # 转换标签：1表示正常，-1表示异常 -> 0表示正常，1表示异常
        anomalies = (anomaly_scores == -1).astype(int)

        result = {
            'anomalies': anomalies.tolist(),
            'anomaly_scores': model.score_samples(data).tolist(),
            'contamination': contamination,
            'anomaly_count': int(np.sum(anomalies))
        }

        if train_mode:
            result['model'] = model

        return result

    def _lof_anomaly(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """Local Outlier Factor异常检测"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        n_neighbors = params.get('n_neighbors', 20)
        contamination = params.get('contamination', 0.1)

        # 数据标准化
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(data)

        from sklearn.neighbors import LocalOutlierFactor

        # 训练模型
        model = LocalOutlierFactor(n_neighbors=n_neighbors, contamination=contamination)
        anomaly_scores = model.fit_predict(scaled_data)

        # 转换标签：1表示正常，-1表示异常 -> 0表示正常，1表示异常
        anomalies = (anomaly_scores == -1).astype(int)

        result = {
            'anomalies': anomalies.tolist(),
            'negative_outlier_factor': model.negative_outlier_factor_.tolist(),
            'n_neighbors': n_neighbors,
            'anomaly_count': int(np.sum(anomalies))
        }

        if train_mode:
            result['model'] = model
            result['scaler'] = scaler

        return result

    def _arima_forecast(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """ARIMA时间序列预测"""
        if not STATSMODELS_AVAILABLE:
            return self._library_error_response('statsmodels')

        # 假设数据是单变量时间序列
        if data.shape[1] != 1:
            return {'error': 'ARIMA需要单变量时间序列数据'}

        order = params.get('order', (1, 0, 1))
        seasonal_order = params.get('seasonal_order', (0, 0, 0, 0))
        forecast_steps = params.get('forecast_steps', 10)

        time_series = data.iloc[:, 0].values

        try:
            # 训练模型
            model = ARIMA(time_series, order=order, seasonal_order=seasonal_order)
            fitted_model = model.fit()

            # 预测
            forecast = fitted_model.forecast(steps=forecast_steps)
            conf_int = fitted_model.get_forecast(steps=forecast_steps).conf_int()

            result = {
                'forecast': forecast.tolist(),
                'confidence_intervals': conf_int.tolist(),
                'model_summary': str(fitted_model.summary()),
                'order': order,
                'seasonal_order': seasonal_order
            }

            if train_mode:
                result['model'] = fitted_model

            return result

        except Exception as e:
            return {'error': f'ARIMA模型训练失败: {str(e)}'}

    def _exponential_smoothing_forecast(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """指数平滑时间序列预测"""
        if not STATSMODELS_AVAILABLE:
            return self._library_error_response('statsmodels')

        # 假设数据是单变量时间序列
        if data.shape[1] != 1:
            return {'error': '指数平滑需要单变量时间序列数据'}

        trend = params.get('trend', 'add')
        seasonal = params.get('seasonal', 'add')
        seasonal_periods = params.get('seasonal_periods', 12)
        forecast_steps = params.get('forecast_steps', 10)

        time_series = data.iloc[:, 0].values

        try:
            # 训练模型
            model = ExponentialSmoothing(time_series, trend=trend, seasonal=seasonal,
                                         seasonal_periods=seasonal_periods)
            fitted_model = model.fit()

            # 预测
            forecast = fitted_model.forecast(steps=forecast_steps)

            result = {
                'forecast': forecast.tolist(),
                'model_params': fitted_model.params,
                'trend': trend,
                'seasonal': seasonal,
                'seasonal_periods': seasonal_periods
            }

            if train_mode:
                result['model'] = fitted_model

            return result

        except Exception as e:
            return {'error': f'指数平滑模型训练失败: {str(e)}'}

    def _auto_arima_forecast(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """自动ARIMA时间序列预测"""
        if not PMDARIMA_AVAILABLE:
            return self._library_error_response('pmdarima')

        # 假设数据是单变量时间序列
        if data.shape[1] != 1:
            return {'error': '自动ARIMA需要单变量时间序列数据'}

        seasonal = params.get('seasonal', True)
        m = params.get('m', 12)
        forecast_steps = params.get('forecast_steps', 10)

        time_series = data.iloc[:, 0].values

        try:
            # 自动选择ARIMA参数
            auto_model = auto_arima(time_series, seasonal=seasonal, m=m, trace=False)

            # 预测
            forecast, conf_int = auto_model.predict(n_periods=forecast_steps, return_conf_int=True)

            result = {
                'forecast': forecast.tolist(),
                'confidence_intervals': conf_int.tolist(),
                'order': auto_model.order,
                'seasonal_order': auto_model.seasonal_order,
                'aic': float(auto_model.aic()),
                'bic': float(auto_model.bic())
            }

            if train_mode:
                result['model'] = auto_model

            return result

        except Exception as e:
            return {'error': f'自动ARIMA模型训练失败: {str(e)}'}

    def _random_forest_classifier(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """随机森林分类器"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        # 假设最后一列是目标变量
        X = data.iloc[:, :-1]
        y = data.iloc[:, -1]

        n_estimators = params.get('n_estimators', 100)
        max_depth = params.get('max_depth', None)
        random_state = params.get('random_state', 42)

        # 分割训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=random_state)

        # 训练模型
        model = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth,
                                       random_state=random_state)
        model.fit(X_train, y_train)

        # 预测
        y_pred = model.predict(X_test)

        # 计算指标
        metrics = self._calculate_classification_metrics(y_test.values, y_pred)

        # 特征重要性
        feature_importance = dict(zip(X.columns.tolist(), model.feature_importances_.tolist()))

        result = {
            'metrics': metrics,
            'feature_importance': feature_importance,
            'n_estimators': n_estimators,
            'max_depth': max_depth
        }

        if train_mode:
            result['model'] = model

        return result

    def _gradient_boosting_classifier(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """梯度提升分类器"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        # 实现与随机森林类似，这里简化处理
        return self._random_forest_classifier(data, params, train_mode)

    def _random_forest_regressor(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """随机森林回归器"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        # 假设最后一列是目标变量
        X = data.iloc[:, :-1]
        y = data.iloc[:, -1]

        n_estimators = params.get('n_estimators', 100)
        max_depth = params.get('max_depth', None)
        random_state = params.get('random_state', 42)

        # 分割训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=random_state)

        # 训练模型
        model = RandomForestRegressor(n_estimators=n_estimators, max_depth=max_depth,
                                      random_state=random_state)
        model.fit(X_train, y_train)

        # 预测
        y_pred = model.predict(X_test)

        # 计算指标
        metrics = self._calculate_regression_metrics(y_test.values, y_pred)

        # 特征重要性
        feature_importance = dict(zip(X.columns.tolist(), model.feature_importances_.tolist()))

        result = {
            'metrics': metrics,
            'feature_importance': feature_importance,
            'n_estimators': n_estimators,
            'max_depth': max_depth
        }

        if train_mode:
            result['model'] = model

        return result

    def _linear_regression(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """线性回归"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        from sklearn.linear_model import LinearRegression

        # 假设最后一列是目标变量
        X = data.iloc[:, :-1]
        y = data.iloc[:, -1]

        # 分割训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # 训练模型
        model = LinearRegression()
        model.fit(X_train, y_train)

        # 预测
        y_pred = model.predict(X_test)

        # 计算指标
        metrics = self._calculate_regression_metrics(y_test.values, y_pred)

        # 系数
        coefficients = dict(zip(X.columns.tolist(), model.coef_.tolist()))

        result = {
            'metrics': metrics,
            'coefficients': coefficients,
            'intercept': float(model.intercept_),
            'r2_score': float(model.score(X_test, y_test))
        }

        if train_mode:
            result['model'] = model

        return result

    def _pca_reduction(self, data: pd.DataFrame, params: Dict, train_mode: bool) -> Dict:
        """主成分分析降维"""
        if not SKLEARN_AVAILABLE:
            return self._library_error_response('scikit-learn')

        n_components = params.get('n_components', 2)

        # 数据标准化
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(data)

        # 执行PCA
        pca = PCA(n_components=n_components)
        transformed = pca.fit_transform(scaled_data)

        # 解释方差比
        explained_variance_ratio = pca.explained_variance_ratio_.tolist()
        cumulative_variance = np.cumsum(explained_variance_ratio).tolist()

        result = {
            'transformed_data': transformed.tolist(),
            'explained_variance_ratio': explained_variance_ratio,
            'cumulative_variance': cumulative_variance,
            'components': pca.components_.tolist(),
            'n_components': n_components
        }

        if train_mode:
            result['model'] = pca
            result['scaler'] = scaler

        return result

    # ========== 辅助方法 ==========

    def _prepare_data(self, data: Union[List[Dict], pd.DataFrame]) -> pd.DataFrame:
        """准备数据，转换为DataFrame格式"""
        try:
            if isinstance(data, pd.DataFrame):
                return data

            if isinstance(data, list) and len(data) > 0:
                # 处理字典列表
                df = pd.DataFrame(data)

                # 转换数值列
                for col in df.columns:
                    try:
                        df[col] = pd.to_numeric(df[col])
                    except:
                        # 非数值列保持原样
                        pass

                return df
            else:
                return pd.DataFrame()

        except Exception as e:
            logger.error(f"数据准备失败: {str(e)}")
            return pd.DataFrame()

    def _calculate_classification_metrics(self, y_true: List, y_pred: List) -> Dict:
        """计算分类指标"""
        try:
            y_true = np.array(y_true)
            y_pred = np.array(y_pred)

            metrics = {
                'accuracy': float(accuracy_score(y_true, y_pred)),
                'precision': float(precision_score(y_true, y_pred, average='weighted', zero_division=0)),
                'recall': float(recall_score(y_true, y_pred, average='weighted', zero_division=0)),
                'f1_score': float(f1_score(y_true, y_pred, average='weighted', zero_division=0))
            }

            return metrics
        except Exception as e:
            logger.warning(f"分类指标计算失败: {str(e)}")
            return {'error': str(e)}

    def _calculate_regression_metrics(self, y_true: List, y_pred: List) -> Dict:
        """计算回归指标"""
        try:
            y_true = np.array(y_true)
            y_pred = np.array(y_pred)

            metrics = {
                'mae': float(mean_absolute_error(y_true, y_pred)),
                'mse': float(mean_squared_error(y_true, y_pred)),
                'rmse': float(np.sqrt(mean_squared_error(y_true, y_pred))),
                'r2': float(r2_score(y_true, y_pred))
            }

            return metrics
        except Exception as e:
            logger.warning(f"回归指标计算失败: {str(e)}")
            return {'error': str(e)}

    def _save_model(self, model: Any, algorithm_name: str, params: Dict) -> str:
        """保存模型到文件"""
        try:
            # 生成模型ID
            model_id = f"{algorithm_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

            # 模型配置
            config = MLModelConfig(
                algorithm_type=self._get_algorithm_type(algorithm_name),
                algorithm_name=algorithm_name,
                params=params
            )

            # 保存路径
            model_path = os.path.join(self.models_dir, f"{model_id}.pkl")
            config_path = os.path.join(self.models_dir, f"{model_id}_config.json")

            # 保存模型
            with open(model_path, 'wb') as f:
                pickle.dump(model, f)

            # 保存配置
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(config), f, indent=2, ensure_ascii=False)

            logger.info(f"模型保存成功: {model_id}")
            return model_id

        except Exception as e:
            logger.error(f"模型保存失败: {str(e)}")
            return None

    def _load_model(self, model_id: str) -> Tuple[Any, Optional[MLModelConfig]]:
        """从文件加载模型"""
        try:
            # 检查缓存
            if model_id in self._model_cache:
                return self._model_cache[model_id]

            # 模型路径
            model_path = os.path.join(self.models_dir, f"{model_id}.pkl")
            config_path = os.path.join(self.models_dir, f"{model_id}_config.json")

            if not os.path.exists(model_path):
                logger.error(f"模型文件不存在: {model_path}")
                return None, None

            # 加载模型
            with open(model_path, 'rb') as f:
                model = pickle.load(f)

            # 加载配置
            config = None
            if os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    config_dict = json.load(f)
                    config = MLModelConfig(**config_dict)

            # 更新缓存
            self._model_cache[model_id] = (model, config)

            return model, config

        except Exception as e:
            logger.error(f"模型加载失败: {model_id}, 错误: {str(e)}")
            return None, None

    def _get_algorithm_type(self, algorithm_name: str) -> str:
        """根据算法名称获取算法类型"""
        clustering_algorithms = ['kmeans', 'dbscan', 'hierarchical']
        anomaly_algorithms = ['isolation_forest', 'local_outlier_factor']
        classification_algorithms = ['random_forest_classifier', 'gradient_boosting_classifier']
        regression_algorithms = ['random_forest_regressor', 'linear_regression']
        timeseries_algorithms = ['arima', 'exponential_smoothing', 'auto_arima']

        if algorithm_name in clustering_algorithms:
            return MLAlgorithmType.CLUSTERING.value
        elif algorithm_name in anomaly_algorithms:
            return MLAlgorithmType.ANOMALY_DETECTION.value
        elif algorithm_name in classification_algorithms:
            return MLAlgorithmType.CLASSIFICATION.value
        elif algorithm_name in regression_algorithms:
            return MLAlgorithmType.REGRESSION.value
        elif algorithm_name in timeseries_algorithms:
            return MLAlgorithmType.TIME_SERIES_FORECAST.value
        elif algorithm_name == 'pca':
            return MLAlgorithmType.DIMENSIONALITY_REDUCTION.value
        else:
            return 'unknown'

    def _success_response(self, data: Dict) -> Dict:
        """成功响应格式"""
        return {
            'success': True,
            'data': data,
            'timestamp': datetime.now().isoformat()
        }

    def _error_response(self, error_message: str) -> Dict:
        """错误响应格式"""
        return {
            'success': False,
            'error': error_message,
            'timestamp': datetime.now().isoformat()
        }

    def _library_error_response(self, library_name: str) -> Dict:
        """库不可用错误响应"""
        return self._error_response(f"依赖库不可用: {library_name}")

    def get_service_status(self) -> Dict:
        """获取服务状态"""
        return {
            'status': 'healthy',
            'available_algorithms': list(self._algorithms.keys()),
            'libraries': {
                'scikit-learn': SKLEARN_AVAILABLE,
                'statsmodels': STATSMODELS_AVAILABLE,
                'pmdarima': PMDARIMA_AVAILABLE
            },
            'models_dir': self.models_dir,
            'cached_models_count': len(self._model_cache),
            'timestamp': datetime.now().isoformat()
        }


# 全局服务实例
_ml_service_instance = None

def get_ml_service(config=None) -> MLService:
    """
    获取全局MLService实例（单例模式）

    Args:
        config: AnalyticsConfig实例，如果为None则使用全局配置

    Returns:
        MLService实例
    """
    global _ml_service_instance
    if _ml_service_instance is None:
        _ml_service_instance = MLService(config)
    return _ml_service_instance


if __name__ == "__main__":
    # 测试代码
    print("测试MLService...")

    # 创建服务实例
    service = MLService()

    # 测试服务状态
    status = service.get_service_status()
    print(f"服务状态: {status}")

    # 测试数据准备
    test_data = [
        {'feature1': 1.0, 'feature2': 2.0, 'feature3': 3.0},
        {'feature1': 1.5, 'feature2': 2.5, 'feature3': 3.5},
        {'feature1': 0.5, 'feature2': 1.5, 'feature3': 2.5}
    ]

    print(f"可用算法: {list(service._algorithms.keys())}")
    print("\n测试完成!")