#!/usr/bin/env python
# coding:utf-8
"""
分析服务集成测试

测试内容：
1. 配置管理模块导入和初始化
2. 分析服务类导入和初始化
3. API模块导入
4. 基本功能测试

注意：由于依赖Django环境，某些测试可能需要Django设置。
本测试主要验证模块是否可以正确导入和初始化。
"""

import os
import sys
import logging

# 添加项目路径到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# 设置Django环境（如果需要）
try:
    import django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
    django.setup()
    django_available = True
    print("Django环境已设置")
except Exception as e:
    django_available = False
    print(f"Django环境不可用: {e}")
    print("继续进行基本导入测试...")

def test_config_module():
    """测试配置管理模块"""
    print("\n=== 测试配置管理模块 ===")
    try:
        from main.analytics_config import AnalyticsConfig, get_analytics_config

        # 测试类初始化
        config = AnalyticsConfig()
        print(f"[OK] AnalyticsConfig初始化成功")

        # 测试获取配置
        cache_config = config.get_cache_config()
        print(f"[OK] 获取缓存配置成功: {list(cache_config.keys())}")

        # 测试服务启用检查
        enabled = config.is_service_enabled('trend_analysis')
        print(f"[OK] 服务启用检查成功: trend_analysis = {enabled}")

        # 测试全局配置实例
        global_config = get_analytics_config()
        print(f"[OK] 全局配置实例获取成功")

        return True
    except Exception as e:
        print(f"[FAIL] 配置管理模块测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_service_module():
    """测试分析服务模块"""
    print("\n=== 测试分析服务模块 ===")
    try:
        from main.analytics_service import AnalyticsService, get_analytics_service

        # 获取配置
        from main.analytics_config import get_analytics_config
        config = get_analytics_config()

        # 测试类初始化
        service = AnalyticsService(config)
        print(f"[OK] AnalyticsService初始化成功")

        # 测试服务注册表
        services = service._services
        print(f"[OK] 服务注册表获取成功: {list(services.keys())}")

        # 测试服务状态
        status = service.get_service_status()
        print(f"[OK] 服务状态获取成功: status={status.get('status')}, enabled_services={status.get('enabled_services_count')}")

        # 测试全局服务实例
        global_service = get_analytics_service()
        print(f"[OK] 全局服务实例获取成功")

        # 测试快捷函数导入
        from main.analytics_service import analyze_trends, detect_anomalies
        print(f"[OK] 快捷函数导入成功")

        return True
    except Exception as e:
        print(f"[FAIL] 分析服务模块测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api_module():
    """测试API模块"""
    print("\n=== 测试API模块 ===")
    try:
        from main.analytics_api_v import (
            AnalyticsAPI,
            analytics_status,
            analytics_anomalies,
            analytics_smart_analysis,
            analytics_trends,
            analytics_risks,
            analytics_clusters,
            analytics_statistics,
            analytics_reports,
            analytics_cache,
            health_analytics_anomalies,
            health_analytics_smart_analysis,
        )

        print(f"[OK] API模块导入成功")

        # 测试API类初始化
        if django_available:
            api = AnalyticsAPI()
            print(f"[OK] AnalyticsAPI初始化成功")
        else:
            print(f"⚠ 跳过AnalyticsAPI初始化（需要Django环境）")

        # 统计API函数数量
        api_functions = [
            analytics_status, analytics_anomalies, analytics_smart_analysis,
            analytics_trends, analytics_risks, analytics_clusters,
            analytics_statistics, analytics_reports, analytics_cache,
            health_analytics_anomalies, health_analytics_smart_analysis,
        ]
        print(f"[OK] 共导入{len(api_functions)}个API函数")

        # 测试兼容性函数
        print(f"[OK] 兼容性函数: health_analytics_anomalies, health_analytics_smart_analysis")

        return True
    except Exception as e:
        print(f"[FAIL] API模块测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_url_routes():
    """测试URL路由配置"""
    print("\n=== 测试URL路由配置 ===")
    try:
        # 导入urls模块以检查路由
        from main import urls

        # 检查urlpatterns
        urlpatterns = urls.urlpatterns
        print(f"[OK] URL路由配置导入成功，共{len(urlpatterns)}个路由")

        # 统计分析相关路由
        analytics_routes = []
        for pattern in urlpatterns:
            if hasattr(pattern, 'pattern'):
                pattern_str = str(pattern.pattern)
                if 'analytics' in pattern_str or 'health_analytics' in pattern_str:
                    analytics_routes.append(pattern_str)

        print(f"[OK] 找到{len(analytics_routes)}个分析相关路由:")
        for route in analytics_routes[:10]:  # 显示前10个
            print(f"  - {route}")

        if len(analytics_routes) > 10:
            print(f"  ... 还有{len(analytics_routes) - 10}个路由未显示")

        return True
    except Exception as e:
        print(f"[FAIL] URL路由配置测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_module_dependencies():
    """测试模块依赖关系"""
    print("\n=== 测试模块依赖关系 ===")
    try:
        # 测试analytics_service依赖analytics_config
        from main.analytics_service import AnalyticsService
        from main.analytics_config import get_analytics_config

        config = get_analytics_config()
        service = AnalyticsService(config)

        # 检查配置注入
        assert service.config is not None
        print(f"[OK] analytics_service依赖analytics_config验证成功")

        # 测试analytics_api依赖analytics_service
        from main.analytics_api_v import AnalyticsAPI

        if django_available:
            api = AnalyticsAPI()
            assert api.service is not None
            assert api.config is not None
            print(f"[OK] analytics_api依赖analytics_service验证成功")
        else:
            print(f"⚠ 跳过analytics_api依赖测试（需要Django环境）")

        return True
    except Exception as e:
        print(f"[FAIL] 模块依赖关系测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("开始分析服务集成测试...")
    print(f"项目根目录: {project_root}")
    print(f"Django可用: {django_available}")

    test_results = []

    # 运行测试
    test_results.append(("配置管理模块", test_config_module()))
    test_results.append(("分析服务模块", test_service_module()))
    test_results.append(("API模块", test_api_module()))
    test_results.append(("URL路由配置", test_url_routes()))
    test_results.append(("模块依赖关系", test_module_dependencies()))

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
        print("所有测试通过！分析服务集成成功。")
        return 0
    else:
        print("部分测试失败，请检查错误信息。")
        return 1

if __name__ == "__main__":
    sys.exit(main())