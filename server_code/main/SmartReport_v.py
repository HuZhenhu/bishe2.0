#coding:utf-8
__author__ = "ila"
import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse, FileResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count,Sum
from django.db.models import Case, When, IntegerField, F
from django.forms import model_to_dict
from .models import jiankangshuju, jiankangbaogao, yonghu, yisheng
from urllib.parse import unquote
import configparser
from util.codes import *
from util.CustomJSONEncoder import CustomJsonEncoder
from util.auth import Auth
from util.common import Common
import util.message as mes
from django.db import connection
import random
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect
from django.db.models import Q

# 导入智能报告生成器
from .health_report_generator import HealthReportGenerator, generate_health_report
from .health_metrics import HealthMetricsCalculator


def smart_report_generate(request):
    """
    智能生成健康报告
    POST参数:
    - patient_id: 患者ID（用户账号）
    - format: 报告格式（word/pdf/html，默认word）
    - template: 模板名称（可选）
    - include_history: 是否包含历史数据分析（true/false，默认true）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            # 获取请求参数
            req_dict = request.session.get("req_dict", {})

            # 从POST请求中获取参数
            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    # 如果是表单数据
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
            report_format = req_dict.get("format", "word")
            if isinstance(report_format, str):
                report_format = report_format.lower()
            else:
                report_format = "word"
            template_name = req_dict.get("template")
            language = req_dict.get("language", "zh-CN")  # 获取报告语言设置
            include_history = req_dict.get("include_history", "true")
            if isinstance(include_history, bool):
                pass  # already a boolean
            elif isinstance(include_history, str):
                include_history = include_history.lower() == "true"
            else:
                include_history = True

            if not patient_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者基本信息 - 支持数字ID(来自jiankangshuju)和字符串ID(来自yonghu)
            patient_data = None

            # 方法1: 直接从jiankangshuju通过huanzhe查询（支持字符串和数字ID）
            try:
                latest_record = jiankangshuju.objects.filter(huanzhe=patient_id).order_by('-addtime').first()
                if latest_record:
                    patient_data = {
                        'xingming': latest_record.xingming,
                        'xingbie': latest_record.xingbie,
                        'nianling': latest_record.nianling,
                        'shengao': latest_record.shengao,
                        'tizhong': latest_record.tizhong,
                    }
            except Exception as e:
                logging.warning(f"从jiankangshuju通过huanzhe查询患者信息失败: {str(e)}")

            # 方法2: 尝试从yonghu表获取
            if not patient_data:
                try:
                    patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                    patient_data = model_to_dict(patient)
                except yonghu.DoesNotExist:
                    pass

            if not patient_data:
                msg['code'] = crud_error_code
                msg['msg'] = f"未找到患者: {patient_id}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者健康数据
            health_data_list = []
            if include_history:
                try:
                    # 使用huanzhe查询健康数据
                    health_records = jiankangshuju.objects.filter(
                        huanzhe=patient_id
                    ).order_by('addtime')

                    for record in health_records:
                        record_dict = model_to_dict(record)
                        # 转换字段名
                        field_mapping = {
                            'xingming': 'xingming',
                            'xingbie': 'xingbie',
                            'nianling': 'nianling',
                            'shengao': 'shengao',
                            'tizhong': 'tizhong',
                            'xueyashousuoya': 'xueyashousuoya',
                            'xueyashuzhangya': 'xueyashuzhangya',
                            'xuetangzhi': 'xuetangzhi',
                            'addtime': 'addtime',
                        }

                        mapped_data = {}
                        for model_field, data_field in field_mapping.items():
                            if hasattr(record, model_field):
                                value = getattr(record, model_field)
                                if value is not None:
                                    mapped_data[data_field] = str(value) if not isinstance(value, (datetime.datetime, datetime.date)) else value.strftime("%Y-%m-%d %H:%M:%S")

                        if mapped_data:
                            health_data_list.append(mapped_data)

                except Exception as e:
                    logging.warning(f"获取历史健康数据失败: {str(e)}")
                    # 继续使用当前数据

            # 如果健康数据列表为空，使用患者基本信息作为当前数据
            if not health_data_list:
                current_data = {
                    'xingming': patient_data.get('xingming'),
                    'xingbie': patient_data.get('xingbie'),
                    'nianling': patient_data.get('nianling'),
                    'shengao': patient_data.get('shengao'),
                    'tizhong': patient_data.get('tizhong'),
                    'addtime': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                health_data_list.append(current_data)

            # 使用最新的健康数据作为主要分析数据
            latest_data = health_data_list[-1] if health_data_list else {}

            # 生成报告
            generator = HealthReportGenerator()
            result = generator.generate_report(
                patient_data=latest_data,
                health_data_list=health_data_list if len(health_data_list) > 1 else None,
                format=report_format,
                template=template_name,
                language=language
            )

            # 将报告文件复制到 templates/file/ 目录（使用与附件上传相同的存储机制）
            report_path = result.get('report_path', '')
            if report_path and os.path.exists(report_path):
                import shutil
                ext = os.path.splitext(report_path)[1]
                file_name = "{}{}".format(int(float(time.time()) * 1000), ext)
                dest_path = os.path.join(os.getcwd(), "templates/file", file_name)
                shutil.copy2(report_path, dest_path)
                result['download_url'] = "file/" + file_name
            else:
                result['download_url'] = ''

            # 保存报告记录到数据库
            try:
                # 获取当前登录用户（医生）
                tablename = request.session.get("tablename")
                doctor_account = None
                doctor_name = None

                if tablename == 'yisheng':
                    doctor_account = request.session.get("params", {}).get('zhanghao')
                    if doctor_account:
                        try:
                            doctor = yisheng.objects.get(zhanghao=doctor_account)
                            doctor_name = doctor.xingming
                        except:
                            pass

                # 创建报告记录
                report_record = jiankangbaogao(
                    baogaobianhao=result['report_id'],
                    yonghuzhanghao=patient_id,
                    yonghuxingming=patient_data.get('xingming', ''),
                    nianling=patient_data.get('nianling', ''),
                    baogaofujian=result['download_url'],
                    zhanghao=doctor_account or '',
                    fengxiandengji=result['analysis_result'].get('risk_assessment', {}).get('risk_level', ''),
                    jiankangjianyi=_generate_advice_summary(result['analysis_result']),
                    fabushijian=datetime.datetime.now()
                )
                report_record.save()

                result['report_record_id'] = report_record.id

            except Exception as e:
                logging.error(f"保存报告记录失败: {str(e)}")
                # 继续返回报告生成结果

            msg['data'] = result
            msg['msg'] = "报告生成成功"

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"报告生成失败: {str(e)}"
            logging.error(f"智能报告生成错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def _generate_advice_summary(analysis_result):
    """从分析结果生成建议摘要"""
    recommendations = analysis_result.get('recommendations', [])
    if not recommendations:
        return "当前健康状况良好，建议保持健康生活方式。"

    # 提取高优先级建议
    high_priority = [r for r in recommendations if r.get('priority') == '高']
    if high_priority:
        categories = [r.get('category', '') for r in high_priority[:2]]
        return f"重点关注：{'、'.join(categories)}。请遵照具体建议执行。"

    # 提取中优先级建议
    medium_priority = [r for r in recommendations if r.get('priority') == '中']
    if medium_priority:
        categories = [r.get('category', '') for r in medium_priority[:2]]
        return f"建议改善：{'、'.join(categories)}。"

    return "请参考报告中的详细建议。"


def smart_report_analyze(request):
    """
    智能分析患者健康数据（不生成报告）
    POST参数:
    - patient_id: 患者ID
    - timeframe: 时间范围（7d/30d/90d/all，默认all）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
            timeframe = req_dict.get("timeframe", "all")
            language = req_dict.get("language", "zh-CN")  # 获取语言设置

            if not patient_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者基本信息 - 支持数字ID(来自jiankangshuju)和字符串ID(来自yonghu/其他)
            patient_data = None

            # 方法1: 直接从jiankangshuju通过huanzhe查询（支持字符串和数字ID）
            try:
                latest_record = jiankangshuju.objects.filter(huanzhe=patient_id).order_by('-addtime').first()
                if latest_record:
                    patient_data = {
                        'xingming': latest_record.xingming,
                        'xingbie': latest_record.xingbie,
                        'nianling': latest_record.nianling,
                        'shengao': latest_record.shengao,
                        'tizhong': latest_record.tizhong,
                    }
            except Exception as e:
                logging.warning(f"从jiankangshuju通过huanzhe查询患者信息失败: {str(e)}")

            # 方法2: 尝试从yonghu表获取
            if not patient_data:
                try:
                    patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                    patient_data = model_to_dict(patient)
                except yonghu.DoesNotExist:
                    pass

            if not patient_data:
                msg['code'] = crud_error_code
                msg['msg'] = f"未找到患者: {patient_id}"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 根据时间范围获取健康数据 - 使用huanzhe查询
            health_records = jiankangshuju.objects.filter(huanzhe=patient_id)

            # 应用时间筛选
            if timeframe != "all":
                end_date = datetime.datetime.now()
                if timeframe == "7d":
                    start_date = end_date - datetime.timedelta(days=7)
                elif timeframe == "30d":
                    start_date = end_date - datetime.timedelta(days=30)
                elif timeframe == "90d":
                    start_date = end_date - datetime.timedelta(days=90)
                else:
                    start_date = end_date - datetime.timedelta(days=365)  # 默认一年

                health_records = health_records.filter(addtime__gte=start_date)

            health_records = health_records.order_by('addtime')

            # 转换数据格式
            health_data_list = []
            for record in health_records:
                record_dict = model_to_dict(record)
                mapped_data = {}

                field_mapping = {
                    'shengao': 'shengao',
                    'tizhong': 'tizhong',
                    'xueyashousuoya': 'xueyashousuoya',
                    'xueyashuzhangya': 'xueyashuzhangya',
                    'xuetangzhi': 'xuetangzhi',
                    'xuezhi': 'xuezhi',
                    'xuezhi_danyouzhi': 'xuezhi_danyouzhi',
                    'xuezhi_gaomiduzhidanbai': 'xuezhi_gaomiduzhidanbai',
                    'maibo': 'maibo',
                    'tiwen': 'tiwen',
                    'huxi': 'huxi',
                    'addtime': 'addtime',
                    'xinlv': 'xinlv',
                    'danguchun': 'danguchun',
                    'shuimianshizhang': 'shuimianshizhang'
                }

                for model_field, data_field in field_mapping.items():
                    if hasattr(record, model_field):
                        value = getattr(record, model_field)
                        if value is not None:
                            mapped_data[data_field] = str(value) if not isinstance(value, (datetime.datetime, datetime.date)) else value.strftime("%Y-%m-%d %H:%M:%S")

                if mapped_data:
                    health_data_list.append(mapped_data)

            # 使用最新的数据进行分析
            latest_data = health_data_list[-1] if health_data_list else {}

            # 分析数据
            generator = HealthReportGenerator()
            analysis_result = generator.analyze_patient_data(
                patient_data=latest_data,
                health_data_list=health_data_list if len(health_data_list) > 1 else None,
                language=language
            )

            # 添加趋势分析详情
            if health_data_list and len(health_data_list) > 1:
                # 计算各项指标的趋势
                trends = generator._analyze_trends(health_data_list, language)
                analysis_result['detailed_trends'] = trends

                # 添加图表数据
                def safe_float(val, default=0):
                    try:
                        if isinstance(val, str) and '-' in val:
                            parts = val.split('-')
                            return (float(parts[0]) + float(parts[-1])) / 2
                        return float(val)
                    except (ValueError, TypeError):
                        return default

                chart_data = {
                    'timeline': [data.get('addtime', f'记录{i+1}') for i, data in enumerate(health_data_list)],
                    'blood_pressure_systolic': [safe_float(data.get('xueyashousuoya')) for data in health_data_list if data.get('xueyashousuoya')],
                    'blood_pressure_diastolic': [safe_float(data.get('xueyashuzhangya')) for data in health_data_list if data.get('xueyashuzhangya')],
                    'blood_sugar': [safe_float(data.get('xuetangzhi')) for data in health_data_list if data.get('xuetangzhi')],
                    'weight': [safe_float(data.get('tizhong')) for data in health_data_list if data.get('tizhong')],
                    'heart_rate': [safe_float(data.get('xinlv')) for data in health_data_list if data.get('xinlv')],
                    'blood_lipids': [safe_float(data.get('xuezhi')) for data in health_data_list if data.get('xuezhi')],
                    'cholesterol': [safe_float(data.get('danguchun')) for data in health_data_list if data.get('danguchun')],
                    'sleep_duration': [safe_float(data.get('shuimianshizhang')) for data in health_data_list if data.get('shuimianshizhang')],
                }
                analysis_result['chart_data'] = chart_data

            msg['data'] = analysis_result
            msg['msg'] = "数据分析成功"

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"数据分析失败: {str(e)}"
            logging.error(f"智能分析错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def smart_report_download(request):
    """
    下载生成的报告文件
    GET参数:
    - filepath: 报告文件路径（相对路径）
    """
    if request.method in ["GET", "POST"]:
        try:
            req_dict = request.session.get("req_dict", {})
            filepath = req_dict.get("filepath") or req_dict.get("path")

            if not filepath:
                return JsonResponse({"code": crud_error_code, "msg": "缺少文件路径参数"})

            # 确保文件路径安全
            import os
            from django.conf import settings

            # 构建完整路径
            if os.path.isabs(filepath):
                full_path = filepath
            elif filepath.startswith('/reports/'):
                full_path = os.path.join(settings.BASE_DIR, filepath.lstrip('/'))
            elif filepath.startswith('reports/'):
                full_path = os.path.join(settings.BASE_DIR, filepath)
            else:
                # 假设文件在reports目录下
                full_path = os.path.join(settings.BASE_DIR, 'reports', os.path.basename(filepath))

            # 检查文件是否存在
            if not os.path.exists(full_path):
                return JsonResponse({"code": crud_error_code, "msg": "文件不存在"})

            # 确定文件类型
            filename = os.path.basename(full_path)
            ext = os.path.splitext(filename)[1].lower()

            content_type_map = {
                '.pdf': 'application/pdf',
                '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                '.doc': 'application/msword',
                '.html': 'text/html',
                '.txt': 'text/plain',
            }

            content_type = content_type_map.get(ext, 'application/octet-stream')

            # 返回文件
            response = FileResponse(open(full_path, 'rb'), content_type=content_type)
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response

        except Exception as e:
            return JsonResponse({"code": crud_error_code, "msg": f"文件下载失败: {str(e)}"})


def smart_report_templates(request):
    """
    获取可用的报告模板列表
    """
    if request.method in ["GET", "POST"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": []}

        try:
            generator = HealthReportGenerator()
            template_dir = generator.template_dir

            templates = []

            # 检查模板目录
            if os.path.exists(template_dir):
                for filename in os.listdir(template_dir):
                    if filename.endswith('.html'):
                        template_path = os.path.join(template_dir, filename)
                        template_info = {
                            'name': filename,
                            'path': template_path,
                            'size': os.path.getsize(template_path) if os.path.exists(template_path) else 0,
                            'modified': datetime.datetime.fromtimestamp(
                                os.path.getmtime(template_path)
                            ).strftime("%Y-%m-%d %H:%M:%S") if os.path.exists(template_path) else ''
                        }
                        templates.append(template_info)

            # 添加默认模板
            default_templates = [
                {'name': 'default.html', 'description': '默认HTML模板', 'is_default': True},
                {'name': 'professional', 'description': '专业版模板', 'is_builtin': True},
                {'name': 'simple', 'description': '简洁版模板', 'is_builtin': True},
            ]

            msg['data'] = {
                'file_templates': templates,
                'builtin_templates': default_templates
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取模板列表失败: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def smart_report_batch_generate(request):
    """
    批量生成健康报告
    POST参数:
    - patient_ids: 患者ID列表（数组）
    - format: 报告格式
    - template: 模板名称
    """
    if request.method == "POST":
        msg = {"code": normal_code, "msg": mes.normal_code, "data": []}

        try:
            import json as json_module
            post_data = json_module.loads(request.body.decode('utf-8'))

            patient_ids = post_data.get("patient_ids", [])
            report_format = post_data.get("format", "word")
            template_name = post_data.get("template")

            if not patient_ids:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID列表"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            results = []
            generator = HealthReportGenerator()

            for patient_id in patient_ids[:10]:  # 限制一次最多10个
                try:
                    # 获取患者信息 - 直接使用huanzhe查询
                    patient_data = None

                    # 尝试从jiankangshuju获取最新健康数据
                    latest_record = jiankangshuju.objects.filter(huanzhe=patient_id).order_by('-addtime').first()

                    if latest_record:
                        patient_data = {
                            'xingming': latest_record.xingming,
                            'xingbie': latest_record.xingbie,
                            'nianling': latest_record.nianling,
                            'shengao': latest_record.shengao,
                            'tizhong': latest_record.tizhong,
                        }

                    # 如果jiankangshuju没有，尝试从yonghu获取
                    if not patient_data:
                        try:
                            patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                            patient_data = model_to_dict(patient)
                        except yonghu.DoesNotExist:
                            pass

                    if not patient_data:
                        raise Exception(f"未找到患者: {patient_id}")

                    # 生成报告
                    result = generator.generate_report(
                        patient_data=model_to_dict(latest_record) if latest_record else patient_data,
                        format=report_format,
                        template=template_name
                    )

                    result['patient_id'] = patient_id
                    result['patient_name'] = patient_data.get('xingming', '')
                    results.append(result)

                except Exception as e:
                    results.append({
                        'patient_id': patient_id,
                        'error': str(e),
                        'success': False
                    })

            msg['data'] = results
            msg['count'] = len(results)
            msg['success_count'] = len([r for r in results if not r.get('error')])

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"批量生成失败: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def smart_report_statistics(request):
    """
    获取报告生成统计信息
    """
    if request.method in ["GET", "POST"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            # 获取时间范围
            req_dict = request.session.get("req_dict", {})
            timeframe = req_dict.get("timeframe", "30d")

            end_date = datetime.datetime.now()
            if timeframe == "7d":
                start_date = end_date - datetime.timedelta(days=7)
            elif timeframe == "30d":
                start_date = end_date - datetime.timedelta(days=30)
            elif timeframe == "90d":
                start_date = end_date - datetime.timedelta(days=90)
            else:
                start_date = end_date - datetime.timedelta(days=365)

            # 统计报告数量
            total_reports = jiankangbaogao.objects.filter(
                fabushijian__gte=start_date
            ).count()

            # 按风险等级统计
            risk_stats = jiankangbaogao.objects.filter(
                fabushijian__gte=start_date
            ).values('fengxiandengji').annotate(
                count=Count('id')
            ).order_by('-count')

            # 按医生统计
            doctor_stats = jiankangbaogao.objects.filter(
                fabushijian__gte=start_date,
                zhanghao__isnull=False
            ).exclude(zhanghao='').values('zhanghao').annotate(
                count=Count('id')
            ).order_by('-count')[:10]

            # 最近报告
            recent_reports = jiankangbaogao.objects.filter(
                fabushijian__gte=start_date
            ).order_by('-fabushijian')[:10].values(
                'baogaobianhao', 'yonghuxingming', 'fengxiandengji', 'fabushijian'
            )

            msg['data'] = {
                'timeframe': timeframe,
                'total_reports': total_reports,
                'risk_statistics': list(risk_stats),
                'doctor_statistics': list(doctor_stats),
                'recent_reports': list(recent_reports),
                'start_date': start_date.strftime("%Y-%m-%d"),
                'end_date': end_date.strftime("%Y-%m-%d")
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取统计信息失败: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def smart_report_generate_comparison(request):
    """
    生成患者对比分析报告
    POST参数:
    - report_type: 报告类型，固定为"comparison"
    - comparison_data: 对比分析数据（JSON字符串）
    - comparison_mode: 对比模式（cross_patient/cross_time）
    - patient_ids: 患者ID列表（逗号分隔，多患者对比时使用）
    - patient_id: 单个患者ID（单患者多时间段对比时使用）
    - timeframe: 时间范围
    - timeframe1: 时间段1（单患者多时间段对比）
    - timeframe2: 时间段2（单患者多时间段对比）
    - metrics: 对比指标列表（逗号分隔）
    - format: 报告格式（word/pdf，默认word）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            # 获取请求参数
            req_dict = request.session.get("req_dict", {})

            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            report_type = req_dict.get("report_type", "comparison")
            comparison_data_str = req_dict.get("comparison_data")
            comparison_mode = req_dict.get("comparison_mode", "cross_patient")
            patient_ids_str = req_dict.get("patient_ids", "")
            single_patient_id = req_dict.get("patient_id")
            timeframe = req_dict.get("timeframe", "all")
            timeframe1 = req_dict.get("timeframe1", "30d")
            timeframe2 = req_dict.get("timeframe2", "90d")
            metrics_str = req_dict.get("metrics", "blood_pressure,blood_sugar,weight,bmi,heart_rate")
            report_format = req_dict.get("format", "word").lower()

            if not comparison_data_str:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少对比分析数据"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            try:
                comparison_data = json_module.loads(comparison_data_str)
            except:
                msg['code'] = crud_error_code
                msg['msg'] = "对比分析数据格式错误"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者信息
            patient_info_list = []
            if comparison_mode == "cross_patient" and patient_ids_str:
                patient_ids = [pid.strip() for pid in patient_ids_str.split(',')]
                for patient_id in patient_ids:
                    try:
                        patient = yonghu.objects.get(yonghuzhanghao=patient_id)
                        patient_info_list.append({
                            'patient_id': patient_id,
                            'name': patient.xingming,
                            'gender': patient.xingbie,
                            'age': patient.nianling
                        })
                    except yonghu.DoesNotExist:
                        patient_info_list.append({
                            'patient_id': patient_id,
                            'name': '未知患者',
                            'error': '患者不存在'
                        })
            elif comparison_mode == "cross_time" and single_patient_id:
                try:
                    patient = yonghu.objects.get(yonghuzhanghao=single_patient_id)
                    patient_info_list.append({
                        'patient_id': single_patient_id,
                        'name': patient.xingming,
                        'gender': patient.xingbie,
                        'age': patient.nianling
                    })
                except yonghu.DoesNotExist:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"未找到患者: {single_patient_id}"
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 生成报告内容
            generator = HealthReportGenerator()

            # 构建报告数据
            report_data = {
                'report_type': 'comparison',
                'comparison_mode': comparison_mode,
                'timeframe': timeframe,
                'metrics': [m.strip() for m in metrics_str.split(',')],
                'patient_info': patient_info_list,
                'comparison_results': comparison_data,
                'generated_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            # 生成报告文件
            if report_format == 'pdf':
                # 生成PDF报告
                result = generator.generate_pdf_comparison_report(report_data)
            else:
                # 生成Word报告（默认）
                result = generator.generate_word_comparison_report(report_data)

            # 保存报告记录到数据库
            try:
                # 获取当前登录用户（医生）
                tablename = request.session.get("tablename")
                doctor_account = None
                doctor_name = None

                if tablename == 'yisheng':
                    doctor_account = request.session.get("params", {}).get('zhanghao')
                    if doctor_account:
                        try:
                            doctor = yisheng.objects.get(zhanghao=doctor_account)
                            doctor_name = doctor.xingming
                        except:
                            pass

                # 创建报告记录
                report_record = jiankangbaogao(
                    baogaobianhao=result['report_id'],
                    yonghuzhanghao=patient_ids_str if comparison_mode == 'cross_patient' else single_patient_id,
                    yonghuxingming=f"对比分析报告({len(patient_info_list)}人)" if comparison_mode == 'cross_patient' else f"{patient_info_list[0]['name']}时间段对比",
                    nianling='',
                    baogaofujian=result['download_url'],
                    zhanghao=doctor_account or '',
                    fengxiandengji='对比分析',
                    jiankangjianyi='详见对比分析报告',
                    fabushijian=datetime.datetime.now()
                )
                report_record.save()

                result['report_record_id'] = report_record.id

            except Exception as e:
                logging.error(f"保存对比报告记录失败: {str(e)}")
                # 继续返回报告生成结果

            msg['data'] = result
            msg['msg'] = "对比报告生成成功"

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"对比报告生成失败: {str(e)}"
            logging.error(f"对比报告生成错误: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)