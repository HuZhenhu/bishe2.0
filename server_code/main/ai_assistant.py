# coding:utf-8
"""
AI辅助诊断建议模块
基于健康数据分析结果，生成医疗建议，支持医生修改和保存
"""

__author__ = "ila"

import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Union, Any
import hashlib

# 导入现有健康分析模块
from .health_metrics import HealthMetricsCalculator, calculate_patient_health_metrics
from .health_analytics import HealthDataAnalyzer, analyze_health_trends_advanced


class AIHealthAssistant:
    """AI健康助手：生成医疗建议和诊断辅助"""

    def __init__(self):
        """初始化AI助手"""
        self.metrics_calculator = HealthMetricsCalculator()
        self.health_analyzer = HealthDataAnalyzer()
        self.logger = logging.getLogger(__name__)

        # 医疗知识库：指标正常范围和异常处理建议
        self.medical_knowledge_base = {
            "blood_pressure": {
                "normal_range": {"systolic_min": 90, "systolic_max": 120,
                                "diastolic_min": 60, "diastolic_max": 80},
                "hypertension_stage1": {"systolic_min": 130, "systolic_max": 139,
                                       "diastolic_min": 80, "diastolic_max": 89},
                "hypertension_stage2": {"systolic_min": 140, "systolic_max": 159,
                                       "diastolic_min": 90, "diastolic_max": 99},
                "hypertension_stage3": {"systolic_min": 160, "systolic_max": 179,
                                       "diastolic_min": 100, "diastolic_max": 109},
                "recommendations": {
                    "normal": "血压正常，继续保持健康生活方式。",
                    "elevated": "血压处于正常高值，建议定期监测，注意饮食和运动。",
                    "stage1": "高血压1级，建议低盐饮食、规律运动、定期监测，必要时就医。",
                    "stage2": "高血压2级，建议就医评估，可能需要药物治疗。",
                    "stage3": "高血压3级，建议立即就医，可能需要联合药物治疗。"
                }
            },
            "blood_sugar": {
                "normal_range": {"fasting_min": 3.9, "fasting_max": 6.1},
                "prediabetes": {"fasting_min": 6.1, "fasting_max": 7.0},
                "diabetes": {"fasting_min": 7.0, "fasting_max": None},
                "recommendations": {
                    "normal": "血糖正常，继续保持健康饮食和规律运动。",
                    "prediabetes": "糖尿病前期，建议控制碳水化合物摄入，增加运动，定期监测血糖。",
                    "diabetes": "糖尿病诊断标准，建议就医评估，可能需要药物治疗和饮食管理。"
                }
            },
            "bmi": {
                "normal_range": {"min": 18.5, "max": 24},
                "underweight": {"max": 18.5},
                "overweight": {"min": 24, "max": 28},
                "obese": {"min": 28},
                "recommendations": {
                    "underweight": "体重过轻，建议增加营养摄入，适当增加体重。",
                    "normal": "体重正常，继续保持健康生活方式。",
                    "overweight": "超重，建议控制饮食，增加运动，减少体重。",
                    "obese": "肥胖，建议制定减重计划，可能需要专业指导。"
                }
            },
            "cholesterol": {
                "normal_range": {"total_max": 200},
                "borderline_high": {"total_min": 200, "total_max": 239},
                "high": {"total_min": 240},
                "recommendations": {
                    "normal": "胆固醇正常，继续保持低脂饮食。",
                    "borderline_high": "胆固醇边缘升高，建议减少饱和脂肪摄入，增加运动。",
                    "high": "高胆固醇，建议就医评估，可能需要药物治疗。"
                }
            },
            "heart_rate": {
                "normal_range": {"min": 60, "max": 100},
                "bradycardia": {"max": 60},
                "tachycardia": {"min": 100},
                "recommendations": {
                    "normal": "心率正常，继续保持。",
                    "bradycardia": "心率过缓，建议就医检查心脏功能。",
                    "tachycardia": "心率过快，建议减少咖啡因摄入，控制压力，必要时就医。"
                }
            }
        }

        # 组合症状建议模板
        self.combined_symptom_templates = [
            {
                "conditions": ["hypertension", "obesity"],
                "recommendation": "高血压合并肥胖，建议低盐低脂饮食，规律有氧运动，监测血压和体重。",
                "priority": "高"
            },
            {
                "conditions": ["diabetes", "hypertension"],
                "recommendation": "糖尿病合并高血压，需严格控制血糖和血压，定期监测，遵医嘱用药。",
                "priority": "高"
            },
            {
                "conditions": ["high_cholesterol", "obesity"],
                "recommendation": "高胆固醇合并肥胖，建议低脂饮食，增加运动，定期检查血脂。",
                "priority": "中"
            },
            {
                "conditions": ["prediabetes", "overweight"],
                "recommendation": "糖尿病前期合并超重，建议减重5-10%，控制碳水化合物摄入，增加运动。",
                "priority": "中"
            }
        ]

    def generate_health_recommendations(self, patient_data: Dict,
                                      health_metrics: Dict = None,
                                      trend_analysis: Dict = None) -> Dict:
        """
        生成综合健康建议

        Args:
            patient_data: 患者基本数据
            health_metrics: 健康指标计算结果（可选）
            trend_analysis: 趋势分析结果（可选）

        Returns:
            dict: 包含建议、优先级和行动项
        """
        recommendations = {
            "summary": "",
            "recommendations": [],
            "priority_level": "低",
            "actions": [],
            "medical_conditions": []
        }

        try:
            # 1. 计算健康指标（如果未提供）
            if health_metrics is None:
                health_metrics = calculate_patient_health_metrics(patient_data)

            # 2. 分析趋势（如果有历史数据）
            if trend_analysis is None and "historical_data" in patient_data:
                trend_analysis = self.health_analyzer.analyze_patient_trends_advanced(
                    patient_data.get("historical_data", [])
                )

            # 3. 识别医疗状况
            medical_conditions = self._identify_medical_conditions(health_metrics, trend_analysis)
            recommendations["medical_conditions"] = medical_conditions

            # 4. 生成基于状况的建议
            condition_recommendations = self._generate_condition_recommendations(medical_conditions)
            recommendations["recommendations"].extend(condition_recommendations)

            # 5. 生成基于趋势的建议
            if trend_analysis and "trend_analysis" in trend_analysis:
                trend_recommendations = self._generate_trend_recommendations(trend_analysis)
                recommendations["recommendations"].extend(trend_recommendations)

            # 6. 生成组合症状建议
            combined_recommendations = self._generate_combined_recommendations(medical_conditions)
            recommendations["recommendations"].extend(combined_recommendations)

            # 7. 确定优先级
            recommendations["priority_level"] = self._determine_priority_level(recommendations["recommendations"])

            # 8. 生成行动项
            recommendations["actions"] = self._generate_actions(recommendations["recommendations"])

            # 9. 生成摘要
            recommendations["summary"] = self._generate_recommendation_summary(recommendations)

            return recommendations

        except Exception as e:
            self.logger.error(f"生成健康建议失败: {str(e)}")
            return {
                "summary": "生成建议时发生错误",
                "recommendations": [{"category": "系统错误", "content": "无法生成建议，请稍后重试", "priority": "低"}],
                "priority_level": "低",
                "actions": [],
                "medical_conditions": [],
                "error": str(e)
            }

    def _identify_medical_conditions(self, health_metrics: Dict,
                                   trend_analysis: Dict = None) -> List[Dict]:
        """识别医疗状况"""
        conditions = []

        # 从健康指标中提取计算后的指标
        calc_metrics = health_metrics.get("calculated_metrics", {})

        # 检查血压状况
        bp_info = calc_metrics.get("blood_pressure", {})
        if isinstance(bp_info, dict):
            if bp_info.get("is_hypertensive", False):
                level = bp_info.get("level", 0)
                condition_name = f"高血压{level}级" if level > 0 else "高血压"
                conditions.append({
                    "condition": "hypertension",
                    "name": condition_name,
                    "level": level,
                    "details": bp_info
                })

        # 检查血糖状况
        bs_info = calc_metrics.get("blood_sugar", {})
        if isinstance(bs_info, dict):
            category = bs_info.get("category_cn", "")
            if category == "糖尿病":
                conditions.append({
                    "condition": "diabetes",
                    "name": "糖尿病",
                    "level": 3,
                    "details": bs_info
                })
            elif category == "糖尿病前期":
                conditions.append({
                    "condition": "prediabetes",
                    "name": "糖尿病前期",
                    "level": 2,
                    "details": bs_info
                })

        # 检查BMI状况
        bmi_info = calc_metrics.get("bmi", {})
        if isinstance(bmi_info, dict):
            category = bmi_info.get("category_cn", "")
            if category == "肥胖":
                conditions.append({
                    "condition": "obesity",
                    "name": "肥胖",
                    "level": 3,
                    "details": bmi_info
                })
            elif category == "超重":
                conditions.append({
                    "condition": "overweight",
                    "name": "超重",
                    "level": 2,
                    "details": bmi_info
                })
            elif category == "体重过轻":
                conditions.append({
                    "condition": "underweight",
                    "name": "体重过轻",
                    "level": 1,
                    "details": bmi_info
                })

        # 检查胆固醇
        cholesterol = health_metrics.get("raw_data", {}).get("danguchun")
        if cholesterol:
            try:
                chol_value = float(cholesterol)
                if chol_value >= 240:
                    conditions.append({
                        "condition": "high_cholesterol",
                        "name": "高胆固醇",
                        "level": 3,
                        "details": {"value": chol_value}
                    })
                elif chol_value >= 200:
                    conditions.append({
                        "condition": "borderline_cholesterol",
                        "name": "胆固醇边缘升高",
                        "level": 2,
                        "details": {"value": chol_value}
                    })
            except (ValueError, TypeError):
                pass

        # 检查心率
        heart_rate = health_metrics.get("raw_data", {}).get("xinlv")
        if heart_rate:
            try:
                hr_value = float(heart_rate)
                if hr_value < 60:
                    conditions.append({
                        "condition": "bradycardia",
                        "name": "心动过缓",
                        "level": 2,
                        "details": {"value": hr_value}
                    })
                elif hr_value > 100:
                    conditions.append({
                        "condition": "tachycardia",
                        "name": "心动过速",
                        "level": 2,
                        "details": {"value": hr_value}
                    })
            except (ValueError, TypeError):
                pass

        # 检查趋势异常
        if trend_analysis and "trend_analysis" in trend_analysis:
            trend_results = trend_analysis["trend_analysis"]
            for metric, analysis in trend_results.items():
                category = analysis.get("trend_category", "")
                if "快速" in category:
                    conditions.append({
                        "condition": f"rapid_{metric}_change",
                        "name": f"{metric}快速变化",
                        "level": 2,
                        "details": analysis
                    })

        return conditions

    def _generate_condition_recommendations(self, conditions: List[Dict]) -> List[Dict]:
        """基于医疗状况生成建议"""
        recommendations = []

        for condition in conditions:
            cond_type = condition["condition"]
            cond_name = condition["name"]
            cond_level = condition.get("level", 1)

            # 根据条件类型获取建议
            recommendation = self._get_condition_recommendation(cond_type, condition["details"])

            if recommendation:
                recommendations.append({
                    "category": cond_name,
                    "content": recommendation,
                    "priority": "高" if cond_level >= 3 else "中" if cond_level >= 2 else "低",
                    "condition_type": cond_type,
                    "condition_level": cond_level
                })

        return recommendations

    def _get_condition_recommendation(self, condition_type: str, details: Dict) -> str:
        """获取特定条件的建议"""
        recommendation_map = {
            "hypertension": "血压偏高，建议低盐饮食（每日<6g），规律有氧运动（每周150分钟），定期监测血压。如持续偏高，建议就医评估。",
            "diabetes": "血糖异常，建议控制碳水化合物摄入，增加膳食纤维，规律运动，定期监测血糖。建议就医进行糖尿病管理。",
            "prediabetes": "糖尿病前期，建议减重5-10%，增加运动，控制饮食，每3-6个月复查血糖。",
            "obesity": "肥胖，建议制定减重计划（每周减重0.5-1kg），控制总热量摄入，增加有氧和力量训练。",
            "overweight": "超重，建议控制饮食，增加运动，目标减重5-10%。",
            "underweight": "体重过轻，建议增加营养摄入，适当增加体重至正常范围。",
            "high_cholesterol": "高胆固醇，建议减少饱和脂肪和反式脂肪摄入，增加可溶性纤维，定期检查血脂。",
            "borderline_cholesterol": "胆固醇边缘升高，建议调整饮食结构，增加运动，3-6个月后复查。",
            "bradycardia": "心率过缓，建议就医检查心脏功能，排除病态窦房结综合征等疾病。",
            "tachycardia": "心率过快，建议减少咖啡因和酒精摄入，控制压力，必要时就医检查。",
            "rapid_blood_pressure_systolic_change": "收缩压快速变化，建议密切监测血压，记录血压日记，就医评估原因。",
            "rapid_blood_sugar_change": "血糖快速变化，建议增加血糖监测频率，调整饮食和药物，就医咨询。",
            "rapid_bmi_change": "体重快速变化，建议评估饮食和运动情况，排除其他疾病影响。"
        }

        # 根据详情定制建议
        base_recommendation = recommendation_map.get(condition_type, "建议关注此指标，定期监测，必要时就医。")

        # 高血压分级建议
        if condition_type == "hypertension" and "level" in details:
            level = details["level"]
            if level >= 4:
                base_recommendation = "高血压2-3级，建议立即就医，可能需要药物治疗，配合生活方式干预。"
            elif level == 3:
                base_recommendation = "高血压1级，建议生活方式干预3-6个月，如无效需就医考虑药物治疗。"

        # 肥胖程度建议
        if condition_type == "obesity" and "bmi" in details:
            bmi = details.get("bmi", 0)
            if bmi >= 30:
                base_recommendation = "重度肥胖，建议制定综合减重计划，可能需要医疗干预和营养指导。"

        return base_recommendation

    def _generate_trend_recommendations(self, trend_analysis: Dict) -> List[Dict]:
        """基于趋势分析生成建议"""
        recommendations = []

        trend_results = trend_analysis.get("trend_analysis", {})
        health_score = trend_analysis.get("health_score", {})

        # 检查健康评分
        score = health_score.get("score", 0)
        if score < 40:
            recommendations.append({
                "category": "综合健康",
                "content": f"综合健康评分较低({score}分)，建议进行全面健康评估和生活方式干预。",
                "priority": "高"
            })
        elif score < 60:
            recommendations.append({
                "category": "综合健康",
                "content": f"综合健康评分一般({score}分)，建议关注主要健康问题，改善生活方式。",
                "priority": "中"
            })

        # 检查主要趋势
        for metric, analysis in trend_results.items():
            direction = analysis.get("direction", "")
            category = analysis.get("trend_category", "")

            if direction != "稳定":
                metric_name_map = {
                    "blood_pressure_systolic": "收缩压",
                    "blood_pressure_diastolic": "舒张压",
                    "blood_sugar": "血糖",
                    "bmi": "体重指数",
                    "heart_rate": "心率",
                    "cholesterol": "胆固醇"
                }

                metric_name = metric_name_map.get(metric, metric)
                trend_desc = f"{metric_name}{direction}({category})"

                priority = "中"
                if "快速" in category:
                    priority = "高"

                recommendations.append({
                    "category": f"{metric_name}趋势",
                    "content": f"{trend_desc}，建议关注并采取相应措施。",
                    "priority": priority
                })

        return recommendations

    def _generate_combined_recommendations(self, conditions: List[Dict]) -> List[Dict]:
        """生成组合症状建议"""
        recommendations = []

        # 提取条件类型列表
        condition_types = [cond["condition"] for cond in conditions]

        # 匹配组合模板
        for template in self.combined_symptom_templates:
            template_conditions = template["conditions"]

            # 检查是否满足所有条件
            if all(cond in condition_types for cond in template_conditions):
                recommendations.append({
                    "category": "组合症状管理",
                    "content": template["recommendation"],
                    "priority": template["priority"]
                })

        return recommendations

    def _determine_priority_level(self, recommendations: List[Dict]) -> str:
        """确定总体优先级"""
        if not recommendations:
            return "低"

        # 检查是否有高优先级建议
        high_priority_count = sum(1 for rec in recommendations if rec.get("priority") == "高")
        medium_priority_count = sum(1 for rec in recommendations if rec.get("priority") == "中")

        if high_priority_count > 0:
            return "高"
        elif medium_priority_count > 0:
            return "中"
        else:
            return "低"

    def _generate_actions(self, recommendations: List[Dict]) -> List[str]:
        """生成具体的行动项"""
        actions = []

        # 基础行动项
        actions.append("定期监测关键健康指标")

        # 根据建议生成行动项
        for rec in recommendations:
            if rec.get("priority") in ["高", "中"]:
                category = rec.get("category", "")

                if "血压" in category:
                    actions.append("每日测量血压并记录")
                    actions.append("低盐饮食（每日<6g）")
                elif "血糖" in category:
                    actions.append("定期监测血糖")
                    actions.append("控制碳水化合物摄入")
                elif "体重" in category or "肥胖" in category or "超重" in category:
                    actions.append("每周测量体重")
                    actions.append("控制总热量摄入")
                    actions.append("增加有氧运动")
                elif "胆固醇" in category:
                    actions.append("低脂饮食")
                    actions.append("定期检查血脂")

        # 去重
        return list(dict.fromkeys(actions))

    def _generate_recommendation_summary(self, recommendations: Dict) -> str:
        """生成建议摘要"""
        if not recommendations["recommendations"]:
            return "患者健康状况良好，无特殊建议。"

        # 统计建议
        high_recs = [r for r in recommendations["recommendations"] if r.get("priority") == "高"]
        medium_recs = [r for r in recommendations["recommendations"] if r.get("priority") == "中"]

        summary_parts = []

        if high_recs:
            summary_parts.append(f"发现{len(high_recs)}项高风险问题")

        if medium_recs:
            summary_parts.append(f"{len(medium_recs)}项中风险问题")

        if summary_parts:
            summary = f"共发现{len(recommendations['recommendations'])}项健康建议，" + "，".join(summary_parts) + "。"

            # 添加主要问题
            if high_recs:
                main_issues = [r["category"] for r in high_recs[:2]]
                summary += f"主要问题：{'、'.join(main_issues)}。"
        else:
            summary = f"共发现{len(recommendations['recommendations'])}项低风险建议，建议继续保持健康生活方式。"

        return summary

    def save_doctor_modified_recommendations(self, patient_id: str,
                                          original_recommendations: Dict,
                                          modified_recommendations: Dict,
                                          doctor_id: str = None) -> Dict:
        """
        保存医生修改后的建议

        Args:
            patient_id: 患者ID
            original_recommendations: 原始AI建议
            modified_recommendations: 医生修改后的建议
            doctor_id: 医生ID（可选）

        Returns:
            dict: 保存结果
        """
        try:
            # 生成修改记录
            modification_record = {
                "patient_id": patient_id,
                "doctor_id": doctor_id,
                "original_recommendations": original_recommendations,
                "modified_recommendations": modified_recommendations,
                "modification_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "modification_hash": hashlib.md5(
                    json.dumps(modified_recommendations, sort_keys=True).encode()
                ).hexdigest()[:16]
            }

            # 这里应该将记录保存到数据库
            # 暂时返回成功信息
            return {
                "success": True,
                "message": "建议修改已保存",
                "modification_id": modification_record["modification_hash"],
                "record": modification_record
            }

        except Exception as e:
            self.logger.error(f"保存医生修改建议失败: {str(e)}")
            return {
                "success": False,
                "message": f"保存失败: {str(e)}",
                "error": str(e)
            }

    def get_patient_recommendation_history(self, patient_id: str,
                                         limit: int = 10) -> Dict:
        """
        获取患者的建议历史

        Args:
            patient_id: 患者ID
            limit: 返回记录数量限制

        Returns:
            dict: 建议历史记录
        """
        # 这里应该从数据库查询历史记录
        # 暂时返回空列表
        return {
            "patient_id": patient_id,
            "recommendation_history": [],
            "count": 0,
            "message": "历史记录功能待实现"
        }


# 快速使用的函数
def generate_ai_health_recommendations(patient_data: Dict,
                                     health_metrics: Dict = None,
                                     trend_analysis: Dict = None) -> Dict:
    """快速生成AI健康建议"""
    assistant = AIHealthAssistant()
    return assistant.generate_health_recommendations(patient_data, health_metrics, trend_analysis)


def save_doctor_modifications(patient_id: str,
                            original_recommendations: Dict,
                            modified_recommendations: Dict,
                            doctor_id: str = None) -> Dict:
    """快速保存医生修改"""
    assistant = AIHealthAssistant()
    return assistant.save_doctor_modified_recommendations(
        patient_id, original_recommendations, modified_recommendations, doctor_id
    )


if __name__ == "__main__":
    # 测试代码
    print("测试AI健康助手...")

    # 测试患者数据
    test_patient = {
        "yonghuzhanghao": "test001",
        "xingming": "测试患者",
        "xingbie": "男",
        "nianling": "45",
        "shengao": "175",
        "tizhong": "90",
        "xueyashousuoya": "150",
        "xueyashuzhangya": "95",
        "xuetangzhi": "7.5",
        "xinlv": "85",
        "danguchun": "220"
    }

    # 生成建议
    assistant = AIHealthAssistant()
    recommendations = assistant.generate_health_recommendations(test_patient)

    print("\nAI健康建议结果:")
    print(f"摘要: {recommendations['summary']}")
    print(f"优先级: {recommendations['priority_level']}")
    print(f"行动项: {recommendations['actions']}")

    print("\n具体建议:")
    for i, rec in enumerate(recommendations['recommendations'], 1):
        print(f"{i}. [{rec['priority']}] {rec['category']}: {rec['content']}")

    print("\n测试完成!")