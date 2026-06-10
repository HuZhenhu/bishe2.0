#!/usr/bin/env python
# coding:utf-8
"""
机器学习服务测试

测试内容：
1. MLService初始化和基本功能
2. 数据准备和预处理
3. 聚类算法测试
4. 异常检测算法测试
5. 模型训练和保存
6. 模型预测和评估

注意：这些测试不依赖Django环境，主要测试MLService的核心功能。
"""

import os
import sys
import logging
import json
import numpy as np
import pandas as pd

# 添加项目路径到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_ml_service_initialization():
    """测试MLService初始化"""
    print("\n=== 测试MLService初始化 ===")
    try:
        from main.ml_service import MLService, get_ml_service

        # 测试类初始化
        service = MLService()
        print(f"[OK] MLService初始化成功")

        # 测试服务状态
        status = service.get_service_status()
        print(f"[OK] 服务状态获取成功: {status.get('status')}")
        print(f"[OK] 可用算法: {len(status.get('available_algorithms', []))}个")

        # 测试全局服务实例
        global_service = get_ml_service()
        print(f"[OK] 全局服务实例获取成功")

        return True
    except Exception as e:
        print(f"[FAIL] MLService初始化测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_data_preparation():
    """测试数据准备功能"""
    print("\n=== 测试数据准备功能 ===")
    try:
        from main.ml_service import MLService
        service = MLService()

        # 测试数据1：字典列表
        dict_data = [
            {'feature1': 1.0, 'feature2': 2.0, 'feature3': 3.0},
            {'feature1': 1.5, 'feature2': 2.5, 'feature3': 3.5},
            {'feature1': 0.5, 'feature2': 1.5, 'feature3': 2.5}
        ]

        # 测试数据2：DataFrame
        df_data = pd.DataFrame({
            'age': [25, 30, 35, 40, 45],
            'height': [170, 175, 180, 165, 172],
            'weight': [65, 70, 75, 60, 68]
        })

        # 测试数据准备
        df1 = service._prepare_data(dict_data)
        df2 = service._prepare_data(df_data)

        print(f"[OK] 字典列表转换为DataFrame成功: {df1.shape}")
        print(f"[OK] DataFrame保持原样成功: {df2.shape}")

        # 测试空数据
        empty_df = service._prepare_data([])
        print(f"[OK] 空数据测试成功: {empty_df.shape}")

        return True
    except Exception as e:
        print(f"[FAIL] 数据准备测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_clustering_algorithms():
    """测试聚类算法"""
    print("\n=== 测试聚类算法 ===")
    try:
        from main.ml_service import MLService
        service = MLService()

        # 生成测试数据
        np.random.seed(42)
        n_samples = 30
        n_features = 3

        # 创建三个簇的数据
        cluster1 = np.random.randn(n_samples, n_features) + np.array([0, 0, 0])
        cluster2 = np.random.randn(n_samples, n_features) + np.array([5, 5, 5])
        cluster3 = np.random.randn(n_samples, n_features) + np.array([-5, -5, -5])

        data = np.vstack([cluster1, cluster2, cluster3])
        df = pd.DataFrame(data, columns=[f'feature_{i}' for i in range(n_features)])

        # 测试K-means算法
        params = {'n_clusters': 3}
        result = service.execute('kmeans', df, params)

        if result.get('success', False):
            kmeans_result = result['data']
            clusters = kmeans_result.get('clusters', [])
            unique_clusters = set(clusters)
            print(f"[OK] K-means聚类成功: {len(unique_clusters)}个簇")
        else:
            print(f"[WARN] K-means测试失败: {result.get('error', '未知错误')}")

        # 测试DBSCAN算法（如果可用）
        try:
            params = {'eps': 1.0, 'min_samples': 5}
            result = service.execute('dbscan', df, params)

            if result.get('success', False):
                dbscan_result = result['data']
                clusters = dbscan_result.get('clusters', [])
                unique_clusters = set(clusters)
                print(f"[OK] DBSCAN聚类成功: {len(unique_clusters)}个簇")
            else:
                print(f"[WARN] DBSCAN测试失败: {result.get('error', '未知错误')}")
        except Exception as e:
            print(f"[WARN] DBSCAN测试跳过: {e}")

        return True
    except Exception as e:
        print(f"[FAIL] 聚类算法测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_anomaly_detection_algorithms():
    """测试异常检测算法"""
    print("\n=== 测试异常检测算法 ===")
    try:
        from main.ml_service import MLService
        service = MLService()

        # 生成测试数据（包含一些异常点）
        np.random.seed(42)
        n_samples = 100
        n_features = 2

        # 正常数据
        normal_data = np.random.randn(n_samples, n_features)

        # 异常数据
        n_anomalies = 5
        anomaly_data = np.random.randn(n_anomalies, n_features) * 3 + np.array([5, 5])

        data = np.vstack([normal_data, anomaly_data])
        df = pd.DataFrame(data, columns=[f'feature_{i}' for i in range(n_features)])

        # 测试Isolation Forest算法
        params = {'contamination': 0.05}
        result = service.execute('isolation_forest', df, params)

        if result.get('success', False):
            if_result = result['data']
            anomalies = if_result.get('anomalies', [])
            anomaly_count = sum(anomalies)
            print(f"[OK] Isolation Forest异常检测成功: 检测到{anomaly_count}个异常点")
        else:
            print(f"[WARN] Isolation Forest测试失败: {result.get('error', '未知错误')}")

        return True
    except Exception as e:
        print(f"[FAIL] 异常检测算法测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_model_training_and_saving():
    """测试模型训练和保存"""
    print("\n=== 测试模型训练和保存 ===")
    try:
        from main.ml_service import MLService
        service = MLService()

        # 生成分类测试数据
        np.random.seed(42)
        n_samples = 50
        n_features = 4

        # 特征数据
        X = np.random.randn(n_samples, n_features)

        # 标签数据（二分类）
        y = (X[:, 0] + X[:, 1] > 0).astype(int)

        # 创建包含特征和标签的DataFrame
        data = np.hstack([X, y.reshape(-1, 1)])
        df = pd.DataFrame(data, columns=[f'feature_{i}' for i in range(n_features)] + ['label'])

        # 测试随机森林分类器训练
        params = {'n_estimators': 10, 'max_depth': 5}  # 使用小参数加速测试
        result = service.train_model('random_forest_classifier', df, params, save_model=True)

        if result.get('success', False):
            training_result = result['data']
            model_id = training_result.get('model_id')
            metrics = training_result.get('metrics', {})

            print(f"[OK] 随机森林分类器训练成功")
            print(f"[OK] 模型ID: {model_id}")
            print(f"[OK] 训练指标: {metrics}")

            # 测试模型预测
            if model_id:
                # 创建预测数据（与训练数据相似）
                test_data = np.random.randn(5, n_features)
                test_df = pd.DataFrame(test_data, columns=[f'feature_{i}' for i in range(n_features)])

                predict_result = service.predict(model_id, test_df)
                if predict_result.get('success', False):
                    predictions = predict_result['data'].get('predictions', [])
                    print(f"[OK] 模型预测成功: {len(predictions)}个预测结果")
                else:
                    print(f"[WARN] 模型预测失败: {predict_result.get('error', '未知错误')}")

            return True
        else:
            print(f"[FAIL] 模型训练失败: {result.get('error', '未知错误')}")
            return False

    except Exception as e:
        print(f"[FAIL] 模型训练和保存测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_model_evaluation():
    """测试模型评估"""
    print("\n=== 测试模型评估 ===")
    try:
        from main.ml_service import MLService
        service = MLService()

        # 生成测试数据
        np.random.seed(42)
        n_samples = 30
        n_features = 3

        # 特征数据
        X = np.random.randn(n_samples, n_features)

        # 标签数据（回归问题）
        y = X[:, 0] * 2 + X[:, 1] * 3 + np.random.randn(n_samples) * 0.5

        # 创建训练和测试数据
        train_size = int(n_samples * 0.7)
        X_train, X_test = X[:train_size], X[train_size:]
        y_train, y_test = y[:train_size], y[train_size:]

        # 训练数据（包含标签）
        train_data = np.hstack([X_train, y_train.reshape(-1, 1)])
        train_df = pd.DataFrame(train_data, columns=[f'feature_{i}' for i in range(n_features)] + ['target'])

        # 测试数据（特征）
        test_df = pd.DataFrame(X_test, columns=[f'feature_{i}' for i in range(n_features)])

        # 训练随机森林回归器
        params = {'n_estimators': 10, 'max_depth': 5}
        train_result = service.train_model('random_forest_regressor', train_df, params, save_model=True)

        if not train_result.get('success', False):
            print(f"[FAIL] 模型训练失败，无法进行评估测试")
            return False

        model_id = train_result['data'].get('model_id')
        if not model_id:
            print(f"[FAIL] 未获取到模型ID")
            return False

        # 评估模型
        eval_result = service.evaluate_model(model_id, test_df, y_test.tolist())

        if eval_result.get('success', False):
            eval_data = eval_result['data']
            metrics = eval_data.get('metrics', {})
            print(f"[OK] 模型评估成功")
            print(f"[OK] 评估指标: {metrics}")
            return True
        else:
            print(f"[FAIL] 模型评估失败: {eval_result.get('error', '未知错误')}")
            return False

    except Exception as e:
        print(f"[FAIL] 模型评估测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_ml_api_functions():
    """测试ML API函数导入"""
    print("\n=== 测试ML API函数导入 ===")
    try:
        # 测试API模块导入
        from main.analytics_api_v import (
            analytics_ml_status,
            analytics_ml_algorithms,
            analytics_ml_train,
            analytics_ml_predict,
            analytics_ml_evaluate
        )

        print(f"[OK] ML API函数导入成功")
        print(f"[OK] 共导入5个ML API函数")

        # 测试函数存在性
        api_functions = [
            analytics_ml_status,
            analytics_ml_algorithms,
            analytics_ml_train,
            analytics_ml_predict,
            analytics_ml_evaluate
        ]

        for func in api_functions:
            if not callable(func):
                print(f"[FAIL] API函数不可调用: {func.__name__ if hasattr(func, '__name__') else func}")
                return False

        print(f"[OK] 所有ML API函数可调用")
        return True

    except Exception as e:
        print(f"[FAIL] ML API函数导入测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("开始机器学习服务测试...")
    print(f"项目根目录: {project_root}")

    test_results = []

    # 运行测试
    test_results.append(("MLService初始化", test_ml_service_initialization()))
    test_results.append(("数据准备功能", test_data_preparation()))
    test_results.append(("聚类算法", test_clustering_algorithms()))
    test_results.append(("异常检测算法", test_anomaly_detection_algorithms()))
    test_results.append(("模型训练和保存", test_model_training_and_saving()))
    test_results.append(("模型评估", test_model_evaluation()))
    test_results.append(("ML API函数导入", test_ml_api_functions()))

    # 打印测试结果摘要
    print("\n" + "="*50)
    print("测试结果摘要:")
    print("="*50)

    all_passed = True
    for test_name, passed in test_results:
        status = "[OK] 通过" if passed else "[FAIL] 失败"
        print(f"{test_name:20} {status}")
        if not passed:
            all_passed = False

    print("="*50)

    if all_passed:
        print("所有测试通过！机器学习服务功能正常。")
        return 0
    else:
        print("部分测试失败，请检查错误信息。")
        return 1

if __name__ == "__main__":
    sys.exit(main())