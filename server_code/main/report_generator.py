# coding:utf-8
"""
智能报告生成器
提供患者健康报告生成功能，支持PDF和Word格式输出
"""

__author__ = "ila"

import os
import json
import tempfile
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Union
from io import BytesIO

import pandas as pd
import numpy as np
from django.conf import settings
from django.db.models import Q
from django.template.loader import render_to_string
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, KeepTogether
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from .models import (
    yonghu, yisheng, jiankangshuju, jiankangbaogao,
    gerenjiankangxinxi, suifangjihua, tijianbaogaoshangchuan
)
from .health_metrics import HealthMetricsCalculator


class HealthReportGenerator:
    """健康报告生成器"""

    def __init__(self):
        self.calculator = HealthMetricsCalculator()

        # 注册中文字体（如果有的话）
        try:
            pdfmetrics.registerFont(TTFont('SimSun', 'SimSun.ttf'))
            self.chinese_font = 'SimSun'
        except:
            self.chinese_font = 'Helvetica'

    def get_patient_data(self, patient_id: str, time_range_days: int = 90) -> Dict:
        """
        获取患者完整数据

        Args:
            patient_id: 患者ID（用户账号）
            time_range_days: 数据时间范围（天）

        Returns:
            dict: 患者完整数据
        """
        patient_data = {}

        try:
            # 1. 获取患者基本信息
            patient = yonghu.objects.filter(yonghuzhanghao=patient_id).first()
            if patient:
                patient_data['basic_info'] = {
                    'yonghuzhanghao': patient.yonghuzhanghao,
                    'yonghuxingming': patient.yonghuxingming,
                    'xingbie': patient.xingbie,
                    'nianling': patient.nianling,
                    'shoujihaoma': patient.shoujihaoma,
                    'touxiang': patient.touxiang,
                    'jinjilianxiren': patient.jinjilianxiren,
                }

            # 2. 获取健康数据（最近90天）
            cutoff_date = datetime.now() - timedelta(days=time_range_days)

            # 个人健康信息（实时数据）
            health_records = gerenjiankangxinxi.objects.filter(
                yonghuzhanghao=patient_id,
                addtime__gte=cutoff_date
            ).order_by('-addtime')

            patient_data['health_records'] = []
            for record in health_records[:50]:  # 限制最多50条记录
                patient_data['health_records'].append({
                    'addtime': record.addtime,
                    'xuetang': record.xuetang,
                    'xueya': record.xueya,
                    'tizhong': record.tizhong,
                    'xinlv': record.xinlv,
                    'maibo': record.maibo,
                    'bushu': record.bushu,
                    'shuimianshizhang': record.shuimianshizhang,
                    'xuezhi': record.xuezhi,
                })

            # 3. 获取完整的健康档案数据
            health_profile = jiankangshuju.objects.filter(
                Q(huanzhe=patient_id) | Q(xingming=patient_data.get('basic_info', {}).get('yonghuxingming'))
            ).first()

            if health_profile:
                patient_data['health_profile'] = {
                    'shengao': health_profile.shengao,
                    'tizhong': health_profile.tizhong,
                    'xueyashousuoya': health_profile.xueyashousuoya,
                    'xueyashuzhangya': health_profile.xueyashuzhangya,
                    'xinlv': health_profile.xinlv,
                    'xuetangzhi': health_profile.xuetangzhi,
                    'danguchun': health_profile.danguchun,
                    'jiuzhenkeshi': health_profile.jiuzhenkeshi,
                    'jiuzhenleixing': health_profile.jiuzhenleixing,
                    'jibingleixing': health_profile.jibingleixing,
                    'xiyanshi': health_profile.xiyanshi,
                    'yinjiushi': health_profile.yinjiushi,
                    'yundongpinlv': health_profile.yundongpinlv,
                    'shuimianshizhang': health_profile.shuimianshizhang,
                    'guominshi': health_profile.guominshi,
                    'jiazubingshi': health_profile.jiazubingshi,
                    'yiliaofeiyong': health_profile.yiliaofeiyong,
                    'kangfupingfen': health_profile.kangfupingfen,
                    'addtime': health_profile.addtime,
                }

            # 4. 获取随访计划
            followup_plans = suifangjihua.objects.filter(
                yonghuzhanghao=patient_id
            ).order_by('-fabushijian')

            patient_data['followup_plans'] = []
            for plan in followup_plans[:5]:  # 最近5个随访计划
                patient_data['followup_plans'].append({
                    'suifangneirong': plan.suifangneirong,
                    'jihuapinci': plan.jihuapinci,
                    'suifangmoshi': plan.suifangmoshi,
                    'jihuashijian': plan.jihuashijian,
                    'fabushijian': plan.fabushijian,
                    'zhanghao': plan.zhanghao,
                    'xingming': plan.xingming,
                })

            # 5. 获取体检报告
            physical_exams = tijianbaogaoshangchuan.objects.filter(
                yonghuzhanghao=patient_id
            ).order_by('-tijianshijian')

            patient_data['physical_exams'] = []
            for exam in physical_exams[:3]:  # 最近3个体检报告
                patient_data['physical_exams'].append({
                    'tijianshijian': exam.tijianshijian,
                    'tijianbaogao': exam.tijianbaogao,
                    'tijiantupian': exam.tijiantupian,
                    'shangchuanshijian': exam.shangchuanshijian,
                })

            # 6. 获取历史健康报告
            health_reports = jiankangbaogao.objects.filter(
                yonghuzhanghao=patient_id
            ).order_by('-fabushijian')

            patient_data['health_reports'] = []
            for report in health_reports[:3]:  # 最近3个健康报告
                patient_data['health_reports'].append({
                    'baogaobianhao': report.baogaobianhao,
                    'fengxiandengji': report.fengxiandengji,
                    'jiankangjianyi': report.jiankangjianyi,
                    'fabushijian': report.fabushijian,
                    'zhanghao': report.zhanghao,
                })

            # 7. 计算统计数据
            patient_data['statistics'] = self._calculate_statistics(patient_data)

            # 8. 计算健康指标
            patient_data['health_metrics'] = self._calculate_health_metrics(patient_data)

            # 9. 生成风险评估
            patient_data['risk_assessment'] = self._assess_health_risks(patient_data)

        except Exception as e:
            patient_data['error'] = f"获取患者数据时发生错误: {str(e)}"

        return patient_data

    def _calculate_statistics(self, patient_data: Dict) -> Dict:
        """计算统计数据"""
        statistics = {
            'record_count': 0,
            'data_coverage': {},
            'trends': {},
        }

        try:
            records = patient_data.get('health_records', [])
            statistics['record_count'] = len(records)

            if records:
                # 数据覆盖率
                date_range = (datetime.now() - records[-1]['addtime']).days if records else 0
                if date_range > 0:
                    coverage_rate = min(len(records) / (date_range / 7), 100)  # 每周记录率
                    statistics['data_coverage'] = {
                        'days': date_range,
                        'records': len(records),
                        'rate_per_week': round(coverage_rate, 1),
                        'coverage_level': '优' if coverage_rate >= 0.8 else ('良' if coverage_rate >= 0.5 else '一般'),
                    }

                # 趋势分析
                if len(records) >= 3:
                    # 血糖趋势
                    glucose_values = [float(r.get('xuetang', 0)) for r in records if r.get('xuetang')]
                    if glucose_values:
                        statistics['trends']['glucose'] = {
                            'latest': glucose_values[0],
                            'average': round(np.mean(glucose_values), 1),
                            'std': round(np.std(glucose_values), 1),
                            'trend': '上升' if glucose_values[0] > np.mean(glucose_values) * 1.1 else
                                    ('下降' if glucose_values[0] < np.mean(glucose_values) * 0.9 else '稳定'),
                        }

                    # 血压趋势
                    bp_values = []
                    for r in records:
                        if r.get('xueya'):
                            try:
                                systolic, diastolic = map(float, r['xueya'].split('/'))
                                bp_values.append((systolic, diastolic))
                            except:
                                pass

                    if bp_values:
                        systolic_vals = [v[0] for v in bp_values]
                        diastolic_vals = [v[1] for v in bp_values]

                        statistics['trends']['blood_pressure'] = {
                            'latest': f"{systolic_vals[0]}/{diastolic_vals[0]}",
                            'systolic_avg': round(np.mean(systolic_vals), 1),
                            'diastolic_avg': round(np.mean(diastolic_vals), 1),
                            'systolic_trend': '上升' if systolic_vals[0] > np.mean(systolic_vals) * 1.05 else
                                            ('下降' if systolic_vals[0] < np.mean(systolic_vals) * 0.95 else '稳定'),
                            'diastolic_trend': '上升' if diastolic_vals[0] > np.mean(diastolic_vals) * 1.05 else
                                            ('下降' if diastolic_vals[0] < np.mean(diastolic_vals) * 0.95 else '稳定'),
                        }

        except Exception as e:
            statistics['error'] = f"计算统计数据时发生错误: {str(e)}"

        return statistics

    def _calculate_health_metrics(self, patient_data: Dict) -> Dict:
        """计算健康指标"""
        metrics = {}

        try:
            # 从健康档案获取基础数据
            profile = patient_data.get('health_profile', {})
            basic_info = patient_data.get('basic_info', {})

            # 构建计算数据
            calc_data = {
                'xingming': basic_info.get('yonghuxingming'),
                'xingbie': basic_info.get('xingbie'),
                'nianling': basic_info.get('nianling'),
                'shengao': profile.get('shengao'),
                'tizhong': profile.get('tizhong'),
                'xueyashousuoya': profile.get('xueyashousuoya'),
                'xueyashuzhangya': profile.get('xueyashuzhangya'),
                'xuetangzhi': profile.get('xuetangzhi'),
                'addtime': profile.get('addtime'),
            }

            # 使用健康指标计算器
            metrics = self.calculator.calculate_all_metrics(calc_data)

        except Exception as e:
            metrics['error'] = f"计算健康指标时发生错误: {str(e)}"

        return metrics

    def _assess_health_risks(self, patient_data: Dict) -> Dict:
        """评估健康风险"""
        risk_assessment = {
            'risk_factors': [],
            'risk_level': '低',
            'recommendations': [],
            'urgent_actions': [],
        }

        try:
            metrics = patient_data.get('health_metrics', {}).get('calculated_metrics', {})
            profile = patient_data.get('health_profile', {})
            basic_info = patient_data.get('basic_info', {})

            age = basic_info.get('nianling')
            if age:
                try:
                    age_int = int(age)
                    if age_int >= 60:
                        risk_assessment['risk_factors'].append('高龄')
                except:
                    pass

            # BMI风险
            bmi_info = metrics.get('bmi', {})
            if isinstance(bmi_info, dict) and bmi_info.get('category_cn') in ['超重', '肥胖']:
                risk_assessment['risk_factors'].append('体重异常')
                risk_assessment['recommendations'].append('建议控制体重，调整饮食结构')

            # 血压风险
            bp_info = metrics.get('blood_pressure', {})
            if isinstance(bp_info, dict) and bp_info.get('is_hypertensive'):
                risk_assessment['risk_factors'].append('高血压')
                risk_assessment['recommendations'].append('建议定期监测血压，遵医嘱用药')
                if bp_info.get('level', 0) >= 4:
                    risk_assessment['urgent_actions'].append('血压过高，建议立即就医')

            # 血糖风险
            bs_info = metrics.get('blood_sugar', {})
            if isinstance(bs_info, dict) and bs_info.get('is_diabetic'):
                risk_assessment['risk_factors'].append('高血糖/糖尿病')
                risk_assessment['recommendations'].append('建议控制糖分摄入，定期监测血糖')

            # 生活方式风险
            if profile.get('xiyanshi') == '是':
                risk_assessment['risk_factors'].append('吸烟')
                risk_assessment['recommendations'].append('建议戒烟，减少心血管疾病风险')

            if profile.get('yinjiushi') == '是':
                risk_assessment['risk_factors'].append('饮酒')
                risk_assessment['recommendations'].append('建议限制酒精摄入')

            if profile.get('yundongpinlv') in ['很少运动', '无']:
                risk_assessment['risk_factors'].append('缺乏运动')
                risk_assessment['recommendations'].append('建议每周至少进行150分钟中等强度运动')

            # 家族病史风险
            if profile.get('jiazubingshi'):
                risk_assessment['risk_factors'].append('家族病史')
                risk_assessment['recommendations'].append('有家族病史，建议定期进行相关检查')

            # 确定风险等级
            risk_count = len(risk_assessment['risk_factors'])
            if risk_count >= 3:
                risk_assessment['risk_level'] = '高'
            elif risk_count >= 1:
                risk_assessment['risk_level'] = '中'
            else:
                risk_assessment['risk_level'] = '低'

            # 如果没有具体建议，添加通用建议
            if not risk_assessment['recommendations']:
                risk_assessment['recommendations'] = [
                    '保持健康生活方式，均衡饮食',
                    '定期进行健康检查',
                    '保持适当运动，充足睡眠',
                ]

        except Exception as e:
            risk_assessment['error'] = f"评估健康风险时发生错误: {str(e)}"

        return risk_assessment

    def generate_pdf_report(self, patient_data: Dict, doctor_info: Dict = None) -> BytesIO:
        """
        生成PDF格式的健康报告

        Args:
            patient_data: 患者数据
            doctor_info: 医生信息

        Returns:
            BytesIO: PDF文件流
        """
        buffer = BytesIO()

        try:
            doc = SimpleDocTemplate(
                buffer,
                pagesize=A4,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=72
            )

            # 创建样式
            styles = getSampleStyleSheet()

            # 自定义样式
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
                alignment=1,  # 居中
            )

            heading1_style = ParagraphStyle(
                'CustomHeading1',
                parent=styles['Heading2'],
                fontSize=18,
                spaceBefore=20,
                spaceAfter=10,
            )

            heading2_style = ParagraphStyle(
                'CustomHeading2',
                parent=styles['Heading3'],
                fontSize=14,
                spaceBefore=15,
                spaceAfter=5,
            )

            normal_style = ParagraphStyle(
                'CustomNormal',
                parent=styles['Normal'],
                fontSize=10,
                spaceAfter=12,
            )

            # 构建报告内容
            story = []

            # 1. 报告标题
            story.append(Paragraph("患者健康分析报告", title_style))
            story.append(Spacer(1, 20))

            # 2. 基本信息
            basic_info = patient_data.get('basic_info', {})
            story.append(Paragraph("一、患者基本信息", heading1_style))

            basic_info_text = f"""
            姓名：{basic_info.get('yonghuxingming', '未知')}
            性别：{basic_info.get('xingbie', '未知')}
            年龄：{basic_info.get('nianling', '未知')}岁
            联系电话：{basic_info.get('shoujihaoma', '未知')}
            紧急联系人：{basic_info.get('jinjilianxiren', '未知')}
            报告生成时间：{datetime.now().strftime('%Y年%m月%d日 %H:%M')}
            """
            story.append(Paragraph(basic_info_text, normal_style))
            story.append(Spacer(1, 15))

            # 3. 健康指标摘要
            metrics = patient_data.get('health_metrics', {}).get('summary', {})
            story.append(Paragraph("二、健康指标摘要", heading1_style))

            if metrics.get('health_summary'):
                story.append(Paragraph(metrics['health_summary'], normal_style))

            risk_factors = metrics.get('risk_factors', [])
            if risk_factors:
                story.append(Paragraph(f"风险因素：{', '.join(risk_factors)}", normal_style))

            story.append(Paragraph(f"总体风险等级：{metrics.get('risk_level', '未知')}", normal_style))
            story.append(Spacer(1, 15))

            # 4. 详细健康指标
            story.append(Paragraph("三、详细健康指标分析", heading1_style))

            calculated_metrics = patient_data.get('health_metrics', {}).get('calculated_metrics', {})

            # BMI指标
            bmi_info = calculated_metrics.get('bmi', {})
            if bmi_info and not isinstance(bmi_info, dict):
                story.append(Paragraph("1. 身体质量指数（BMI）", heading2_style))
                story.append(Paragraph(f"BMI值：{bmi_info.get('bmi', '未知')} ({bmi_info.get('category_cn', '未知')})", normal_style))
                if bmi_info.get('ideal_weight_min'):
                    story.append(Paragraph(f"理想体重范围：{bmi_info.get('ideal_weight_min')} - {bmi_info.get('ideal_weight_max')} kg", normal_style))

            # 血压指标
            bp_info = calculated_metrics.get('blood_pressure', {})
            if bp_info and not isinstance(bp_info, dict):
                story.append(Paragraph("2. 血压分析", heading2_style))
                story.append(Paragraph(f"血压值：{bp_info.get('systolic', '未知')}/{bp_info.get('diastolic', '未知')} mmHg ({bp_info.get('category_cn', '未知')})", normal_style))
                if bp_info.get('is_hypertensive'):
                    story.append(Paragraph("⚠️ 高血压风险：建议定期监测血压，遵医嘱用药", normal_style))

            # 血糖指标
            bs_info = calculated_metrics.get('blood_sugar', {})
            if bs_info and not isinstance(bs_info, dict):
                story.append(Paragraph("3. 血糖分析", heading2_style))
                story.append(Paragraph(f"空腹血糖：{bs_info.get('glucose', '未知')} mmol/L ({bs_info.get('category_cn', '未知')})", normal_style))
                if bs_info.get('is_diabetic'):
                    story.append(Paragraph("⚠️ 糖尿病风险：建议控制糖分摄入，定期监测血糖", normal_style))

            story.append(Spacer(1, 15))

            # 5. 风险评估与建议
            risk_assessment = patient_data.get('risk_assessment', {})
            story.append(Paragraph("四、健康风险评估与建议", heading1_style))

            story.append(Paragraph(f"综合风险等级：{risk_assessment.get('risk_level', '低')}", heading2_style))

            risk_factors = risk_assessment.get('risk_factors', [])
            if risk_factors:
                story.append(Paragraph("主要风险因素：", normal_style))
                for factor in risk_factors:
                    story.append(Paragraph(f"• {factor}", normal_style))

            recommendations = risk_assessment.get('recommendations', [])
            if recommendations:
                story.append(Paragraph("健康建议：", normal_style))
                for rec in recommendations:
                    story.append(Paragraph(f"• {rec}", normal_style))

            urgent_actions = risk_assessment.get('urgent_actions', [])
            if urgent_actions:
                story.append(Paragraph("⚠️ 紧急行动建议：", normal_style))
                for action in urgent_actions:
                    story.append(Paragraph(f"• {action}", normal_style))

            story.append(Spacer(1, 15))

            # 6. 统计数据
            statistics = patient_data.get('statistics', {})
            story.append(Paragraph("五、数据统计与分析", heading1_style))

            story.append(Paragraph(f"数据记录数量：{statistics.get('record_count', 0)} 条", normal_style))

            coverage = statistics.get('data_coverage', {})
            if coverage:
                story.append(Paragraph(f"数据覆盖情况：{coverage.get('coverage_level', '未知')}（{coverage.get('rate_per_week', 0)} 条/周）", normal_style))

            trends = statistics.get('trends', {})
            if trends.get('glucose'):
                glucose_trend = trends['glucose']
                story.append(Paragraph(f"血糖趋势：{glucose_trend.get('trend', '未知')}（最新：{glucose_trend.get('latest', '未知')}，平均：{glucose_trend.get('average', '未知')}）", normal_style))

            if trends.get('blood_pressure'):
                bp_trend = trends['blood_pressure']
                story.append(Paragraph(f"血压趋势：收缩压{ bp_trend.get('systolic_trend', '未知')}，舒张压{ bp_trend.get('diastolic_trend', '未知')}", normal_style))

            story.append(Spacer(1, 15))

            # 7. 医生建议（如果有）
            if doctor_info:
                story.append(Paragraph("六、医生建议", heading1_style))
                story.append(Paragraph(f"医生：{doctor_info.get('xingming', '未知')}", normal_style))
                story.append(Paragraph(f"科室：{doctor_info.get('keshi', '未知')}", normal_style))
                story.append(Spacer(1, 10))

            # 8. 报告说明
            story.append(Paragraph("报告说明", heading1_style))
            story.append(Paragraph("1. 本报告基于患者提供的健康数据生成，仅供参考，不能替代专业医疗诊断。", normal_style))
            story.append(Paragraph("2. 如有任何健康问题，请及时咨询专业医生。", normal_style))
            story.append(Paragraph("3. 建议定期进行健康检查，保持良好的生活习惯。", normal_style))

            # 生成PDF
            doc.build(story)

        except Exception as e:
            # 生成错误报告
            buffer = BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=A4)
            story = []
            styles = getSampleStyleSheet()
            story.append(Paragraph("报告生成错误", styles['Heading1']))
            story.append(Paragraph(f"生成报告时发生错误：{str(e)}", styles['Normal']))
            doc.build(story)

        buffer.seek(0)
        return buffer

    def generate_word_report(self, patient_data: Dict, doctor_info: Dict = None) -> BytesIO:
        """
        生成Word格式的健康报告

        Args:
            patient_data: 患者数据
            doctor_info: 医生信息

        Returns:
            BytesIO: Word文件流
        """
        buffer = BytesIO()

        try:
            doc = Document()

            # 设置默认字体
            style = doc.styles['Normal']
            font = style.font
            font.name = '宋体'
            font.size = Pt(10.5)

            # 1. 标题
            title = doc.add_heading('患者健康分析报告', 0)
            title.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # 添加报告信息
            doc.add_paragraph()
            p = doc.add_paragraph()
            p.add_run(f'报告生成时间：{datetime.now().strftime("%Y年%m月%d日 %H:%M")}')
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

            doc.add_paragraph()

            # 2. 患者基本信息
            doc.add_heading('一、患者基本信息', 1)
            basic_info = patient_data.get('basic_info', {})

            info_table = doc.add_table(rows=5, cols=2)
            info_table.style = 'Light Shading'
            info_table.alignment = WD_TABLE_ALIGNMENT.CENTER

            rows = [
                ('姓名', basic_info.get('yonghuxingming', '未知')),
                ('性别', basic_info.get('xingbie', '未知')),
                ('年龄', f"{basic_info.get('nianling', '未知')}岁"),
                ('联系电话', basic_info.get('shoujihaoma', '未知')),
                ('紧急联系人', basic_info.get('jinjilianxiren', '未知')),
            ]

            for i, (label, value) in enumerate(rows):
                info_table.cell(i, 0).text = label
                info_table.cell(i, 1).text = value

            doc.add_paragraph()

            # 3. 健康指标摘要
            doc.add_heading('二、健康指标摘要', 1)
            metrics = patient_data.get('health_metrics', {}).get('summary', {})

            if metrics.get('health_summary'):
                p = doc.add_paragraph(metrics['health_summary'])
                p.style = 'Intense Quote'

            risk_factors = metrics.get('risk_factors', [])
            if risk_factors:
                doc.add_paragraph(f"风险因素：{', '.join(risk_factors)}")

            doc.add_paragraph(f"总体风险等级：{metrics.get('risk_level', '未知')}")
            doc.add_paragraph()

            # 4. 详细健康指标
            doc.add_heading('三、详细健康指标分析', 1)
            calculated_metrics = patient_data.get('health_metrics', {}).get('calculated_metrics', {})

            # BMI指标
            bmi_info = calculated_metrics.get('bmi', {})
            if bmi_info and not isinstance(bmi_info, dict):
                doc.add_heading('1. 身体质量指数（BMI）', 2)
                doc.add_paragraph(f"BMI值：{bmi_info.get('bmi', '未知')} ({bmi_info.get('category_cn', '未知')})")
                if bmi_info.get('ideal_weight_min'):
                    doc.add_paragraph(f"理想体重范围：{bmi_info.get('ideal_weight_min')} - {bmi_info.get('ideal_weight_max')} kg")

            # 血压指标
            bp_info = calculated_metrics.get('blood_pressure', {})
            if bp_info and not isinstance(bp_info, dict):
                doc.add_heading('2. 血压分析', 2)
                doc.add_paragraph(f"血压值：{bp_info.get('systolic', '未知')}/{bp_info.get('diastolic', '未知')} mmHg ({bp_info.get('category_cn', '未知')})")
                if bp_info.get('is_hypertensive'):
                    p = doc.add_paragraph()
                    run = p.add_run('⚠️ 高血压风险：建议定期监测血压，遵医嘱用药')
                    run.font.color.rgb = RGBColor(255, 0, 0)  # 红色

            # 血糖指标
            bs_info = calculated_metrics.get('blood_sugar', {})
            if bs_info and not isinstance(bs_info, dict):
                doc.add_heading('3. 血糖分析', 2)
                doc.add_paragraph(f"空腹血糖：{bs_info.get('glucose', '未知')} mmol/L ({bs_info.get('category_cn', '未知')})")
                if bs_info.get('is_diabetic'):
                    p = doc.add_paragraph()
                    run = p.add_run('⚠️ 糖尿病风险：建议控制糖分摄入，定期监测血糖')
                    run.font.color.rgb = RGBColor(255, 0, 0)

            doc.add_paragraph()

            # 5. 风险评估与建议
            doc.add_heading('四、健康风险评估与建议', 1)
            risk_assessment = patient_data.get('risk_assessment', {})

            doc.add_paragraph(f"综合风险等级：{risk_assessment.get('risk_level', '低')}")

            risk_factors = risk_assessment.get('risk_factors', [])
            if risk_factors:
                doc.add_paragraph("主要风险因素：")
                for factor in risk_factors:
                    doc.add_paragraph(f"• {factor}", style='List Bullet')

            recommendations = risk_assessment.get('recommendations', [])
            if recommendations:
                doc.add_paragraph("健康建议：")
                for rec in recommendations:
                    doc.add_paragraph(f"• {rec}", style='List Bullet')

            urgent_actions = risk_assessment.get('urgent_actions', [])
            if urgent_actions:
                doc.add_paragraph("⚠️ 紧急行动建议：")
                for action in urgent_actions:
                    p = doc.add_paragraph(f"• {action}", style='List Bullet')
                    p.runs[0].font.color.rgb = RGBColor(255, 0, 0)

            doc.add_paragraph()

            # 6. 统计数据
            doc.add_heading('五、数据统计与分析', 1)
            statistics = patient_data.get('statistics', {})

            doc.add_paragraph(f"数据记录数量：{statistics.get('record_count', 0)} 条")

            coverage = statistics.get('data_coverage', {})
            if coverage:
                doc.add_paragraph(f"数据覆盖情况：{coverage.get('coverage_level', '未知')}（{coverage.get('rate_per_week', 0)} 条/周）")

            trends = statistics.get('trends', {})
            if trends.get('glucose'):
                glucose_trend = trends['glucose']
                doc.add_paragraph(f"血糖趋势：{glucose_trend.get('trend', '未知')}（最新：{glucose_trend.get('latest', '未知')}，平均：{glucose_trend.get('average', '未知')}）")

            if trends.get('blood_pressure'):
                bp_trend = trends['blood_pressure']
                doc.add_paragraph(f"血压趋势：收缩压{ bp_trend.get('systolic_trend', '未知')}，舒张压{ bp_trend.get('diastolic_trend', '未知')}")

            doc.add_paragraph()

            # 7. 医生建议（如果有）
            if doctor_info:
                doc.add_heading('六、医生建议', 1)
                doc.add_paragraph(f"医生：{doctor_info.get('xingming', '未知')}")
                doc.add_paragraph(f"科室：{doctor_info.get('keshi', '未知')}")
                doc.add_paragraph()

            # 8. 报告说明
            doc.add_heading('报告说明', 1)
            doc.add_paragraph("1. 本报告基于患者提供的健康数据生成，仅供参考，不能替代专业医疗诊断。")
            doc.add_paragraph("2. 如有任何健康问题，请及时咨询专业医生。")
            doc.add_paragraph("3. 建议定期进行健康检查，保持良好的生活习惯。")

            # 保存到buffer
            doc.save(buffer)

        except Exception as e:
            # 生成错误报告
            buffer = BytesIO()
            doc = Document()
            doc.add_heading('报告生成错误', 0)
            doc.add_paragraph(f"生成报告时发生错误：{str(e)}")
            doc.save(buffer)

        buffer.seek(0)
        return buffer

    def generate_report(self, patient_id: str, format_type: str = 'pdf', doctor_info: Dict = None) -> Tuple[BytesIO, str]:
        """
        生成健康报告（主入口函数）

        Args:
            patient_id: 患者ID
            format_type: 报告格式（'pdf' 或 'word'）
            doctor_info: 医生信息

        Returns:
            tuple: (文件流, 文件名)
        """
        # 获取患者数据
        patient_data = self.get_patient_data(patient_id)

        # 检查是否有错误
        if patient_data.get('error'):
            # 生成错误报告
            if format_type == 'pdf':
                buffer = self._generate_error_pdf(patient_data['error'])
            else:
                buffer = self._generate_error_word(patient_data['error'])
        else:
            # 生成正常报告
            if format_type == 'pdf':
                buffer = self.generate_pdf_report(patient_data, doctor_info)
            else:
                buffer = self.generate_word_report(patient_data, doctor_info)

        # 生成文件名
        patient_name = patient_data.get('basic_info', {}).get('yonghuxingming', '患者')
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        extension = 'pdf' if format_type == 'pdf' else 'docx'
        filename = f"{patient_name}_健康报告_{timestamp}.{extension}"

        return buffer, filename

    def _generate_error_pdf(self, error_message: str) -> BytesIO:
        """生成错误PDF"""
        buffer = BytesIO()
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfgen import canvas

            c = canvas.Canvas(buffer, pagesize=A4)
            c.setFont("Helvetica", 16)
            c.drawString(100, 750, "报告生成错误")
            c.setFont("Helvetica", 12)
            c.drawString(100, 700, f"错误信息：{error_message}")
            c.showPage()
            c.save()
        except:
            pass
        buffer.seek(0)
        return buffer

    def _generate_error_word(self, error_message: str) -> BytesIO:
        """生成错误Word文档"""
        buffer = BytesIO()
        try:
            doc = Document()
            doc.add_heading('报告生成错误', 0)
            doc.add_paragraph(f"错误信息：{error_message}")
            doc.save(buffer)
        except:
            pass
        buffer.seek(0)
        return buffer


# 快速使用的函数
def generate_health_report(patient_id: str, format_type: str = 'pdf', doctor_info: Dict = None) -> Tuple[BytesIO, str]:
    """快速生成健康报告（对外接口）"""
    generator = HealthReportGenerator()
    return generator.generate_report(patient_id, format_type, doctor_info)


if __name__ == "__main__":
    # 测试代码
    generator = HealthReportGenerator()

    # 测试数据
    test_patient_id = "test001"
    test_doctor_info = {
        'xingming': '张医生',
        'keshi': '内科',
    }

    # 生成PDF报告
    pdf_buffer, pdf_filename = generator.generate_report(
        patient_id=test_patient_id,
        format_type='pdf',
        doctor_info=test_doctor_info
    )

    print(f"PDF报告生成完成：{pdf_filename}")
    print(f"文件大小：{len(pdf_buffer.getvalue())} 字节")

    # 生成Word报告
    word_buffer, word_filename = generator.generate_report(
        patient_id=test_patient_id,
        format_type='word',
        doctor_info=test_doctor_info
    )

    print(f"Word报告生成完成：{word_filename}")
    print(f"文件大小：{len(word_buffer.getvalue())} 字节")