# coding:utf-8
"""
智能健康报告生成器
支持从患者健康数据生成专业健康报告，包含Word、PDF、HTML格式输出
"""

__author__ = "ila"

import os
import json
import uuid
from datetime import datetime
from typing import Dict, List, Optional, Any, Union
from pathlib import Path

# 导入第三方库
try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("警告: reportlab未安装，PDF报告功能不可用")

try:
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    WORD_AVAILABLE = True
except ImportError:
    WORD_AVAILABLE = False
    print("警告: python-docx未安装，Word报告功能不可用")

try:
    import jinja2
    JINJA2_AVAILABLE = True
except ImportError:
    JINJA2_AVAILABLE = False
    print("警告: jinja2未安装，HTML报告模板功能不可用")

# 导入健康指标计算器
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics


class HealthReportGenerator:
    """健康报告生成器"""

    def __init__(self, output_dir: str = None):
        """
        初始化报告生成器

        Args:
            output_dir: 报告输出目录，默认为项目根目录下的reports文件夹
        """
        if output_dir is None:
            # 默认输出到项目根目录下的reports文件夹
            # server_code/main/ 向上两级是项目根目录
            self.output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'reports')
        else:
            self.output_dir = output_dir

        # 创建输出目录
        os.makedirs(self.output_dir, exist_ok=True)

        # 模板目录
        self.template_dir = os.path.join(os.path.dirname(__file__), 'report_templates')
        os.makedirs(self.template_dir, exist_ok=True)

    def generate_report_id(self) -> str:
        """生成唯一的报告ID"""
        return f"REPORT_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"

    def analyze_patient_data(self, patient_data: Dict, health_data_list: List[Dict] = None, language: str = "zh-CN") -> Dict:
        """
        深度分析患者健康数据

        Args:
            patient_data: 患者基本信息
            health_data_list: 历史健康数据列表（可选）
            language: 语言设置，可选 "zh-CN"（中文）, "en-US"（英文）

        Returns:
            dict: 分析结果
        """
        # 基础健康指标计算
        basic_metrics = calculate_patient_health_metrics(patient_data)

        # 趋势分析（如果有历史数据）
        trends = {}
        if health_data_list and len(health_data_list) > 1:
            trends = self._analyze_trends(health_data_list, language)

        # 风险评估
        risk_assessment = self._assess_health_risks(basic_metrics, trends, language)

        # 生成个性化建议
        recommendations = self._generate_recommendations(basic_metrics, risk_assessment, language)

        return {
            "patient_info": {
                "name": patient_data.get("xingming"),
                "gender": patient_data.get("xingbie"),
                "age": patient_data.get("nianling"),
                "height": patient_data.get("shengao"),
                "weight": patient_data.get("tizhong"),
            },
            "basic_metrics": basic_metrics,
            "trends": trends,
            "risk_assessment": risk_assessment,
            "recommendations": recommendations,
            "report_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "analysis_summary": self._generate_summary(basic_metrics, risk_assessment, language),
        }

    def _analyze_trends(self, health_data_list: List[Dict], language: str = "zh-CN") -> Dict:
        """分析健康数据趋势"""
        # 语言映射
        trend_labels = {
            "zh-CN": {"up": "上升", "down": "下降", "stable": "稳定", "improving": "改善", "worsening": "恶化"},
            "en-US": {"up": "Increasing", "down": "Decreasing", "stable": "Stable", "improving": "Improving", "worsening": "Worsening"},
        }
        lbl = trend_labels.get(language, trend_labels["zh-CN"])

        if not health_data_list or len(health_data_list) < 2:
            return {}

        # 按时间排序
        sorted_data = sorted(health_data_list,
                            key=lambda x: x.get("addtime", ""),
                            reverse=False)

        trends = {
            "blood_pressure": {"systolic": [], "diastolic": []},
            "blood_sugar": [],
            "weight": [],
            "bmi": [],
        }

        # 提取趋势数据
        for data in sorted_data:
            # 血压
            systolic = data.get("xueyashousuoya")
            diastolic = data.get("xueyashuzhangya")
            if systolic and diastolic:
                try:
                    trends["blood_pressure"]["systolic"].append(float(systolic))
                    trends["blood_pressure"]["diastolic"].append(float(diastolic))
                except (ValueError, TypeError):
                    pass

            # 血糖
            glucose = data.get("xuetangzhi")
            if glucose:
                try:
                    trends["blood_sugar"].append(float(glucose))
                except (ValueError, TypeError):
                    pass

            # 体重
            weight = data.get("tizhong")
            if weight:
                try:
                    trends["weight"].append(float(weight))
                except (ValueError, TypeError):
                    pass

            # BMI（如果有身高体重）
            height = data.get("shengao")
            if height and weight:
                try:
                    height_m = float(height) / 100
                    weight_kg = float(weight)
                    bmi = weight_kg / (height_m * height_m)
                    trends["bmi"].append(bmi)
                except (ValueError, TypeError):
                    pass

        # 计算趋势变化
        trend_analysis = {}
        for key, values in trends.items():
            if values and len(values) >= 2:
                if isinstance(values, list):
                    # 简单线性趋势判断
                    first = values[0]
                    last = values[-1]
                    change = last - first
                    change_percent = (change / first * 100) if first != 0 else 0

                    if change > 0:
                        direction = lbl["up"]
                    elif change < 0:
                        direction = lbl["down"]
                    else:
                        direction = lbl["stable"]

                    trend_analysis[key] = {
                        "values": values,
                        "first_value": round(first, 2),
                        "last_value": round(last, 2),
                        "change": round(change, 2),
                        "change_percent": round(change_percent, 2),
                        "direction": direction,
                        "trend": lbl["improving"] if (key in ["weight", "bmi"] and change < 0) or
                                          (key in ["blood_pressure", "blood_sugar"] and change < 0) else
                                lbl["worsening"] if (key in ["weight", "bmi"] and change > 0) or
                                          (key in ["blood_pressure", "blood_sugar"] and change > 0) else
                                lbl["stable"]
                    }

        return trend_analysis

    def _assess_health_risks(self, basic_metrics: Dict, trends: Dict, language: str = "zh-CN") -> Dict:
        """评估健康风险"""
        # 语言映射
        risk_labels = {
            "zh-CN": {
                "low_risk": "低危", "medium_risk": "中危", "high_risk": "高危", "very_high_risk": "极高危",
                "abnormal_weight": "体重异常", "hypertension": "高血压", "diabetes": "糖尿病",
                "weight_trend_worsening": "趋势恶化",
                "normal": "正常", "overweight": "超重", "obese": "肥胖",
                "worsening": "恶化", "improving": "改善", "stable": "稳定",
            },
            "en-US": {
                "low_risk": "Low Risk", "medium_risk": "Medium Risk", "high_risk": "High Risk", "very_high_risk": "Very High Risk",
                "abnormal_weight": "Abnormal Weight", "hypertension": "Hypertension", "diabetes": "Diabetes",
                "weight_trend_worsening": "Trend Worsening",
                "normal": "Normal", "overweight": "Overweight", "obese": "Obese",
                "worsening": "Worsening", "improving": "Improving", "stable": "Stable",
            }
        }
        lbl = risk_labels.get(language, risk_labels["zh-CN"])

        risks = []
        risk_level = lbl["low_risk"]

        # 提取指标
        bmi_info = basic_metrics.get("calculated_metrics", {}).get("bmi", {})
        bp_info = basic_metrics.get("calculated_metrics", {}).get("blood_pressure", {})
        bs_info = basic_metrics.get("calculated_metrics", {}).get("blood_sugar", {})

        # BMI风险
        bmi_category = bmi_info.get("category_cn", "")
        bmi_category_en = bmi_info.get("category", "")
        if isinstance(bmi_info, dict) and bmi_category != lbl["normal"]:
            if bmi_category in [lbl["overweight"], lbl["obese"]] or bmi_category_en in ["Overweight", "Obese"]:
                risks.append({
                    "type": lbl["abnormal_weight"],
                    "level": lbl["high_risk"] if bmi_category in [lbl["obese"], "肥胖"] or bmi_category_en == "Obese" else lbl["medium_risk"],
                    "description": f"BMI {bmi_info.get('bmi', 'N/A')} ({bmi_info.get('category', bmi_category)})"
                })

        # 血压风险
        if isinstance(bp_info, dict) and bp_info.get("is_hypertensive"):
            level = bp_info.get("level", 0)
            risk_level_map = {3: lbl["medium_risk"], 4: lbl["high_risk"], 5: lbl["very_high_risk"]}
            risks.append({
                "type": lbl["hypertension"],
                "level": risk_level_map.get(level, lbl["medium_risk"]),
                "description": f"Blood Pressure {bp_info.get('systolic')}/{bp_info.get('diastolic')} ({bp_info.get('category', bp_info.get('category_cn', ''))})"
            })

        # 血糖风险
        if isinstance(bs_info, dict) and bs_info.get("is_diabetic"):
            risks.append({
                "type": lbl["diabetes"],
                "level": lbl["high_risk"],
                "description": f"Fasting Blood Glucose {bs_info.get('glucose')} mmol/L ({bs_info.get('category', bs_info.get('category_cn', ''))})"
            })

        # 趋势风险
        if trends:
            for key, trend in trends.items():
                if trend.get("trend") in ["恶化", "worsening"]:
                    risks.append({
                        "type": f"{key} {lbl['weight_trend_worsening']}",
                        "level": lbl["medium_risk"],
                        "description": f"{trend.get('direction', '')} {abs(trend.get('change_percent', 0))}%"
                    })

        # 总体风险等级
        if risks:
            risk_levels = {lbl["low_risk"]: 1, lbl["medium_risk"]: 2, lbl["high_risk"]: 3, lbl["very_high_risk"]: 4,
                          "Low Risk": 1, "Medium Risk": 2, "High Risk": 3, "Very High Risk": 4,
                          "低危": 1, "中危": 2, "高危": 3, "极高危": 4}
            max_level = max([risk_levels.get(r["level"], 0) for r in risks])
            level_map = {1: lbl["low_risk"], 2: lbl["medium_risk"], 3: lbl["high_risk"], 4: lbl["very_high_risk"]}
            risk_level = level_map.get(max_level, lbl["low_risk"])

        return {
            "risks": risks,
            "risk_level": risk_level,
            "risk_count": len(risks)
        }

    def _generate_recommendations(self, basic_metrics: Dict, risk_assessment: Dict, language: str = "zh-CN") -> List[Dict]:
        """生成个性化健康建议"""
        # 语言映射
        rec_labels = {
            "zh-CN": {
                "nutrition": "营养", "weight_management": "体重管理", "blood_pressure_mgmt": "血压管理",
                "blood_sugar_mgmt": "血糖管理", "blood_sugar_control": "血糖控制",
                "high": "高", "medium": "中", "low": "低",
                "underweight_content": "建议增加营养摄入，适当进行力量训练增加肌肉量。",
                "underweight_actions": ["每日增加300-500卡路里摄入", "每周进行2-3次力量训练"],
                "overweight_content": "建议将体重控制在理想范围内。",
                "overweight_actions": ["每日减少500卡路里摄入", "每周至少150分钟中等强度有氧运动"],
                "bp_content": "建议低盐饮食，定期监测血压，必要时就医咨询。",
                "bp_actions": ["每日食盐摄入<5克", "每周监测血压2-3次", "避免情绪激动和过度劳累"],
                "diabetes_content": "建议严格控制碳水化合物摄入，定期监测血糖，遵医嘱用药。",
                "diabetes_actions": ["限制精制碳水化合物摄入", "每日监测空腹和餐后血糖", "定期复查糖化血红蛋白"],
                "prediabetes_content": "建议生活方式干预，预防进展为糖尿病。",
                "prediabetes_actions": ["增加膳食纤维摄入", "每周至少150分钟有氧运动", "维持健康体重"],
            },
            "en-US": {
                "nutrition": "Nutrition", "weight_management": "Weight Management", "blood_pressure_mgmt": "Blood Pressure Management",
                "blood_sugar_mgmt": "Blood Sugar Management", "blood_sugar_control": "Blood Sugar Control",
                "high": "High", "medium": "Medium", "low": "Low",
                "underweight_content": "建议增加营养摄入，适当进行力量训练增加肌肉量。(Increase nutritional intake and do strength training to build muscle mass.)",
                "underweight_actions": ["每日增加300-500卡路里摄入 (Increase 300-500 calories daily)", "每周进行2-3次力量训练 (Do strength training 2-3 times per week)"],
                "overweight_content": "建议将体重控制在理想范围内。(Maintain a healthy weight.)",
                "overweight_actions": ["每日减少500卡路里摄入 (Reduce 500 calories daily)", "每周至少150分钟中等强度有氧运动 (At least 150 minutes moderate aerobic exercise weekly)"],
                "bp_content": "建议低盐饮食，定期监测血压，必要时就医咨询。(Low-salt diet, regular BP monitoring, consult doctor if needed.)",
                "bp_actions": ["每日食盐摄入<5克 (Daily salt intake <5g)", "每周监测血压2-3次 (Monitor BP 2-3 times weekly)", "避免情绪激动和过度劳累 (Avoid stress and overwork)"],
                "diabetes_content": "建议严格控制碳水化合物摄入，定期监测血糖，遵医嘱用药。(Strict carb control, regular glucose monitoring, follow medication advice.)",
                "diabetes_actions": ["限制精制碳水化合物摄入 (Limit refined carbs)", "每日监测空腹和餐后血糖 (Monitor fasting and post-meal glucose daily)", "定期复查糖化血红蛋白 (Regular HbA1c checks)"],
                "prediabetes_content": "建议生活方式干预，预防进展为糖尿病。(Lifestyle intervention to prevent diabetes progression.)",
                "prediabetes_actions": ["增加膳食纤维摄入 (Increase fiber intake)", "每周至少150分钟有氧运动 (At least 150 minutes aerobic exercise weekly)", "维持健康体重 (Maintain healthy weight)"],
            }
        }
        lbl = rec_labels.get(language, rec_labels["zh-CN"])

        recommendations = []

        # 基础健康建议
        bmi_info = basic_metrics.get("calculated_metrics", {}).get("bmi", {})
        if isinstance(bmi_info, dict):
            if bmi_info.get("category_cn") in ["体重过轻", "Underweight"]:
                recommendations.append({
                    "category": lbl["nutrition"],
                    "priority": lbl["medium"],
                    "content": lbl["underweight_content"],
                    "action_items": lbl["underweight_actions"]
                })
            elif bmi_info.get("category_cn") in ["超重", "肥胖"] or bmi_info.get("category") in ["Overweight", "Obese"]:
                recommendations.append({
                    "category": lbl["weight_management"],
                    "priority": lbl["high"],
                    "content": lbl["overweight_content"],
                    "action_items": lbl["overweight_actions"]
                })

        # 血压建议
        bp_info = basic_metrics.get("calculated_metrics", {}).get("blood_pressure", {})
        if isinstance(bp_info, dict) and bp_info.get("is_hypertensive"):
            recommendations.append({
                "category": lbl["blood_pressure_mgmt"],
                "priority": lbl["high"],
                "content": lbl["bp_content"],
                "action_items": lbl["bp_actions"]
            })

        # 血糖建议
        bs_info = basic_metrics.get("calculated_metrics", {}).get("blood_sugar", {})
        if isinstance(bs_info, dict):
            if bs_info.get("is_diabetic"):
                recommendations.append({
                    "category": lbl["blood_sugar_mgmt"],
                    "priority": lbl["high"],
                    "content": lbl["diabetes_content"],
                    "action_items": lbl["diabetes_actions"]
                })
            elif bs_info.get("category_cn") in ["糖尿病前期", "Prediabetic"]:
                recommendations.append({
                    "category": lbl["blood_sugar_control"],
                    "priority": lbl["medium"],
                    "content": lbl["prediabetes_content"],
                    "action_items": lbl["prediabetes_actions"]
                })

        # 根据风险等级调整建议优先级
        risk_level = risk_assessment.get("risk_level", "低危")
        if risk_level in ["高危", "极高危", "High Risk", "Very High Risk"]:
            for rec in recommendations:
                if rec["priority"] != lbl["high"]:
                    rec["priority"] = lbl["medium"]

        return recommendations

    def _generate_summary(self, basic_metrics: Dict, risk_assessment: Dict, language: str = "zh-CN") -> str:
        """生成分析摘要"""
        # 语言映射
        summary_labels = {
            "zh-CN": {
                "good_health": "总体健康状况良好，各项基础指标正常。",
                "risk_assessment": "健康风险评估为{level}，发现{count}项健康风险因素。",
                "major_risks": "主要风险：{risks}。",
                "immediate_action": "建议立即采取干预措施，定期监测相关指标。",
                "lifestyle_change": "建议改善生活方式，定期健康检查。",
                "maintain_health": "建议保持健康生活习惯，定期监测。",
            },
            "en-US": {
                "good_health": "Overall health is good, all basic indicators are normal.",
                "risk_assessment": "Health risk assessment: {level}, {count} health risk factor(s) identified.",
                "major_risks": "Major risks: {risks}.",
                "immediate_action": "Immediate intervention recommended, regular monitoring of relevant indicators.",
                "lifestyle_change": "Recommend lifestyle improvements and regular health check-ups.",
                "maintain_health": "Maintain healthy habits and regular monitoring.",
            }
        }
        lbl = summary_labels.get(language, summary_labels["zh-CN"])

        summary_parts = []

        # 基础健康状况
        risk_level = risk_assessment.get("risk_level", "低危")
        risk_count = risk_assessment.get("risk_count", 0)

        # 映射风险等级到英文
        risk_level_display = risk_level
        if language == "en-US":
            risk_level_map = {"低危": "Low Risk", "中危": "Medium Risk", "高危": "High Risk", "极高危": "Very High Risk",
                            "Low Risk": "Low Risk", "Medium Risk": "Medium Risk", "High Risk": "High Risk", "Very High Risk": "Very High Risk"}
            risk_level_display = risk_level_map.get(risk_level, risk_level)

        if risk_level in ["低危", "Low Risk"] and risk_count == 0:
            summary_parts.append(lbl["good_health"])
        else:
            summary_parts.append(lbl["risk_assessment"].format(level=risk_level_display, count=risk_count))

        # 具体风险提示
        risks = risk_assessment.get("risks", [])
        if risks:
            major_risks = [r for r in risks if r["level"] in ["高危", "极高危", "High Risk", "Very High Risk"]]
            if major_risks:
                risk_types = [r["type"] for r in major_risks[:2]]
                if language == "en-US":
                    summary_parts.append(lbl["major_risks"].format(risks=", ".join(risk_types)))
                else:
                    summary_parts.append(lbl["major_risks"].format(risks="、".join(risk_types)))

        # 建议方向
        if risk_level in ["高危", "极高危", "High Risk", "Very High Risk"]:
            summary_parts.append(lbl["immediate_action"])
        elif risk_level in ["中危", "Medium Risk"]:
            summary_parts.append(lbl["lifestyle_change"])
        else:
            summary_parts.append(lbl["maintain_health"])

        return " ".join(summary_parts)

    def generate_word_report(self, analysis_result: Dict, template_name: str = None, language: str = "zh-CN") -> str:
        """
        生成Word格式健康报告

        Args:
            analysis_result: 分析结果
            template_name: 模板名称（可选）
            language: 报告语言，可选 "zh-CN"（中文）, "en-US"（英文）

        Returns:
            str: 生成的报告文件路径
        """
        if not WORD_AVAILABLE:
            raise ImportError("python-docx未安装，无法生成Word报告")

        # 语言映射
        labels = {
            "zh-CN": {
                "title": "患者健康分析报告",
                "basic_info": "一、患者基本信息",
                "name": "姓名", "gender": "性别", "age": "年龄",
                "height": "身高(cm)", "weight": "体重(kg)",
                "metrics": "二、健康指标分析",
                "bmi": "BMI指数",
                "blood_pressure": "血压",
                "blood_sugar": "空腹血糖",
                "risk_assessment": "三、健康风险评估",
                "overall_risk": "总体风险等级",
                "recommendations": "四、个性化健康建议",
                "priority": "优先级",
                "summary": "五、分析摘要",
                "report_time": "报告生成时间",
                "low_risk": "低危", "medium_risk": "中危", "high_risk": "高危", "very_high_risk": "极高危",
                "healthy_msg": "当前健康状况良好，建议继续保持健康生活方式，定期体检。",
            },
            "en-US": {
                "title": "Patient Health Analysis Report",
                "basic_info": "1. Patient Basic Information",
                "name": "Name", "gender": "Gender", "age": "Age",
                "height": "Height(cm)", "weight": "Weight(kg)",
                "metrics": "2. Health Metrics Analysis",
                "bmi": "BMI",
                "blood_pressure": "Blood Pressure",
                "blood_sugar": "Fasting Blood Glucose",
                "risk_assessment": "3. Health Risk Assessment",
                "overall_risk": "Overall Risk Level",
                "recommendations": "4. Personalized Health Recommendations",
                "priority": "Priority",
                "summary": "5. Analysis Summary",
                "report_time": "Report Generated",
                "low_risk": "Low Risk", "medium_risk": "Medium Risk", "high_risk": "High Risk", "very_high_risk": "Very High Risk",
                "healthy_msg": "Your current health condition is good. Maintain a healthy lifestyle and have regular check-ups.",
            }
        }
        lbl = labels.get(language, labels["zh-CN"])

        # 创建新文档
        doc = Document()

        # 报告标题
        title = doc.add_heading(lbl["title"], 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # 患者基本信息
        doc.add_heading(lbl["basic_info"], 1)
        patient_info = analysis_result.get("patient_info", {})
        info_table = doc.add_table(rows=5, cols=2)
        info_table.style = 'Light Shading Accent 1'

        info_table.cell(0, 0).text = lbl["name"]
        info_table.cell(0, 1).text = patient_info.get("name", "N/A")
        info_table.cell(1, 0).text = lbl["gender"]
        info_table.cell(1, 1).text = patient_info.get("gender", "N/A")
        info_table.cell(2, 0).text = lbl["age"]
        info_table.cell(2, 1).text = str(patient_info.get("age", "N/A"))
        info_table.cell(3, 0).text = lbl["height"]
        info_table.cell(3, 1).text = str(patient_info.get("height", "N/A"))
        info_table.cell(4, 0).text = lbl["weight"]
        info_table.cell(4, 1).text = str(patient_info.get("weight", "N/A"))

        # 健康指标分析
        doc.add_heading(lbl["metrics"], 1)

        basic_metrics = analysis_result.get("basic_metrics", {})
        calc_metrics = basic_metrics.get("calculated_metrics", {})

        # BMI信息
        bmi_info = calc_metrics.get("bmi", {})
        if isinstance(bmi_info, dict) and "bmi" in bmi_info:
            category = bmi_info.get('category', bmi_info.get('category_cn', 'N/A'))
            doc.add_paragraph(f"• {lbl['bmi']}: {bmi_info.get('bmi', 'N/A')} ({category})")

        # 血压信息
        bp_info = calc_metrics.get("blood_pressure", {})
        if isinstance(bp_info, dict) and "systolic" in bp_info:
            category = bp_info.get('category', bp_info.get('category_cn', 'N/A'))
            doc.add_paragraph(f"• {lbl['blood_pressure']}: {bp_info.get('systolic', 'N/A')}/{bp_info.get('diastolic', 'N/A')} mmHg ({category})")

        # 血糖信息
        bs_info = calc_metrics.get("blood_sugar", {})
        if isinstance(bs_info, dict) and "glucose" in bs_info:
            category = bs_info.get('category', bs_info.get('category_cn', 'N/A'))
            doc.add_paragraph(f"• {lbl['blood_sugar']}: {bs_info.get('glucose', 'N/A')} mmol/L ({category})")

        # 风险评估
        doc.add_heading(lbl["risk_assessment"], 1)
        risk_assessment = analysis_result.get("risk_assessment", {})
        risk_level = risk_assessment.get("risk_level", lbl["low_risk"])

        # 映射风险等级到英文标签
        risk_level_map = {
            "低危": lbl["low_risk"], "中危": lbl["medium_risk"],
            "高危": lbl["high_risk"], "极高危": lbl["very_high_risk"],
            "Low Risk": lbl["low_risk"], "Medium Risk": lbl["medium_risk"],
            "High Risk": lbl["high_risk"], "Very High Risk": lbl["very_high_risk"],
        }
        display_risk_level = risk_level_map.get(risk_level, risk_level)

        # 风险等级提示
        risk_para = doc.add_paragraph()
        risk_para.add_run(f"{lbl['overall_risk']}: ").bold = True
        risk_run = risk_para.add_run(f"{display_risk_level}")
        # 根据风险等级设置颜色
        if risk_level in ["高危", "极高危", "High Risk", "Very High Risk"]:
            risk_run.font.color.rgb = RGBColor(255, 0, 0)  # 红色
        elif risk_level in ["中危", "Medium Risk"]:
            risk_run.font.color.rgb = RGBColor(255, 165, 0)  # 橙色
        else:
            risk_run.font.color.rgb = RGBColor(0, 128, 0)  # 绿色

        # 具体风险项
        risks = risk_assessment.get("risks", [])
        if risks:
            for risk in risks:
                doc.add_paragraph(f"• {risk.get('type', 'N/A')}: {risk.get('description', 'N/A')} ({risk.get('level', 'N/A')})")

        # 健康建议
        doc.add_heading(lbl["recommendations"], 1)
        recommendations = analysis_result.get("recommendations", [])

        if recommendations:
            for i, rec in enumerate(recommendations, 1):
                priority = rec.get('priority', '中')
                priority_map = {"高": lbl.get("high_risk", "High"), "中": lbl.get("medium_risk", "Medium"), "低": lbl.get("low_risk", "Low")}
                if language == "en-US":
                    priority = priority_map.get(priority, priority)
                doc.add_heading(f"{i}. {rec.get('category', '建议')} ({priority} {lbl['priority']})", 2)
                doc.add_paragraph(rec.get("content", ""))

                # 行动项
                action_items = rec.get("action_items", [])
                if action_items:
                    for action in action_items:
                        doc.add_paragraph(f"   ✓ {action}")
        else:
            doc.add_paragraph(lbl["healthy_msg"])

        # 分析摘要
        doc.add_heading(lbl["summary"], 1)
        doc.add_paragraph(analysis_result.get("analysis_summary", ""))

        # 报告信息
        doc.add_paragraph()
        report_info = doc.add_paragraph()
        report_info.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        report_info.add_run(f"{lbl['report_time']}: {analysis_result.get('report_time', 'N/A')}")

        # 保存文件
        report_id = self.generate_report_id()
        filename = f"{report_id}.docx"
        filepath = os.path.join(self.output_dir, filename)
        doc.save(filepath)

        return filepath

    def generate_pdf_report(self, analysis_result: Dict, template_name: str = None, language: str = "zh-CN") -> str:
        """
        生成PDF格式健康报告

        Args:
            analysis_result: 分析结果
            template_name: 模板名称（可选）
            language: 报告语言，可选 "zh-CN"（中文）, "en-US"（英文）

        Returns:
            str: 生成的报告文件路径
        """
        if not PDF_AVAILABLE:
            raise ImportError("reportlab未安装，无法生成PDF报告")

        # 生成文件名
        report_id = self.generate_report_id()
        filename = f"{report_id}.pdf"
        filepath = os.path.join(self.output_dir, filename)

        # 创建PDF文档
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        styles = getSampleStyleSheet()

        # 自定义样式
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            alignment=1,  # 居中
            spaceAfter=30
        )

        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            spaceBefore=20,
            spaceAfter=10
        )

        normal_style = styles['Normal']

        # 构建文档内容
        story = []

        # 标题
        story.append(Paragraph('患者健康分析报告', title_style))
        story.append(Spacer(1, 20))

        # 患者基本信息
        story.append(Paragraph('一、患者基本信息', heading_style))

        patient_info = analysis_result.get("patient_info", {})
        info_data = [
            ['姓名', patient_info.get("name", "N/A")],
            ['性别', patient_info.get("gender", "N/A")],
            ['年龄', str(patient_info.get("age", "N/A"))],
            ['身高(cm)', str(patient_info.get("height", "N/A"))],
            ['体重(kg)', str(patient_info.get("weight", "N/A"))],
        ]

        info_table = Table(info_data, colWidths=[2*inch, 3*inch])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(info_table)
        story.append(Spacer(1, 20))

        # 健康指标分析
        story.append(Paragraph('二、健康指标分析', heading_style))

        basic_metrics = analysis_result.get("basic_metrics", {})
        calc_metrics = basic_metrics.get("calculated_metrics", {})

        metrics_text = []

        # BMI信息
        bmi_info = calc_metrics.get("bmi", {})
        if isinstance(bmi_info, dict) and "bmi" in bmi_info:
            metrics_text.append(f"• BMI指数: {bmi_info.get('bmi', 'N/A')} ({bmi_info.get('category_cn', 'N/A')})")

        # 血压信息
        bp_info = calc_metrics.get("blood_pressure", {})
        if isinstance(bp_info, dict) and "systolic" in bp_info:
            metrics_text.append(f"• 血压: {bp_info.get('systolic', 'N/A')}/{bp_info.get('diastolic', 'N/A')} mmHg ({bp_info.get('category_cn', 'N/A')})")

        # 血糖信息
        bs_info = calc_metrics.get("blood_sugar", {})
        if isinstance(bs_info, dict) and "glucose" in bs_info:
            metrics_text.append(f"• 空腹血糖: {bs_info.get('glucose', 'N/A')} mmol/L ({bs_info.get('category_cn', 'N/A')})")

        for text in metrics_text:
            story.append(Paragraph(text, normal_style))

        story.append(Spacer(1, 20))

        # 风险评估
        story.append(Paragraph('三、健康风险评估', heading_style))

        risk_assessment = analysis_result.get("risk_assessment", {})
        risk_level = risk_assessment.get("risk_level", "低危")

        # 风险等级
        risk_text = f"<b>总体风险等级:</b> {risk_level}"
        if risk_level in ["高危", "极高危"]:
            risk_text += " <font color='red'>(需重点关注)</font>"
        elif risk_level == "中危":
            risk_text += " <font color='orange'>(建议干预)</font>"

        story.append(Paragraph(risk_text, normal_style))

        # 具体风险项
        risks = risk_assessment.get("risks", [])
        if risks:
            for risk in risks:
                risk_item = f"• {risk.get('type', 'N/A')}: {risk.get('description', 'N/A')} ({risk.get('level', 'N/A')})"
                story.append(Paragraph(risk_item, normal_style))

        story.append(Spacer(1, 20))

        # 健康建议
        story.append(Paragraph('四、个性化健康建议', heading_style))

        recommendations = analysis_result.get("recommendations", [])

        if recommendations:
            for i, rec in enumerate(recommendations, 1):
                story.append(Paragraph(f"{i}. {rec.get('category', '建议')} ({rec.get('priority', '中')}优先级)",
                                     ParagraphStyle('CustomHeading2', parent=styles['Heading3'], fontSize=12)))
                story.append(Paragraph(rec.get("content", ""), normal_style))

                # 行动项
                action_items = rec.get("action_items", [])
                if action_items:
                    for action in action_items:
                        story.append(Paragraph(f"   ✓ {action}", normal_style))
                story.append(Spacer(1, 10))
        else:
            story.append(Paragraph("当前健康状况良好，建议继续保持健康生活方式，定期体检。", normal_style))

        story.append(Spacer(1, 20))

        # 分析摘要
        story.append(Paragraph('五、分析摘要', heading_style))
        story.append(Paragraph(analysis_result.get("analysis_summary", ""), normal_style))

        story.append(Spacer(1, 30))

        # 报告信息
        report_time = analysis_result.get("report_time", "N/A")
        story.append(Paragraph(f"报告生成时间: {report_time}",
                             ParagraphStyle('Footer', parent=styles['Normal'], alignment=2)))  # 右对齐

        # 生成PDF
        doc.build(story)

        return filepath

    def generate_html_report(self, analysis_result: Dict, template_name: str = "default.html", language: str = "zh-CN") -> str:
        """
        生成HTML格式健康报告

        Args:
            analysis_result: 分析结果
            template_name: 模板文件名
            language: 报告语言，可选 "zh-CN"（中文）, "en-US"（英文）

        Returns:
            str: 生成的报告文件路径
        """
        if not JINJA2_AVAILABLE:
            raise ImportError("jinja2未安装，无法生成HTML报告")

        # 检查模板文件
        template_path = os.path.join(self.template_dir, template_name)
        if not os.path.exists(template_path):
            # 创建默认模板
            self._create_default_html_template(template_path)

        # 加载模板
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()

        # 使用jinja2渲染
        template = jinja2.Template(template_content)
        html_content = template.render(**analysis_result)

        # 保存文件
        report_id = self.generate_report_id()
        filename = f"{report_id}.html"
        filepath = os.path.join(self.output_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)

        return filepath

    def _create_default_html_template(self, template_path: str):
        """创建默认HTML模板"""
        default_template = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>患者健康分析报告</title>
    <style>
        body {
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f8f9fa;
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid #007bff;
        }
        .header h1 {
            color: #007bff;
            margin-bottom: 10px;
        }
        .section {
            background-color: white;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .section h2 {
            color: #495057;
            border-left: 4px solid #007bff;
            padding-left: 10px;
            margin-top: 0;
        }
        .info-table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }
        .info-table th, .info-table td {
            border: 1px solid #dee2e6;
            padding: 12px;
            text-align: left;
        }
        .info-table th {
            background-color: #e9ecef;
            font-weight: bold;
        }
        .risk-level {
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: bold;
            margin: 5px 0;
        }
        .risk-low {
            background-color: #d4edda;
            color: #155724;
        }
        .risk-medium {
            background-color: #fff3cd;
            color: #856404;
        }
        .risk-high {
            background-color: #f8d7da;
            color: #721c24;
        }
        .recommendation {
            background-color: #f8f9fa;
            border-left: 4px solid #28a745;
            padding: 15px;
            margin: 10px 0;
        }
        .priority-high {
            border-left-color: #dc3545;
        }
        .priority-medium {
            border-left-color: #ffc107;
        }
        .footer {
            text-align: right;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #dee2e6;
            color: #6c757d;
            font-size: 0.9em;
        }
        .metric-item {
            margin: 10px 0;
            padding: 10px;
            background-color: #f8f9fa;
            border-radius: 4px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>患者健康分析报告</h1>
        <p>基于医疗数据的深度分析与评估</p>
    </div>

    <div class="section">
        <h2>一、患者基本信息</h2>
        <table class="info-table">
            <tr>
                <th>姓名</th>
                <td>{{ patient_info.name }}</td>
            </tr>
            <tr>
                <th>性别</th>
                <td>{{ patient_info.gender }}</td>
            </tr>
            <tr>
                <th>年龄</th>
                <td>{{ patient_info.age }}</td>
            </tr>
            <tr>
                <th>身高(cm)</th>
                <td>{{ patient_info.height }}</td>
            </tr>
            <tr>
                <th>体重(kg)</th>
                <td>{{ patient_info.weight }}</td>
            </tr>
        </table>
    </div>

    <div class="section">
        <h2>二、健康指标分析</h2>
        {% if basic_metrics.calculated_metrics %}
            {% if basic_metrics.calculated_metrics.bmi %}
            <div class="metric-item">
                <strong>BMI指数:</strong> {{ basic_metrics.calculated_metrics.bmi.bmi }} ({{ basic_metrics.calculated_metrics.bmi.category_cn }})
            </div>
            {% endif %}

            {% if basic_metrics.calculated_metrics.blood_pressure %}
            <div class="metric-item">
                <strong>血压:</strong> {{ basic_metrics.calculated_metrics.blood_pressure.systolic }}/{{ basic_metrics.calculated_metrics.blood_pressure.diastolic }} mmHg ({{ basic_metrics.calculated_metrics.blood_pressure.category_cn }})
            </div>
            {% endif %}

            {% if basic_metrics.calculated_metrics.blood_sugar %}
            <div class="metric-item">
                <strong>空腹血糖:</strong> {{ basic_metrics.calculated_metrics.blood_sugar.glucose }} mmol/L ({{ basic_metrics.calculated_metrics.blood_sugar.category_cn }})
            </div>
            {% endif %}
        {% endif %}
    </div>

    <div class="section">
        <h2>三、健康风险评估</h2>
        {% set risk_class = 'risk-high' if risk_assessment.risk_level in ['高危', '极高危'] else 'risk-medium' if risk_assessment.risk_level == '中危' else 'risk-low' %}
        <div class="risk-level {{ risk_class }}">
            总体风险等级: {{ risk_assessment.risk_level }}
        </div>

        {% if risk_assessment.risks %}
        <h3>具体风险项:</h3>
        <ul>
            {% for risk in risk_assessment.risks %}
            <li>{{ risk.type }}: {{ risk.description }} ({{ risk.level }})</li>
            {% endfor %}
        </ul>
        {% else %}
        <p>未发现明显的健康风险因素。</p>
        {% endif %}
    </div>

    <div class="section">
        <h2>四、个性化健康建议</h2>
        {% if recommendations %}
            {% for rec in recommendations %}
            <div class="recommendation {% if rec.priority == '高' %}priority-high{% elif rec.priority == '中' %}priority-medium{% endif %}">
                <h3>{{ rec.category }} ({{ rec.priority }}优先级)</h3>
                <p>{{ rec.content }}</p>
                {% if rec.action_items %}
                <h4>行动建议:</h4>
                <ul>
                    {% for action in rec.action_items %}
                    <li>{{ action }}</li>
                    {% endfor %}
                </ul>
                {% endif %}
            </div>
            {% endfor %}
        {% else %}
        <p>当前健康状况良好，建议继续保持健康生活方式，定期体检。</p>
        {% endif %}
    </div>

    <div class="section">
        <h2>五、分析摘要</h2>
        <p>{{ analysis_summary }}</p>
    </div>

    <div class="footer">
        报告生成时间: {{ report_time }}
    </div>
</body>
</html>"""

        with open(template_path, 'w', encoding='utf-8') as f:
            f.write(default_template)

    def generate_report(self, patient_data: Dict, health_data_list: List[Dict] = None,
                       format: str = "word", template: str = None, language: str = "zh-CN") -> Dict:
        """
        生成健康报告（主入口函数）

        Args:
            patient_data: 患者基本信息
            health_data_list: 历史健康数据列表（可选）
            format: 报告格式，可选 "word", "pdf", "html"
            template: 模板名称（可选）
            language: 报告语言，可选 "zh-CN"（中文）, "en-US"（英文）

        Returns:
            dict: 包含报告文件路径和分析结果
        """
        # 分析患者数据
        analysis_result = self.analyze_patient_data(patient_data, health_data_list, language)

        # 根据格式生成报告
        report_path = None
        if format.lower() == "word":
            report_path = self.generate_word_report(analysis_result, template, language)
        elif format.lower() == "pdf":
            report_path = self.generate_pdf_report(analysis_result, template, language)
        elif format.lower() == "html":
            report_path = self.generate_html_report(analysis_result, template or "default.html", language)
        else:
            raise ValueError(f"不支持的报告格式: {format}")

        return {
            "report_id": self.generate_report_id(),
            "report_path": report_path,
            "report_format": format,
            "analysis_result": analysis_result,
            "download_url": f"/reports/{os.path.basename(report_path)}"
        }


# 快速使用的函数
def generate_health_report(patient_data: Dict, health_data_list: List[Dict] = None,
                          format: str = "word", template: str = None, language: str = "zh-CN") -> Dict:
    """快速生成健康报告（对外接口）"""
    generator = HealthReportGenerator()
    return generator.generate_report(patient_data, health_data_list, format, template, language)


if __name__ == "__main__":
    # 测试代码
    test_patient_data = {
        "xingming": "测试患者",
        "xingbie": "男",
        "nianling": "45",
        "shengao": "175",
        "tizhong": "80",
        "xueyashousuoya": "135",
        "xueyashuzhangya": "85",
        "xuetangzhi": "6.5",
        "addtime": "2024-01-15 10:30:00",
    }

    test_health_data = [
        {
            "xueyashousuoya": "130",
            "xueyashuzhangya": "80",
            "xuetangzhi": "6.2",
            "tizhong": "82",
            "addtime": "2024-01-01 09:00:00",
        },
        {
            "xueyashousuoya": "135",
            "xueyashuzhangya": "85",
            "xuetangzhi": "6.5",
            "tizhong": "80",
            "addtime": "2024-01-15 10:30:00",
        },
    ]

    print("测试智能报告生成系统...")

    try:
        # 测试分析功能
        generator = HealthReportGenerator()
        analysis = generator.analyze_patient_data(test_patient_data, test_health_data)
        print("数据分析完成")
        print(f"风险等级: {analysis.get('risk_assessment', {}).get('risk_level', 'N/A')}")

        # 测试Word报告生成
        if WORD_AVAILABLE:
            result = generator.generate_report(test_patient_data, test_health_data, "word")
            print(f"Word报告生成成功: {result.get('report_path')}")

        # 测试PDF报告生成
        if PDF_AVAILABLE:
            result = generator.generate_report(test_patient_data, test_health_data, "pdf")
            print(f"PDF报告生成成功: {result.get('report_path')}")

        # 测试HTML报告生成
        if JINJA2_AVAILABLE:
            result = generator.generate_report(test_patient_data, test_health_data, "html")
            print(f"HTML报告生成成功: {result.get('report_path')}")

    except Exception as e:
        print(f"测试过程中发生错误: {str(e)}")
        import traceback
        traceback.print_exc()