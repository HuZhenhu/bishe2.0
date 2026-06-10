# coding:utf-8
"""
健康指标计算工具类
提供BMI、血压分级、血糖状态等基础健康指标计算功能
"""

__author__ = "ila"

import math
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Union


class HealthMetricsCalculator:
    """健康指标计算器"""

    @staticmethod
    def calculate_bmi(height_cm: float, weight_kg: float) -> Dict[str, Union[float, str]]:
        """
        计算BMI（身体质量指数）及分级

        Args:
            height_cm: 身高（厘米）
            weight_kg: 体重（公斤）

        Returns:
            dict: 包含BMI值和分级信息
        """
        if height_cm <= 0 or weight_kg <= 0:
            return {"bmi": 0, "category": "数据无效", "category_cn": "数据无效"}

        # 计算BMI：体重(kg) / 身高(m)^2
        height_m = height_cm / 100
        bmi = weight_kg / (height_m * height_m)
        bmi = round(bmi, 1)

        # 中国成人BMI标准
        if bmi < 18.5:
            category = "Underweight"
            category_cn = "体重过轻"
        elif 18.5 <= bmi < 24:
            category = "Normal"
            category_cn = "正常"
        elif 24 <= bmi < 28:
            category = "Overweight"
            category_cn = "超重"
        else:  # bmi >= 28
            category = "Obese"
            category_cn = "肥胖"

        return {
            "bmi": bmi,
            "category": category,
            "category_cn": category_cn,
            "ideal_weight_min": round(18.5 * height_m * height_m, 1),
            "ideal_weight_max": round(24 * height_m * height_m, 1),
        }

    @staticmethod
    def classify_blood_pressure(systolic: float, diastolic: float) -> Dict[str, Union[str, int]]:
        """
        血压分级（根据中国高血压防治指南）

        Args:
            systolic: 收缩压（mmHg）
            diastolic: 舒张压（mmHg）

        Returns:
            dict: 血压分级信息
        """
        if systolic <= 0 or diastolic <= 0:
            return {"category": "数据无效", "category_cn": "数据无效", "level": 0}

        # 中国高血压分级标准
        if systolic < 120 and diastolic < 80:
            category = "Normal"
            category_cn = "正常"
            level = 1
        elif (120 <= systolic < 130) and diastolic < 80:
            category = "Elevated"
            category_cn = "正常高值"
            level = 2
        elif (130 <= systolic < 140) or (80 <= diastolic < 90):
            category = "Hypertension Stage 1"
            category_cn = "高血压1级"
            level = 3
        elif (140 <= systolic < 160) or (90 <= diastolic < 100):
            category = "Hypertension Stage 2"
            category_cn = "高血压2级"
            level = 4
        elif systolic >= 160 or diastolic >= 100:
            category = "Hypertension Stage 3"
            category_cn = "高血压3级"
            level = 5
        elif systolic >= 140 and diastolic < 90:
            category = "Isolated Systolic Hypertension"
            category_cn = "单纯收缩期高血压"
            level = 4
        else:
            category = "Unclassified"
            category_cn = "未分类"
            level = 0

        # 判断是否高血压
        is_hypertensive = systolic >= 140 or diastolic >= 90

        return {
            "systolic": systolic,
            "diastolic": diastolic,
            "category": category,
            "category_cn": category_cn,
            "level": level,
            "is_hypertensive": is_hypertensive,
        }

    @staticmethod
    def classify_blood_sugar(fasting_glucose: float) -> Dict[str, Union[str, int]]:
        """
        空腹血糖分级（根据WHO标准）

        Args:
            fasting_glucose: 空腹血糖值（mmol/L）

        Returns:
            dict: 血糖分级信息
        """
        if fasting_glucose <= 0:
            return {"category": "数据无效", "category_cn": "数据无效", "level": 0}

        # 血糖分级标准（空腹）
        if fasting_glucose < 6.1:
            category = "Normal"
            category_cn = "正常"
            level = 1
        elif 6.1 <= fasting_glucose < 7.0:
            category = "Impaired Fasting Glucose"
            category_cn = "糖尿病前期"
            level = 2
        else:  # fasting_glucose >= 7.0
            category = "Diabetes"
            category_cn = "糖尿病"
            level = 3

        # 判断是否糖尿病
        is_diabetic = fasting_glucose >= 7.0

        return {
            "glucose": fasting_glucose,
            "category": category,
            "category_cn": category_cn,
            "level": level,
            "is_diabetic": is_diabetic,
            "target_range": "3.9-6.1 mmol/L",
        }

    @staticmethod
    def classify_blood_lipids(cholesterol: float, triglyceride: float, hdl: float) -> Dict[str, Union[str, float]]:
        """
        血脂分级

        Args:
            cholesterol: 总胆固醇（mg/dL）
            triglyceride: 甘油三酯（mg/dL）
            hdl: 高密度脂蛋白（mg/dL）

        Returns:
            dict: 血脂分级信息
        """
        results = {}

        # 总胆固醇分级
        if cholesterol < 200:
            chol_category = "Desirable"
            chol_category_cn = "合适"
        elif 200 <= cholesterol < 240:
            chol_category = "Borderline High"
            chol_category_cn = "边缘升高"
        else:
            chol_category = "High"
            chol_category_cn = "升高"

        # 甘油三酯分级
        if triglyceride < 150:
            tg_category = "Normal"
            tg_category_cn = "正常"
        elif 150 <= triglyceride < 200:
            tg_category = "Borderline High"
            tg_category_cn = "边缘升高"
        elif 200 <= triglyceride < 500:
            tg_category = "High"
            tg_category_cn = "升高"
        else:
            tg_category = "Very High"
            tg_category_cn = "重度升高"

        # HDL分级
        if hdl < 40:
            hdl_category = "Low"
            hdl_category_cn = "偏低"
        elif 40 <= hdl < 60:
            hdl_category = "Normal"
            hdl_category_cn = "正常"
        else:
            hdl_category = "High"
            hdl_category_cn = "偏高（有益）"

        # 计算非HDL胆固醇
        non_hdl = cholesterol - hdl if hdl else None

        return {
            "cholesterol": {
                "value": cholesterol,
                "category": chol_category,
                "category_cn": chol_category_cn,
                "target": "<200 mg/dL",
            },
            "triglyceride": {
                "value": triglyceride,
                "category": tg_category,
                "category_cn": tg_category_cn,
                "target": "<150 mg/dL",
            },
            "hdl": {
                "value": hdl,
                "category": hdl_category,
                "category_cn": hdl_category_cn,
                "target": ">40 mg/dL",
            },
            "non_hdl": non_hdl,
            "has_dyslipidemia": (cholesterol >= 240 or triglyceride >= 200 or hdl < 40),
        }

    @staticmethod
    def calculate_heart_rate_zones(age: int, resting_hr: int) -> Dict[str, Union[int, Dict]]:
        """
        计算心率区间（基于最大心率）

        Args:
            age: 年龄
            resting_hr: 静息心率

        Returns:
            dict: 心率区间信息
        """
        if age <= 0 or resting_hr <= 0:
            return {"error": "无效的年龄或心率数据"}

        # 计算最大心率（常用公式：220 - 年龄）
        max_hr = 220 - age

        # 计算储备心率
        hr_reserve = max_hr - resting_hr

        # 定义心率区间（百分比基于储备心率）
        zones = {
            "zone1": {  # 热身/恢复区
                "name": "热身/恢复区",
                "min": round(resting_hr + hr_reserve * 0.5),
                "max": round(resting_hr + hr_reserve * 0.6),
                "intensity": "低强度",
            },
            "zone2": {  # 脂肪燃烧区
                "name": "脂肪燃烧区",
                "min": round(resting_hr + hr_reserve * 0.6),
                "max": round(resting_hr + hr_reserve * 0.7),
                "intensity": "中等强度",
            },
            "zone3": {  # 有氧区
                "name": "有氧区",
                "min": round(resting_hr + hr_reserve * 0.7),
                "max": round(resting_hr + hr_reserve * 0.8),
                "intensity": "较高强度",
            },
            "zone4": {  # 无氧阈值区
                "name": "无氧阈值区",
                "min": round(resting_hr + hr_reserve * 0.8),
                "max": round(resting_hr + hr_reserve * 0.9),
                "intensity": "高强度",
            },
            "zone5": {  # 最大努力区
                "name": "最大努力区",
                "min": round(resting_hr + hr_reserve * 0.9),
                "max": max_hr,
                "intensity": "极限强度",
            },
        }

        return {
            "age": age,
            "resting_hr": resting_hr,
            "max_hr": max_hr,
            "hr_reserve": hr_reserve,
            "zones": zones,
            "target_hr_for_fat_burning": {
                "min": zones["zone2"]["min"],
                "max": zones["zone2"]["max"],
            },
            "target_hr_for_cardio": {
                "min": zones["zone3"]["min"],
                "max": zones["zone3"]["max"],
            },
        }

    @staticmethod
    def assess_metabolic_syndrome(metrics: Dict) -> Dict[str, Union[bool, int, str]]:
        """
        评估代谢综合征风险（根据IDF标准）

        Args:
            metrics: 包含以下指标的字典：
                - waist_circumference: 腰围（cm）
                - triglyceride: 甘油三酯（mg/dL）
                - hdl: HDL胆固醇（mg/dL）
                - blood_pressure: 血压（收缩压/舒张压）
                - fasting_glucose: 空腹血糖（mmol/L）

        Returns:
            dict: 代谢综合征评估结果
        """
        # 默认值处理
        waist = metrics.get("waist_circumference", 0)
        tg = metrics.get("triglyceride", 0)
        hdl = metrics.get("hdl", 0)
        bp = metrics.get("blood_pressure", {"systolic": 0, "diastolic": 0})
        glucose = metrics.get("fasting_glucose", 0)

        # 判断各项标准（亚洲人标准）
        criteria = {
            "central_obesity": waist >= 90,  # 男性≥90cm，女性≥80cm（简化处理）
            "high_tg": tg >= 150,
            "low_hdl": hdl < 40,
            "high_bp": bp.get("systolic", 0) >= 130 or bp.get("diastolic", 0) >= 85,
            "high_glucose": glucose >= 5.6,
        }

        # 满足的标准数量
        met_count = sum(1 for criterion in criteria.values() if criterion)

        # 判断是否患有代谢综合征（满足3项或以上）
        has_metabolic_syndrome = met_count >= 3

        return {
            "criteria": criteria,
            "met_criteria_count": met_count,
            "has_metabolic_syndrome": has_metabolic_syndrome,
            "risk_level": "高危" if has_metabolic_syndrome else ("中危" if met_count == 2 else "低危"),
        }

    @staticmethod
    def calculate_all_metrics(patient_data: Dict) -> Dict:
        """
        计算患者所有基础健康指标

        Args:
            patient_data: 患者健康数据字典，应包含：
                - shengao: 身高（cm）
                - tizhong: 体重（kg）
                - xueyashousuoya: 收缩压
                - xueyashuzhangya: 舒张压
                - xuetangzhi: 血糖值
                - 其他可选字段

        Returns:
            dict: 所有计算指标结果
        """
        results = {
            "basic_info": {},
            "calculated_metrics": {},
            "assessments": {},
            "summary": {},
        }

        try:
            # 1. BMI计算
            height = patient_data.get("shengao")
            weight = patient_data.get("tizhong")
            if height and weight:
                try:
                    height_float = float(height) if isinstance(height, str) else height
                    weight_float = float(weight) if isinstance(weight, str) else weight
                    results["calculated_metrics"]["bmi"] = HealthMetricsCalculator.calculate_bmi(
                        height_float, weight_float
                    )
                except (ValueError, TypeError):
                    results["calculated_metrics"]["bmi"] = {"error": "身高体重数据格式错误"}

            # 2. 血压分级
            systolic = patient_data.get("xueyashousuoya")
            diastolic = patient_data.get("xueyashuzhangya")
            if systolic and diastolic:
                try:
                    systolic_float = float(systolic) if isinstance(systolic, str) else systolic
                    diastolic_float = float(diastolic) if isinstance(diastolic, str) else diastolic
                    results["calculated_metrics"]["blood_pressure"] = HealthMetricsCalculator.classify_blood_pressure(
                        systolic_float, diastolic_float
                    )
                except (ValueError, TypeError):
                    results["calculated_metrics"]["blood_pressure"] = {"error": "血压数据格式错误"}

            # 3. 血糖分级
            glucose = patient_data.get("xuetangzhi")
            if glucose:
                try:
                    glucose_float = float(glucose) if isinstance(glucose, str) else glucose
                    results["calculated_metrics"]["blood_sugar"] = HealthMetricsCalculator.classify_blood_sugar(
                        glucose_float
                    )
                except (ValueError, TypeError):
                    results["calculated_metrics"]["blood_sugar"] = {"error": "血糖数据格式错误"}

            # 4. 基础信息提取
            results["basic_info"] = {
                "name": patient_data.get("xingming"),
                "gender": patient_data.get("xingbie"),
                "age": patient_data.get("nianling"),
                "height": height,
                "weight": weight,
                "recording_time": patient_data.get("addtime") or datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }

            # 5. 生成健康摘要
            summary = []
            risk_factors = []

            if "bmi" in results["calculated_metrics"] and not isinstance(results["calculated_metrics"]["bmi"], dict):
                bmi_info = results["calculated_metrics"]["bmi"]
                if bmi_info.get("category_cn") != "正常":
                    summary.append(f"BMI: {bmi_info.get('bmi')} ({bmi_info.get('category_cn')})")
                    if bmi_info.get("category_cn") in ["超重", "肥胖"]:
                        risk_factors.append("体重异常")

            if "blood_pressure" in results["calculated_metrics"] and not isinstance(results["calculated_metrics"]["blood_pressure"], dict):
                bp_info = results["calculated_metrics"]["blood_pressure"]
                if bp_info.get("is_hypertensive"):
                    summary.append(f"血压: {bp_info.get('systolic')}/{bp_info.get('diastolic')} ({bp_info.get('category_cn')})")
                    risk_factors.append("高血压")

            if "blood_sugar" in results["calculated_metrics"] and not isinstance(results["calculated_metrics"]["blood_sugar"], dict):
                bs_info = results["calculated_metrics"]["blood_sugar"]
                if bs_info.get("is_diabetic"):
                    summary.append(f"血糖: {bs_info.get('glucose')} ({bs_info.get('category_cn')})")
                    risk_factors.append("高血糖")

            results["summary"] = {
                "health_summary": "；".join(summary) if summary else "基础指标正常",
                "risk_factors": risk_factors,
                "has_risk_factors": len(risk_factors) > 0,
                "risk_level": "高危" if len(risk_factors) >= 2 else ("中危" if len(risk_factors) == 1 else "低危"),
            }

        except Exception as e:
            results["error"] = f"计算过程中发生错误: {str(e)}"

        return results


# 快速使用的函数
def calculate_patient_health_metrics(patient_data: Dict) -> Dict:
    """快速计算患者健康指标（对外接口）"""
    return HealthMetricsCalculator.calculate_all_metrics(patient_data)


if __name__ == "__main__":
    # 测试代码
    test_data = {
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

    result = calculate_patient_health_metrics(test_data)
    print("测试结果:")
    import json
    print(json.dumps(result, indent=2, ensure_ascii=False))