# coding:utf-8
"""
高级健康数据分析引擎
提供统计、预测、模式识别等高级分析功能
扩展基础健康指标计算，为医生提供深度分析工具
"""

__author__ = "ila"

import logging
import math
import statistics
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Union, Any
import numpy as np
import pandas as pd
from collections import defaultdict

# 导入现有健康指标计算器
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics
from .health_report_generator import HealthReportGenerator

# 导入机器学习服务
try:
    from .ml_service import get_ml_service
    ML_SERVICE_AVAILABLE = True
except ImportError as e:
    ML_SERVICE_AVAILABLE = False
    import logging
    logging.getLogger(__name__).warning(f"MLService不可用: {e}")


class HealthDataAnalyzer:
    """高级健康数据分析器"""

    def __init__(self):
        """初始化分析器"""
        self.logger = logging.getLogger(__name__)
        self.metrics_calculator = HealthMetricsCalculator()
        self.report_generator = HealthReportGenerator()

    def analyze_patient_trends_advanced(self, health_data_list: List[Dict],
                                      metrics: List[str] = None) -> Dict:
        """
        高级趋势分析（多指标、多维度）

        Args:
            health_data_list: 健康数据记录列表
            metrics: 要分析的指标列表，默认分析所有可用指标

        Returns:
            dict: 高级趋势分析结果
        """
        if not health_data_list:
            return {"error": "无健康数据"}

        # 默认分析所有重要指标
        if metrics is None:
            metrics = [
                'blood_pressure_systolic', 'blood_pressure_diastolic',
                'blood_sugar', 'weight', 'bmi', 'heart_rate',
                'cholesterol', 'sleep_duration'
            ]

        # 按时间排序数据
        sorted_data = sorted(health_data_list,
                           key=lambda x: x.get('addtime', ''))

        # 提取时间线
        timeline = [data.get('addtime', f'记录{i+1}')
                   for i, data in enumerate(sorted_data)]

        # 分析每个指标
        trend_results = {}
        for metric in metrics:
            values = self._extract_metric_values(sorted_data, metric)
            if values and len(values) >= 2:
                trend_analysis = self._analyze_single_trend(values, timeline)
                trend_results[metric] = trend_analysis

        # 多指标关联分析
        correlations = self._analyze_correlations(trend_results)

        # 健康状态综合评分
        health_score = self._calculate_health_score(trend_results)

        # 趋势预测
        predictions = self._predict_trends(trend_results, forecast_periods=3)

        return {
            "timeline": timeline,
            "trend_analysis": trend_results,
            "correlation_analysis": correlations,
            "health_score": health_score,
            "predictions": predictions,
            "summary": self._generate_trend_summary(trend_results, health_score),
            "recommendations": self._generate_trend_recommendations(trend_results, health_score)
        }

    def _extract_metric_values(self, data_list: List[Dict], metric: str) -> List[float]:
        """从数据列表中提取特定指标的数值"""
        values = []

        for data in data_list:
            if metric == 'blood_pressure_systolic':
                val = data.get('xueyashousuoya')
            elif metric == 'blood_pressure_diastolic':
                val = data.get('xueyashuzhangya')
            elif metric == 'blood_sugar':
                val = data.get('xuetangzhi')
            elif metric == 'weight':
                val = data.get('tizhong')
            elif metric == 'bmi':
                height = data.get('shengao')
                weight = data.get('tizhong')
                if height and weight:
                    try:
                        height_m = float(height) / 100
                        weight_kg = float(weight)
                        val = weight_kg / (height_m * height_m)
                    except:
                        val = None
                else:
                    val = None
            elif metric == 'heart_rate':
                val = data.get('xinlv')
            elif metric == 'cholesterol':
                val = data.get('danguchun')
            elif metric == 'sleep_duration':
                val = data.get('shuimianshizhang')
            else:
                val = None

            if val is not None:
                try:
                    values.append(float(val))
                except (ValueError, TypeError):
                    continue

        return values

    def _analyze_single_trend(self, values: List[float], timeline: List[str]) -> Dict:
        """分析单个指标的趋势"""
        if len(values) < 2:
            return {"error": "数据点不足"}

        # 基础统计
        stats = {
            "count": len(values),
            "mean": statistics.mean(values) if values else 0,
            "median": statistics.median(values) if values else 0,
            "min": min(values) if values else 0,
            "max": max(values) if values else 0,
            "std": statistics.stdev(values) if len(values) > 1 else 0,
            "first": values[0],
            "last": values[-1],
            "change": values[-1] - values[0],
            "change_percent": ((values[-1] - values[0]) / values[0] * 100) if values[0] != 0 else 0
        }

        # 趋势方向
        if stats["change"] > 0:
            direction = "上升"
        elif stats["change"] < 0:
            direction = "下降"
        else:
            direction = "稳定"

        # 趋势强度（简单线性回归斜率）
        try:
            x = list(range(len(values)))
            slope = self._linear_regression_slope(x, values)
            trend_strength = "强" if abs(slope) > 0.5 else "中" if abs(slope) > 0.2 else "弱"
        except:
            slope = 0
            trend_strength = "未知"

        # 波动性分析
        volatility = self._calculate_volatility(values)

        # 异常点检测
        anomalies = self._detect_anomalies(values)

        return {
            "values": values,
            "statistics": stats,
            "direction": direction,
            "slope": slope,
            "trend_strength": trend_strength,
            "volatility": volatility,
            "anomalies": anomalies,
            "trend_category": self._categorize_trend(stats, direction, slope)
        }

    def _linear_regression_slope(self, x: List[float], y: List[float]) -> float:
        """计算线性回归斜率"""
        if len(x) != len(y) or len(x) < 2:
            return 0

        n = len(x)
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x_i * y_i for x_i, y_i in zip(x, y))
        sum_x2 = sum(x_i * x_i for x_i in x)

        numerator = n * sum_xy - sum_x * sum_y
        denominator = n * sum_x2 - sum_x * sum_x

        if denominator == 0:
            return 0

        return numerator / denominator

    def _calculate_volatility(self, values: List[float]) -> float:
        """计算波动性（变异系数）"""
        if len(values) < 2:
            return 0

        mean_val = statistics.mean(values)
        if mean_val == 0:
            return 0

        std_val = statistics.stdev(values)
        return (std_val / mean_val) * 100

    def _detect_anomalies(self, values: List[float], threshold: float = 2.0) -> List[int]:
        """检测异常点（基于标准差）"""
        if len(values) < 3:
            return []

        try:
            mean_val = statistics.mean(values)
            std_val = statistics.stdev(values) if len(values) > 1 else 0

            anomalies = []
            for i, val in enumerate(values):
                if std_val > 0 and abs(val - mean_val) > threshold * std_val:
                    anomalies.append(i)

            return anomalies
        except:
            return []

    def _categorize_trend(self, stats: Dict, direction: str, slope: float) -> str:
        """分类趋势类型"""
        change_percent = abs(stats["change_percent"])

        if direction == "稳定" or change_percent < 5:
            return "稳定"
        elif direction == "上升":
            if change_percent > 20:
                return "快速上升"
            elif change_percent > 10:
                return "中度上升"
            else:
                return "缓慢上升"
        else:  # 下降
            if change_percent > 20:
                return "快速下降"
            elif change_percent > 10:
                return "中度下降"
            else:
                return "缓慢下降"

    def _analyze_correlations(self, trend_results: Dict) -> Dict:
        """分析指标间的相关性"""
        if len(trend_results) < 2:
            return {"error": "指标不足，无法进行相关性分析"}

        # 提取指标数据
        metrics_data = {}
        for metric, analysis in trend_results.items():
            if "values" in analysis:
                metrics_data[metric] = analysis["values"]

        # 计算相关系数
        correlations = {}
        metrics_list = list(metrics_data.keys())

        for i in range(len(metrics_list)):
            for j in range(i + 1, len(metrics_list)):
                metric1 = metrics_list[i]
                metric2 = metrics_list[j]

                values1 = metrics_data[metric1]
                values2 = metrics_data[metric2]

                # 对齐数据长度
                min_len = min(len(values1), len(values2))
                if min_len >= 3:
                    aligned1 = values1[:min_len]
                    aligned2 = values2[:min_len]

                    try:
                        correlation = self._calculate_correlation(aligned1, aligned2)

                        # 解释相关性强度
                        abs_corr = abs(correlation)
                        if abs_corr > 0.7:
                            strength = "强"
                        elif abs_corr > 0.4:
                            strength = "中"
                        elif abs_corr > 0.2:
                            strength = "弱"
                        else:
                            strength = "无"

                        correlations[f"{metric1}_{metric2}"] = {
                            "correlation": round(correlation, 3),
                            "strength": strength,
                            "direction": "正相关" if correlation > 0 else "负相关",
                            "data_points": min_len
                        }
                    except:
                        continue

        return correlations

    def _calculate_correlation(self, x: List[float], y: List[float]) -> float:
        """计算皮尔逊相关系数"""
        if len(x) != len(y) or len(x) < 2:
            return 0

        n = len(x)

        # 计算均值
        mean_x = sum(x) / n
        mean_y = sum(y) / n

        # 计算协方差和标准差
        cov = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        std_x = math.sqrt(sum((x[i] - mean_x) ** 2 for i in range(n)))
        std_y = math.sqrt(sum((y[i] - mean_y) ** 2 for i in range(n)))

        if std_x == 0 or std_y == 0:
            return 0

        return cov / (std_x * std_y)

    def _calculate_health_score(self, trend_results: Dict) -> Dict:
        """计算综合健康评分"""
        if not trend_results:
            return {"score": 0, "level": "未知"}

        scores = []
        weights = {
            'blood_pressure_systolic': 0.2,
            'blood_pressure_diastolic': 0.2,
            'blood_sugar': 0.2,
            'bmi': 0.15,
            'heart_rate': 0.1,
            'cholesterol': 0.1,
            'sleep_duration': 0.05
        }

        for metric, analysis in trend_results.items():
            if metric in weights:
                # 根据趋势方向和质量评分
                metric_score = self._calculate_metric_score(analysis)
                weighted_score = metric_score * weights[metric]
                scores.append(weighted_score)

        if not scores:
            return {"score": 0, "level": "未知"}

        total_score = sum(scores) / sum(weights[m] for m in trend_results.keys() if m in weights)
        total_score = max(0, min(100, total_score * 100))  # 转换为0-100分

        # 健康等级
        if total_score >= 80:
            level = "优秀"
        elif total_score >= 60:
            level = "良好"
        elif total_score >= 40:
            level = "一般"
        else:
            level = "较差"

        return {
            "score": round(total_score, 1),
            "level": level,
            "components": {metric: round(s, 1) for metric, s in zip(trend_results.keys(), scores)}
        }

    def _calculate_metric_score(self, analysis: Dict) -> float:
        """计算单个指标评分（0-1）"""
        if "error" in analysis:
            return 0.5  # 中性评分

        stats = analysis.get("statistics", {})
        direction = analysis.get("direction", "")
        volatility = analysis.get("volatility", 0)

        # 基础分
        base_score = 0.7

        # 趋势方向调整（改善为加分，恶化为减分）
        if direction == "下降":
            # 对于血压、血糖、体重等，下降是好的
            base_score += 0.1
        elif direction == "上升":
            base_score -= 0.1

        # 波动性调整（波动越小越好）
        if volatility < 10:
            base_score += 0.1
        elif volatility > 30:
            base_score -= 0.1

        # 异常点调整
        anomalies = analysis.get("anomalies", [])
        if anomalies:
            base_score -= len(anomalies) * 0.05

        return max(0, min(1, base_score))

    def _predict_trends(self, trend_results: Dict, forecast_periods: int = 3) -> Dict:
        """预测未来趋势（简单线性外推）"""
        predictions = {}

        for metric, analysis in trend_results.items():
            values = analysis.get("values", [])
            if len(values) >= 3:
                try:
                    # 简单线性回归预测
                    x = list(range(len(values)))
                    slope = analysis.get("slope", 0)

                    # 预测未来值
                    future_values = []
                    for i in range(1, forecast_periods + 1):
                        future_x = len(values) + i - 1
                        predicted = values[-1] + slope * i
                        future_values.append(round(predicted, 2))

                    predictions[metric] = {
                        "future_values": future_values,
                        "predicted_direction": "上升" if slope > 0 else "下降" if slope < 0 else "稳定",
                        "confidence": "高" if len(values) >= 5 else "中",
                        "method": "线性外推"
                    }
                except:
                    predictions[metric] = {"error": "预测失败"}

        return predictions

    def _generate_trend_summary(self, trend_results: Dict, health_score: Dict) -> str:
        """生成趋势分析摘要"""
        if not trend_results:
            return "无足够数据进行趋势分析"

        # 主要趋势
        main_trends = []
        for metric, analysis in trend_results.items():
            direction = analysis.get("direction", "")
            strength = analysis.get("trend_strength", "")
            category = analysis.get("trend_category", "")

            if direction != "稳定":
                main_trends.append(f"{metric}{direction}({strength})")

        # 健康评分
        score = health_score.get("score", 0)
        level = health_score.get("level", "")

        if main_trends:
            trend_text = f"主要趋势：{'、'.join(main_trends[:3])}。"
        else:
            trend_text = "各指标趋势稳定。"

        return f"{trend_text}综合健康评分：{score}分({level})。"

    def _generate_trend_recommendations(self, trend_results: Dict, health_score: Dict) -> List[Dict]:
        """生成趋势分析建议"""
        recommendations = []

        # 低分指标建议
        health_components = health_score.get("components", {})
        low_score_metrics = [m for m, s in health_components.items() if s < 40]

        for metric in low_score_metrics:
            if metric in trend_results:
                analysis = trend_results[metric]
                direction = analysis.get("direction", "")

                if direction == "上升" and metric in ['blood_pressure_systolic', 'blood_pressure_diastolic', 'blood_sugar', 'bmi']:
                    recommendations.append({
                        "category": f"{metric}管理",
                        "priority": "高",
                        "content": f"{metric}呈上升趋势，建议加强监控并采取干预措施。",
                        "action": f"制定{metric}控制计划"
                    })

        # 高风险趋势建议
        for metric, analysis in trend_results.items():
            category = analysis.get("trend_category", "")
            if "快速" in category and metric in ['blood_pressure_systolic', 'blood_sugar', 'bmi']:
                recommendations.append({
                    "category": "快速变化监测",
                    "priority": "高",
                    "content": f"{metric}变化迅速，需密切监控。",
                    "action": f"增加{metric}监测频率"
                })

        # 健康评分建议
        score = health_score.get("score", 0)
        if score < 40:
            recommendations.append({
                "category": "综合健康改善",
                "priority": "高",
                "content": "综合健康评分较低，建议进行全面健康评估和干预。",
                "action": "安排全面健康检查"
            })

        return recommendations

    def analyze_patient_clusters(self, patients_data: List[Dict],
                               cluster_count: int = 3) -> Dict:
        """
        患者聚类分析（基于健康特征）

        Args:
            patients_data: 患者数据列表，每个元素包含患者ID和健康指标
            cluster_count: 聚类数量

        Returns:
            dict: 聚类分析结果
        """
        if len(patients_data) < cluster_count:
            return {"error": f"患者数量不足，至少需要{cluster_count}个患者进行聚类"}

        # 提取特征向量
        features = []
        patient_ids = []

        for patient in patients_data:
            patient_id = patient.get('patient_id')
            feature_vector = self._extract_patient_features(patient)

            if feature_vector and patient_id:
                features.append(feature_vector)
                patient_ids.append(patient_id)

        if len(features) < cluster_count:
            return {"error": "有效特征数据不足"}

        # 使用MLService进行聚类分析（如果可用）
        if ML_SERVICE_AVAILABLE:
            try:
                # 准备特征DataFrame
                feature_names = ['shengao', 'tizhong', 'xueyashousuoya', 'xueyashuzhangya',
                               'xuetangzhi', 'xinlv', 'danguchun', 'nianling', 'bmi']

                # 确保特征名称与数据匹配
                actual_feature_names = []
                for i in range(len(feature_names)):
                    if i < len(features[0]):
                        actual_feature_names.append(feature_names[i])

                df = pd.DataFrame(features, columns=actual_feature_names[:len(features[0])])

                # 调用MLService
                ml_service = get_ml_service()
                params = {'n_clusters': cluster_count}
                result = ml_service.execute('kmeans', df, params)

                if result.get('success', False):
                    ml_result = result['data']
                    clusters = ml_result.get('clusters', [])

                    # 转换为与现有代码兼容的格式
                    clusters = [int(c) for c in clusters]

                    # 分析聚类特征
                    cluster_analysis = self._analyze_clusters(clusters, features, patient_ids)

                    # 添加ML服务特定信息
                    if 'cluster_centers' in ml_result:
                        cluster_analysis['ml_specific'] = {
                            'cluster_centers': ml_result['cluster_centers'],
                            'inertia': ml_result.get('inertia'),
                            'algorithm': 'kmeans_sklearn'
                        }

                    return cluster_analysis
                else:
                    # ML服务失败，回退到简单实现
                    self.logger.warning(f"MLService聚类失败: {result.get('error')}, 使用简单实现")
            except Exception as e:
                self.logger.warning(f"MLService聚类异常: {str(e)}, 使用简单实现")

        # 回退到简单聚类（k-means简化版）
        clusters = self._simple_kmeans(features, cluster_count)

        # 分析聚类特征
        cluster_analysis = self._analyze_clusters(clusters, features, patient_ids)

        return cluster_analysis

    def _extract_patient_features(self, patient_data: Dict) -> List[float]:
        """提取患者特征向量"""
        features = []

        # 基础指标
        metrics = ['shengao', 'tizhong', 'xueyashousuoya', 'xueyashuzhangya',
                  'xuetangzhi', 'xinlv', 'danguchun', 'nianling']

        for metric in metrics:
            val = patient_data.get(metric)
            if val:
                try:
                    features.append(float(val))
                except:
                    features.append(0)
            else:
                features.append(0)

        # 计算BMI作为特征
        height = patient_data.get('shengao')
        weight = patient_data.get('tizhong')
        if height and weight:
            try:
                height_m = float(height) / 100
                weight_kg = float(weight)
                bmi = weight_kg / (height_m * height_m)
                features.append(bmi)
            except:
                features.append(0)
        else:
            features.append(0)

        return features

    def _simple_kmeans(self, features: List[List[float]], k: int, max_iterations: int = 100) -> List[int]:
        """简化的k-means聚类"""
        n = len(features)
        d = len(features[0]) if n > 0 else 0

        if n == 0 or d == 0:
            return []

        # 随机初始化质心
        import random
        centroids = random.sample(features, k)

        # 迭代优化
        for iteration in range(max_iterations):
            # 分配簇
            clusters = [[] for _ in range(k)]
            labels = []

            for i, point in enumerate(features):
                distances = [self._euclidean_distance(point, centroid) for centroid in centroids]
                cluster_idx = distances.index(min(distances))
                clusters[cluster_idx].append(point)
                labels.append(cluster_idx)

            # 更新质心
            new_centroids = []
            for cluster in clusters:
                if cluster:
                    # 计算簇内均值
                    cluster_array = np.array(cluster)
                    new_centroid = cluster_array.mean(axis=0).tolist()
                    new_centroids.append(new_centroid)
                else:
                    # 如果簇为空，随机选择一个点
                    new_centroids.append(random.choice(features))

            # 检查收敛
            if self._centroids_converged(centroids, new_centroids):
                break

            centroids = new_centroids

        return labels

    def _euclidean_distance(self, a: List[float], b: List[float]) -> float:
        """计算欧氏距离"""
        if len(a) != len(b):
            return float('inf')

        sum_sq = sum((a_i - b_i) ** 2 for a_i, b_i in zip(a, b))
        return math.sqrt(sum_sq)

    def _centroids_converged(self, old_centroids: List[List[float]],
                           new_centroids: List[List[float]],
                           tolerance: float = 0.001) -> bool:
        """检查质心是否收敛"""
        if len(old_centroids) != len(new_centroids):
            return False

        for old, new in zip(old_centroids, new_centroids):
            if self._euclidean_distance(old, new) > tolerance:
                return False

        return True

    def _analyze_clusters(self, labels: List[int], features: List[List[float]],
                        patient_ids: List[str]) -> Dict:
        """分析聚类结果"""
        if not labels:
            return {"error": "聚类失败"}

        k = max(labels) + 1
        clusters = {}

        for cluster_id in range(k):
            cluster_indices = [i for i, label in enumerate(labels) if label == cluster_id]
            cluster_patients = [patient_ids[i] for i in cluster_indices]
            cluster_features = [features[i] for i in cluster_indices]

            if cluster_features:
                # 计算簇特征统计
                feature_array = np.array(cluster_features)
                mean_features = feature_array.mean(axis=0).tolist()
                std_features = feature_array.std(axis=0).tolist() if len(cluster_features) > 1 else [0] * len(mean_features)

                clusters[cluster_id] = {
                    "patient_count": len(cluster_patients),
                    "patient_ids": cluster_patients,
                    "mean_features": [round(f, 2) for f in mean_features],
                    "std_features": [round(f, 2) for f in std_features],
                    "characteristics": self._describe_cluster_characteristics(mean_features)
                }

        # 聚类间比较
        cluster_comparison = self._compare_clusters(clusters)

        return {
            "clusters": clusters,
            "cluster_comparison": cluster_comparison,
            "summary": self._generate_cluster_summary(clusters)
        }

    def _describe_cluster_characteristics(self, mean_features: List[float]) -> Dict:
        """描述聚类特征"""
        # 特征顺序：[身高, 体重, 收缩压, 舒张压, 血糖, 心率, 胆固醇, 年龄, BMI]
        characteristics = {}

        if len(mean_features) >= 9:
            # BMI特征
            bmi = mean_features[8]
            if bmi < 18.5:
                characteristics["体重状况"] = "偏瘦"
            elif bmi < 24:
                characteristics["体重状况"] = "正常"
            elif bmi < 28:
                characteristics["体重状况"] = "超重"
            else:
                characteristics["体重状况"] = "肥胖"

            # 血压特征
            systolic = mean_features[2]
            diastolic = mean_features[3]
            if systolic >= 140 or diastolic >= 90:
                characteristics["血压状况"] = "高血压"
            elif systolic >= 130 or diastolic >= 85:
                characteristics["血压状况"] = "正常高值"
            else:
                characteristics["血压状况"] = "正常"

            # 血糖特征
            glucose = mean_features[4]
            if glucose >= 7.0:
                characteristics["血糖状况"] = "糖尿病"
            elif glucose >= 6.1:
                characteristics["血糖状况"] = "糖尿病前期"
            else:
                characteristics["血糖状况"] = "正常"

        return characteristics

    def _compare_clusters(self, clusters: Dict) -> Dict:
        """比较不同聚类"""
        comparison = {}

        cluster_ids = list(clusters.keys())
        if len(cluster_ids) < 2:
            return {"error": "聚类数量不足，无法比较"}

        for i in range(len(cluster_ids)):
            for j in range(i + 1, len(cluster_ids)):
                c1 = cluster_ids[i]
                c2 = cluster_ids[j]

                cluster1 = clusters[c1]
                cluster2 = clusters[c2]

                # 比较主要特征
                differences = []
                if "characteristics" in cluster1 and "characteristics" in cluster2:
                    chars1 = cluster1["characteristics"]
                    chars2 = cluster2["characteristics"]

                    for key in chars1:
                        if key in chars2 and chars1[key] != chars2[key]:
                            differences.append(f"{key}: {chars1[key]} vs {chars2[key]}")

                comparison[f"cluster_{c1}_vs_{c2}"] = {
                    "differences": differences,
                    "patient_count_diff": abs(cluster1["patient_count"] - cluster2["patient_count"])
                }

        return comparison

    def _generate_cluster_summary(self, clusters: Dict) -> str:
        """生成聚类分析摘要"""
        if not clusters:
            return "聚类分析失败"

        cluster_descriptions = []
        for cluster_id, cluster_info in clusters.items():
            chars = cluster_info.get("characteristics", {})
            if chars:
                main_char = next(iter(chars.items())) if chars else ("", "")
                cluster_descriptions.append(f"聚类{cluster_id}({cluster_info['patient_count']}人): {main_char[0]}{main_char[1]}")

        if cluster_descriptions:
            return f"共发现{len(clusters)}个患者群体：{'；'.join(cluster_descriptions)}"
        else:
            return f"共发现{len(clusters)}个患者群体"

    def predict_health_risks(self, patient_data: Dict, historical_data: List[Dict] = None) -> Dict:
        """
        预测健康风险（基于当前数据和历史趋势）

        Args:
            patient_data: 当前患者数据
            historical_data: 历史数据（可选）

        Returns:
            dict: 风险预测结果
        """
        # 计算当前健康指标
        current_metrics = calculate_patient_health_metrics(patient_data)

        # 分析历史趋势
        trend_analysis = {}
        if historical_data and len(historical_data) >= 2:
            trend_analysis = self.analyze_patient_trends_advanced(historical_data)

        # 风险评估
        risk_assessment = self._assess_health_risks_advanced(current_metrics, trend_analysis)

        # 风险预测
        risk_prediction = self._predict_future_risks(current_metrics, trend_analysis)

        return {
            "current_risk_assessment": risk_assessment,
            "future_risk_prediction": risk_prediction,
            "prevention_recommendations": self._generate_risk_prevention_recommendations(risk_assessment, risk_prediction)
        }

    def _assess_health_risks_advanced(self, current_metrics: Dict, trend_analysis: Dict) -> Dict:
        """高级健康风险评估"""
        risks = []
        risk_level = "低危"

        # 从当前指标提取风险
        calc_metrics = current_metrics.get("calculated_metrics", {})

        # BMI风险
        bmi_info = calc_metrics.get("bmi", {})
        if isinstance(bmi_info, dict):
            bmi = bmi_info.get("bmi", 0)
            category = bmi_info.get("category_cn", "")

            if category in ["超重", "肥胖"]:
                risk_score = 3 if category == "肥胖" else 2
                risks.append({
                    "type": "体重异常",
                    "current_level": category,
                    "risk_score": risk_score,
                    "description": f"BMI {bmi} ({category})"
                })

        # 血压风险
        bp_info = calc_metrics.get("blood_pressure", {})
        if isinstance(bp_info, dict) and bp_info.get("is_hypertensive"):
            level = bp_info.get("level", 0)
            risk_map = {3: 2, 4: 3, 5: 4}
            risks.append({
                "type": "高血压",
                "current_level": bp_info.get("category_cn", ""),
                "risk_score": risk_map.get(level, 2),
                "description": f"血压 {bp_info.get('systolic')}/{bp_info.get('diastolic')} ({bp_info.get('category_cn')})"
            })

        # 血糖风险
        bs_info = calc_metrics.get("blood_sugar", {})
        if isinstance(bs_info, dict):
            if bs_info.get("is_diabetic"):
                risks.append({
                    "type": "糖尿病",
                    "current_level": "糖尿病",
                    "risk_score": 4,
                    "description": f"空腹血糖 {bs_info.get('glucose')} mmol/L ({bs_info.get('category_cn')})"
                })
            elif bs_info.get("category_cn") == "糖尿病前期":
                risks.append({
                    "type": "糖尿病前期",
                    "current_level": "糖尿病前期",
                    "risk_score": 2,
                    "description": f"空腹血糖 {bs_info.get('glucose')} mmol/L ({bs_info.get('category_cn')})"
                })

        # 趋势风险
        if "trend_analysis" in trend_analysis:
            trend_results = trend_analysis["trend_analysis"]
            for metric, analysis in trend_results.items():
                direction = analysis.get("direction", "")
                category = analysis.get("trend_category", "")

                if direction == "上升" and "快速" in category:
                    risks.append({
                        "type": f"{metric}快速上升",
                        "current_level": "趋势风险",
                        "risk_score": 2,
                        "description": f"{metric}呈快速上升趋势"
                    })

        # 总体风险等级
        if risks:
            max_risk_score = max([r["risk_score"] for r in risks])
            if max_risk_score >= 4:
                risk_level = "极高危"
            elif max_risk_score >= 3:
                risk_level = "高危"
            elif max_risk_score >= 2:
                risk_level = "中危"
            else:
                risk_level = "低危"

        return {
            "risks": risks,
            "risk_level": risk_level,
            "risk_score_sum": sum(r["risk_score"] for r in risks),
            "risk_count": len(risks)
        }

    def _predict_future_risks(self, current_metrics: Dict, trend_analysis: Dict) -> Dict:
        """预测未来风险"""
        predictions = []

        # 基于当前状态预测
        calc_metrics = current_metrics.get("calculated_metrics", {})

        # BMI预测
        bmi_info = calc_metrics.get("bmi", {})
        if isinstance(bmi_info, dict):
            bmi = bmi_info.get("bmi", 0)
            category = bmi_info.get("category_cn", "")

            if category == "糖尿病前期":
                predictions.append({
                    "risk_type": "进展为糖尿病",
                    "timeframe": "1-3年",
                    "probability": "中等",
                    "factors": ["当前血糖偏高", "缺乏干预"]
                })

        # 趋势预测
        if "predictions" in trend_analysis:
            trend_preds = trend_analysis["predictions"]
            for metric, pred in trend_preds.items():
                direction = pred.get("predicted_direction", "")

                if direction == "上升" and metric in ['blood_pressure_systolic', 'blood_sugar', 'bmi']:
                    predictions.append({
                        "risk_type": f"{metric}继续升高",
                        "timeframe": "6-12个月",
                        "probability": "高" if pred.get("confidence") == "高" else "中",
                        "factors": ["当前上升趋势", "无干预措施"]
                    })

        return {
            "predictions": predictions,
            "time_horizon": "短期(6个月) 中期(1-2年) 长期(3-5年)",
            "confidence": "中" if predictions else "低"
        }

    def _generate_risk_prevention_recommendations(self, risk_assessment: Dict,
                                                risk_prediction: Dict) -> List[Dict]:
        """生成风险预防建议"""
        recommendations = []

        # 当前风险建议
        risks = risk_assessment.get("risks", [])
        for risk in risks:
            risk_type = risk["type"]
            risk_score = risk["risk_score"]

            if risk_score >= 3:
                recommendations.append({
                    "category": f"{risk_type}管理",
                    "priority": "高",
                    "content": f"{risk_type}风险较高，建议立即干预。",
                    "actions": ["就医咨询", "制定管理计划", "定期监测"]
                })
            elif risk_score >= 2:
                recommendations.append({
                    "category": f"{risk_type}控制",
                    "priority": "中",
                    "content": f"{risk_type}需关注，建议采取措施控制。",
                    "actions": ["生活方式调整", "定期检查", "健康监测"]
                })

        # 未来风险预防建议
        future_preds = risk_prediction.get("predictions", [])
        for pred in future_preds:
            if pred["probability"] in ["高", "中等"]:
                recommendations.append({
                    "category": "风险预防",
                    "priority": "中",
                    "content": f"预测{pred['risk_type']}风险({pred['probability']}概率)，建议提前预防。",
                    "actions": ["风险评估", "预防性干预", "定期复查"]
                })

        return recommendations


# 快速使用的函数
def analyze_health_trends_advanced(health_data_list: List[Dict],
                                 metrics: List[str] = None) -> Dict:
    """快速进行高级趋势分析"""
    analyzer = HealthDataAnalyzer()
    return analyzer.analyze_patient_trends_advanced(health_data_list, metrics)


def cluster_patients_by_health(patients_data: List[Dict],
                             cluster_count: int = 3) -> Dict:
    """快速进行患者聚类分析"""
    analyzer = HealthDataAnalyzer()
    return analyzer.analyze_patient_clusters(patients_data, cluster_count)


def predict_patient_health_risks(patient_data: Dict,
                               historical_data: List[Dict] = None) -> Dict:
    """快速预测患者健康风险"""
    analyzer = HealthDataAnalyzer()
    return analyzer.predict_health_risks(patient_data, historical_data)


if __name__ == "__main__":
    # 测试代码
    print("测试高级健康数据分析引擎...")

    # 测试数据
    test_health_data = [
        {
            "shengao": "175",
            "tizhong": "80",
            "xueyashousuoya": "130",
            "xueyashuzhangya": "80",
            "xuetangzhi": "6.2",
            "xinlv": "75",
            "danguchun": "180",
            "shuimianshizhang": "7.5",
            "addtime": "2024-01-01 09:00:00"
        },
        {
            "shengao": "175",
            "tizhong": "82",
            "xueyashousuoya": "135",
            "xueyashuzhangya": "85",
            "xuetangzhi": "6.5",
            "xinlv": "78",
            "danguchun": "185",
            "shuimianshizhang": "7.0",
            "addtime": "2024-02-01 09:00:00"
        },
        {
            "shengao": "175",
            "tizhong": "84",
            "xueyashousuoya": "140",
            "xueyashuzhangya": "90",
            "xuetangzhi": "6.8",
            "xinlv": "80",
            "danguchun": "190",
            "shuimianshizhang": "6.5",
            "addtime": "2024-03-01 09:00:00"
        }
    ]

    # 测试趋势分析
    analyzer = HealthDataAnalyzer()
    trend_results = analyzer.analyze_patient_trends_advanced(test_health_data)

    print("趋势分析结果:")
    print(f"健康评分: {trend_results.get('health_score', {}).get('score', 'N/A')}")
    print(f"分析摘要: {trend_results.get('summary', 'N/A')}")

    # 测试聚类分析
    test_patients = [
        {
            "patient_id": "001",
            "shengao": "175",
            "tizhong": "80",
            "xueyashousuoya": "130",
            "xueyashuzhangya": "80",
            "xuetangzhi": "6.2",
            "xinlv": "75",
            "danguchun": "180",
            "nianling": "45"
        },
        {
            "patient_id": "002",
            "shengao": "180",
            "tizhong": "90",
            "xueyashousuoya": "145",
            "xueyashuzhangya": "95",
            "xuetangzhi": "7.5",
            "xinlv": "85",
            "danguchun": "220",
            "nianling": "55"
        },
        {
            "patient_id": "003",
            "shengao": "170",
            "tizhong": "65",
            "xueyashousuoya": "120",
            "xueyashuzhangya": "75",
            "xuetangzhi": "5.8",
            "xinlv": "70",
            "danguchun": "160",
            "nianling": "35"
        }
    ]

    cluster_results = analyzer.analyze_patient_clusters(test_patients, 2)
    print(f"\n聚类分析结果:")
    print(f"聚类摘要: {cluster_results.get('summary', 'N/A')}")

    print("\n测试完成!")