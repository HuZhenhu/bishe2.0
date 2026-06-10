#coding:utf-8
__author__ = "ila"
import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse, HttpResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count, Sum, Avg, Max, Min
from django.db.models import Case, When, IntegerField, F, Q
from django.forms import model_to_dict
from .models import system_remind, yonghu, yisheng, users, jiankangshuju, jiankangbaogao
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

# 导入健康分析模块
from .health_analytics import HealthDataAnalyzer
from .health_metrics import HealthMetricsCalculator


def system_remind_page(request):
    '''
    系统提醒分页列表（后台）
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict", {})

        # 当前登录用户信息
        tablename = request.session.get("tablename")
        user_params = request.session.get("params", {})

        # 权限控制：非管理员只能查看自己的提醒
        is_admin = False
        allModels = apps.get_app_config('main').get_models()
        for m in allModels:
            if m.__tablename__ == tablename:
                try:
                    if m.__isAdmin__ == "是":
                        is_admin = True
                except:
                    pass
                break

        if not is_admin and tablename != "users":
            req_dict["userid"] = user_params.get("id")

        q = Q()
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize'] = system_remind.page(system_remind, system_remind, req_dict, request, q)

        # 格式化时间字段
        for item in msg['data']['list']:
            for time_field in ['addtime', 'remind_time', 'expire_time', 'read_time', 'handled_time']:
                if item.get(time_field) and isinstance(item[time_field], str) and len(item[time_field]) > 10:
                    item[time_field] = item[time_field][:19].replace('T', ' ')

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_list(request):
    '''
    前台系统提醒列表
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict", {})

        # 当前登录用户
        tablename = request.session.get("tablename")
        user_params = request.session.get("params", {})

        # 用户只能查看自己的提醒
        if tablename != "users":
            req_dict["userid"] = user_params.get("id")

        # 默认只显示未过期的提醒
        if 'expire_time__gte' not in req_dict:
            req_dict['expire_time__gte'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        q = Q()
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize'] = system_remind.page(system_remind, system_remind, req_dict, request, q)

        # 格式化时间字段
        for item in msg['data']['list']:
            for time_field in ['addtime', 'remind_time', 'expire_time', 'read_time', 'handled_time']:
                if item.get(time_field) and isinstance(item[time_field], str) and len(item[time_field]) > 10:
                    item[time_field] = item[time_field][:19].replace('T', ' ')

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_info(request, id_):
    '''
    获取系统提醒详情
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            obj = system_remind.objects.get(pk=id_)
            data_dict = model_to_dict(obj)
            for field in system_remind._meta.fields:
                if 'DateTimeField' in field.get_internal_type():
                    val = getattr(obj, field.name, None)
                    if val:
                        data_dict[field.name] = str(val)[:19].replace('T', ' ')
            msg['data'] = data_dict

            # 检查权限：用户只能查看自己的提醒
            tablename = request.session.get("tablename")
            user_params = request.session.get("params", {})
            if tablename != "users" and msg['data'].get('userid') != user_params.get('id'):
                msg['code'] = 403
                msg['msg'] = '无权查看此提醒'
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 标记为已读
            if msg['data'].get('status') == 'unread':
                obj.status = 'read'
                obj.read_time = datetime.datetime.now()
                obj.save()
        except:
            pass
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_save(request):
    '''
    创建系统提醒（后台）
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict", {})

        # 设置默认值
        if 'addtime' not in req_dict or not req_dict['addtime']:
            req_dict['addtime'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if 'status' not in req_dict or not req_dict['status']:
            req_dict['status'] = 'unread'

        if 'priority' not in req_dict or not req_dict['priority']:
            req_dict['priority'] = 'medium'

        if 'remind_type' not in req_dict or not req_dict['remind_type']:
            req_dict['remind_type'] = 'system'

        # 创建提醒
        id_or_err = system_remind.createbyreq(system_remind, system_remind, req_dict, "否")
        if isinstance(id_or_err, Exception) or (isinstance(id_or_err, str) and "Exception" in id_or_err):
            msg['code'] = crud_error_code
            msg['msg'] = str(id_or_err)
        else:
            msg['data'] = {"id": id_or_err}

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_update(request):
    '''
    更新系统提醒
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict", {})

        if 'id' not in req_dict:
            msg['code'] = crud_error_code
            msg['msg'] = "缺少提醒ID"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 检查权限
        remind_id = req_dict['id']
        remind_data = system_remind.getbyid(system_remind, system_remind, int(remind_id))
        if not remind_data:
            msg['code'] = crud_error_code
            msg['msg'] = "提醒不存在"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        tablename = request.session.get("tablename")
        user_params = request.session.get("params", {})
        if tablename != "users" and remind_data[0].get('userid') != user_params.get('id'):
            msg['code'] = 403
            msg['msg'] = '无权修改此提醒'
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 如果状态改为已处理，记录处理时间和处理人
        if req_dict.get('status') == 'handled' and remind_data[0].get('status') != 'handled':
            req_dict['handled_time'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            req_dict['handled_by'] = user_params.get('username', '')

        # 如果状态改为已读，记录阅读时间
        if req_dict.get('status') == 'read' and remind_data[0].get('status') == 'unread':
            req_dict['read_time'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        error = system_remind.updatebyparams(system_remind, system_remind, req_dict)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_delete(request):
    '''
    删除系统提醒
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict", {})

        if 'ids' not in req_dict:
            msg['code'] = crud_error_code
            msg['msg'] = "缺少提醒ID列表"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 检查权限（简化：管理员可删除任何提醒，用户只能删除自己的）
        tablename = request.session.get("tablename")
        user_params = request.session.get("params", {})

        if tablename != "users":
            # 用户只能删除自己的提醒
            remind_ids = req_dict.get("ids")
            if isinstance(remind_ids, str):
                remind_ids = [int(id_.strip()) for id_ in remind_ids.split(',')]

            for remind_id in remind_ids:
                remind_data = system_remind.getbyid(system_remind, system_remind, remind_id)
                if remind_data and remind_data[0].get('userid') != user_params.get('id'):
                    msg['code'] = 403
                    msg['msg'] = f'无权删除提醒ID: {remind_id}'
                    return JsonResponse(msg, encoder=CustomJsonEncoder)

        error = system_remind.deletes(system_remind, system_remind, req_dict.get("ids"))
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_generate_health_anomaly(request):
    '''
    生成健康数据异常提醒
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict", {})

        try:
            patient_id = req_dict.get("patient_id") or req_dict.get("yonghuzhanghao")
            if not patient_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少患者ID"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取患者信息
            patient = yonghu.objects.get(yonghuzhanghao=patient_id)
            patient_data = model_to_dict(patient)

            # 获取患者健康数据
            health_records = jiankangshuju.objects.filter(
                huanzhe=patient_id
            ).order_by('-addtime')[:10]  # 最近10条记录

            if not health_records:
                msg['msg'] = "患者暂无健康数据"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            health_data_list = []
            for record in health_records:
                record_dict = model_to_dict(record)
                health_data_list.append(record_dict)

            # 使用健康分析器检测异常
            analyzer = HealthDataAnalyzer()
            metrics_calculator = HealthMetricsCalculator()

            # 计算健康指标
            metrics_result = metrics_calculator.calculate_patient_health_metrics(patient_data, health_data_list)

            # 检测异常
            anomalies = []
            for record in health_data_list:
                anomaly_info = metrics_calculator.detect_anomalies(record, patient_data)
                if anomaly_info['has_anomaly']:
                    anomalies.append({
                        'record': record,
                        'anomaly_info': anomaly_info,
                        'record_time': record.get('addtime', '')
                    })

            # 生成异常提醒
            for anomaly in anomalies:
                record = anomaly['record']
                anomaly_info = anomaly['anomaly_info']

                # 确定异常等级
                severity = 'medium'
                if anomaly_info.get('severe_anomalies'):
                    severity = 'high'
                elif anomaly_info.get('mild_anomalies') and not anomaly_info.get('moderate_anomalies'):
                    severity = 'low'

                # 构建提醒内容
                title = f"健康数据异常提醒 - {patient_data.get('yonghuxingming', '患者')}"
                content = f"患者 {patient_data.get('yonghuxingming', '')} 的健康数据存在异常：\n\n"

                if anomaly_info.get('severe_anomalies'):
                    content += "严重异常：\n"
                    for item in anomaly_info['severe_anomalies']:
                        content += f"- {item}\n"

                if anomaly_info.get('moderate_anomalies'):
                    content += "\n中度异常：\n"
                    for item in anomaly_info['moderate_anomalies']:
                        content += f"- {item}\n"

                if anomaly_info.get('mild_anomalies'):
                    content += "\n轻度异常：\n"
                    for item in anomaly_info['mild_anomalies']:
                        content += f"- {item}\n"

                content += f"\n记录时间：{record.get('addtime', '')}"
                content += f"\n\n建议：请及时关注患者健康状况，必要时进行复查或调整治疗方案。"

                # 创建提醒
                remind_data = {
                    'userid': patient_data.get('id'),
                    'username': patient_data.get('yonghuxingming'),
                    'title': title,
                    'content': content,
                    'remind_type': 'health_anomaly',
                    'source_type': 'health_data',
                    'source_id': record.get('id', ''),
                    'priority': severity,
                    'status': 'unread',
                    'remind_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'expire_time': (datetime.datetime.now() + datetime.timedelta(days=7)).strftime("%Y-%m-%d %H:%M:%S"),
                    'metadata': json.dumps({
                        'patient_id': patient_id,
                        'patient_name': patient_data.get('yonghuxingming'),
                        'anomaly_details': anomaly_info,
                        'record_data': record
                    }, ensure_ascii=False)
                }

                system_remind.createbyreq(system_remind, system_remind, remind_data, "否")

            msg['data'] = {
                'patient': patient_data.get('yonghuxingming'),
                'anomaly_count': len(anomalies),
                'generated_reminders': len(anomalies)
            }

        except yonghu.DoesNotExist:
            msg['code'] = crud_error_code
            msg['msg'] = f"未找到患者: {patient_id}"
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"生成异常提醒时出错: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_generate_report_task(request):
    '''
    生成报告任务提醒
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict", {})

        try:
            doctor_id = req_dict.get("doctor_id") or req_dict.get("zhanghao")
            patient_ids = req_dict.get("patient_ids", "").split(',') if req_dict.get("patient_ids") else []

            if not doctor_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少医生ID"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取医生信息
            doctor = yisheng.objects.get(zhanghao=doctor_id)
            doctor_data = model_to_dict(doctor)

            # 如果没有指定患者，获取医生负责的所有患者
            if not patient_ids:
                # 这里可以根据业务逻辑获取医生负责的患者
                # 暂时使用空列表，实际应根据医生-患者关系获取
                pass

            # 生成报告任务提醒
            title = "待生成健康报告提醒"
            content = f"医生 {doctor_data.get('xingming', '')}，您有以下报告需要生成：\n\n"

            if patient_ids:
                content += f"需要为 {len(patient_ids)} 名患者生成健康报告。\n"
                content += "请及时登录系统生成报告，确保患者能及时获取健康分析结果。"
            else:
                content += "您有新的报告生成任务，请及时处理。"

            # 创建提醒
            remind_data = {
                'userid': doctor_data.get('id'),
                'username': doctor_data.get('xingming'),
                'title': title,
                'content': content,
                'remind_type': 'report_task',
                'source_type': 'report_generation',
                'source_id': '',
                'priority': 'medium',
                'status': 'unread',
                'remind_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'expire_time': (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S"),
                'metadata': json.dumps({
                    'doctor_id': doctor_id,
                    'doctor_name': doctor_data.get('xingming'),
                    'patient_ids': patient_ids,
                    'task_type': 'report_generation'
                }, ensure_ascii=False)
            }

            remind_id = system_remind.createbyreq(system_remind, system_remind, remind_data, "否")

            msg['data'] = {
                'remind_id': remind_id,
                'doctor': doctor_data.get('xingming'),
                'patient_count': len(patient_ids)
            }

        except yisheng.DoesNotExist:
            msg['code'] = crud_error_code
            msg['msg'] = f"未找到医生: {doctor_id}"
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"生成报告任务提醒时出错: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_mark_all_read(request):
    '''
    标记所有未读提醒为已读
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        tablename = request.session.get("tablename")
        user_params = request.session.get("params", {})

        if tablename == "users":
            msg['code'] = crud_error_code
            msg['msg'] = "管理员无需此操作"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        user_id = user_params.get("id")
        if not user_id:
            msg['code'] = crud_error_code
            msg['msg'] = "用户未登录"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        try:
            # 获取用户所有未读提醒
            unread_reminds = system_remind.objects.filter(
                userid=user_id,
                status='unread'
            )

            count = 0
            for remind in unread_reminds:
                remind.status = 'read'
                remind.read_time = datetime.datetime.now()
                remind.save()
                count += 1

            msg['data'] = {
                'marked_count': count,
                'user_id': user_id
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"标记提醒为已读时出错: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_stats(request):
    '''
    获取提醒统计信息
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        tablename = request.session.get("tablename")
        user_params = request.session.get("params", {})

        user_id = user_params.get("id")
        if not user_id and tablename != "users":
            msg['code'] = crud_error_code
            msg['msg'] = "用户未登录"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        try:
            # 构建查询条件
            query_params = {}
            if tablename != "users":
                query_params['userid'] = user_id

            # 获取所有提醒
            all_reminds = system_remind.objects.filter(**query_params)

            # 统计各类提醒数量
            stats = {
                'total': all_reminds.count(),
                'unread': all_reminds.filter(status='unread').count(),
                'read': all_reminds.filter(status='read').count(),
                'handled': all_reminds.filter(status='handled').count(),
                'by_priority': {
                    'high': all_reminds.filter(priority='high').count(),
                    'medium': all_reminds.filter(priority='medium').count(),
                    'low': all_reminds.filter(priority='low').count()
                },
                'by_type': {}
            }

            # 按类型统计
            remind_types = system_remind.objects.filter(**query_params).values('remind_type').annotate(count=Count('remind_type'))
            for item in remind_types:
                stats['by_type'][item['remind_type']] = item['count']

            msg['data'] = stats

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"获取提醒统计时出错: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)

def system_remind_generate_analysis_task(request):
    """
    生成待处理分析任务提醒
    POST/GET参数:
    - doctor_id: 医生ID（可选，不提供则使用当前登录医生）
    - patient_count: 需要分析的患者数量（可选，默认5）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        
        try:
            req_dict = request.session.get("req_dict", {})
            
            # 获取医生ID
            doctor_id = req_dict.get("doctor_id") or req_dict.get("zhanghao")
            if not doctor_id:
                # 尝试从当前会话获取
                tablename = request.session.get("tablename")
                if tablename == "yisheng":
                    doctor_id = request.session.get("params", {}).get("zhanghao")
            
            if not doctor_id:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少医生ID"
                return JsonResponse(msg, encoder=CustomJsonEncoder)
            
            # 获取医生信息
            doctor = yisheng.objects.get(zhanghao=doctor_id)
            doctor_data = model_to_dict(doctor)
            
            # 获取需要分析的患者数量（默认5）
            patient_count = int(req_dict.get("patient_count", 5))
            
            # 这里应该实现业务逻辑：获取需要分析的患者列表
            # 暂时模拟数据
            pending_patients = []
            # 实际应查询需要分析的患者数据
            
            title = "待处理分析任务提醒"
            content = f"医生 {doctor_data.get('xingming', '')}，您有 {patient_count} 名患者的健康数据需要分析。\n\n"
            content += "请及时登录系统进行分析，为患者提供健康建议。"
            
            # 创建提醒
            remind_data = {
                'userid': doctor_data.get('id'),
                'username': doctor_data.get('xingming'),
                'title': title,
                'content': content,
                'remind_type': 'analysis_task',
                'source_type': 'health_analysis',
                'source_id': '',
                'priority': 'medium',
                'status': 'unread',
                'remind_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'expire_time': (datetime.datetime.now() + datetime.timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S"),
                'metadata': json.dumps({
                    'doctor_id': doctor_id,
                    'doctor_name': doctor_data.get('xingming'),
                    'patient_count': patient_count,
                    'task_type': 'health_analysis'
                }, ensure_ascii=False)
            }
            
            remind_id = system_remind.createbyreq(system_remind, system_remind, remind_data, "否")
            
            msg['data'] = {
                'remind_id': remind_id,
                'doctor': doctor_data.get('xingming'),
                'patient_count': patient_count
            }
            
        except yisheng.DoesNotExist:
            msg['code'] = crud_error_code
            msg['msg'] = f"未找到医生: {doctor_id}"
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"生成分析任务提醒时出错: {str(e)}"
        
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def system_remind_generate_daily_summary(request):
    """
    生成每日健康数据异常汇总提醒
    POST/GET参数:
    - doctor_id: 医生ID（可选）
    - date: 日期（YYYY-MM-DD，默认为今天）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        
        try:
            req_dict = request.session.get("req_dict", {})
            
            # 获取医生ID（可选）
            doctor_id = req_dict.get("doctor_id") or req_dict.get("zhanghao")
            
            # 获取日期
            date_str = req_dict.get("date", datetime.datetime.now().strftime("%Y-%m-%d"))
            try:
                target_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
            except:
                target_date = datetime.datetime.now()
            
            # 查询当天的异常数据
            # 这里应该实现实际的异常检测逻辑
            # 暂时模拟数据
            
            anomaly_count = 0
            high_risk_count = 0
            
            # 构建提醒内容
            title = f"每日健康异常汇总 ({date_str})"
            content = f"截止 {date_str}，系统检测到以下健康数据异常：\n\n"
            content += f"- 总异常数: {anomaly_count}\n"
            content += f"- 高风险异常: {high_risk_count}\n\n"
            content += "请及时登录系统查看详细异常信息并处理。"
            
            # 如果指定了医生，为该医生创建提醒
            if doctor_id:
                try:
                    doctor = yisheng.objects.get(zhanghao=doctor_id)
                    doctor_data = model_to_dict(doctor)
                    
                    remind_data = {
                        'userid': doctor_data.get('id'),
                        'username': doctor_data.get('xingming'),
                        'title': title,
                        'content': content,
                        'remind_type': 'daily_summary',
                        'source_type': 'health_monitoring',
                        'source_id': '',
                        'priority': 'medium',
                        'status': 'unread',
                        'remind_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'expire_time': (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"),
                        'metadata': json.dumps({
                            'date': date_str,
                            'anomaly_count': anomaly_count,
                            'high_risk_count': high_risk_count,
                            'doctor_id': doctor_id
                        }, ensure_ascii=False)
                    }
                    
                    remind_id = system_remind.createbyreq(system_remind, system_remind, remind_data, "否")
                    
                    msg['data'] = {
                        'remind_id': remind_id,
                        'doctor': doctor_data.get('xingming'),
                        'date': date_str,
                        'anomaly_count': anomaly_count
                    }
                    
                except yisheng.DoesNotExist:
                    msg['code'] = crud_error_code
                    msg['msg'] = f"未找到医生: {doctor_id}"
            else:
                # 为所有医生创建提醒（实际应用中可能需要遍历所有医生）
                msg['data'] = {
                    'date': date_str,
                    'anomaly_count': anomaly_count,
                    'note': '未指定医生，提醒未创建'
                }
                
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"生成每日汇总提醒时出错: {str(e)}"
        
        return JsonResponse(msg, encoder=CustomJsonEncoder)
