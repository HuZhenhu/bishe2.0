# coding:utf-8
__author__ = "ila"
from django.http import JsonResponse
from .models import jiankangshuju
from django.db.models import Avg
import traceback


normal_code = 0000
mes = type('MesObject', (object,), {
    'normal_code': 0000,
    'error_code': -1,
})()


def health_report_patient(request):
    '''
    获取患者健康报告摘要
    '''
    try:
        if request.method in ["POST", "GET"]:
            msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

            # 获取请求参数（从GET参数获取addtime）
            addtime_param = request.GET.get('addtime', '')

            # 获取当前用户信息
            from .models import yonghu
            tablename = request.session.get("tablename")
            current_user = request.session.get("params")

            # 构建查询
            query_filter = {}
            if tablename == 'yonghu' and current_user:
                login_name = current_user.get(yonghu.__loginUserColumn__, '')
                if login_name:
                    user_obj = yonghu.objects.filter(**{yonghu.__loginUserColumn__: login_name}).first()
                    if user_obj:
                        current_name = getattr(user_obj, 'yonghuxingming', '')
                        if current_name:
                            query_filter['xingming'] = current_name

            # 日期范围过滤
            if addtime_param and ',' in addtime_param:
                date_range = addtime_param.split(',')
                if len(date_range) == 2:
                    query_filter['addtime__gte'] = date_range[0]
                    query_filter['addtime__lte'] = date_range[1] + ' 23:59:59'

            # 查询健康数据
            health_data = jiankangshuju.objects.filter(**query_filter).order_by('-addtime')

            # 初始化各项指标状态
            indicators = {
                "bp": {"status": "normal", "value": None, "avg": None, "detail": ""},
                "bs": {"status": "normal", "value": None, "avg": None, "detail": ""},
                "hr": {"status": "normal", "value": None, "avg": None, "detail": ""},
                "chol": {"status": "normal", "value": None, "avg": None, "detail": ""},
                "weight": {"status": "normal", "value": None, "avg": None, "detail": ""}
            }

            if not health_data.exists():
                msg["data"] = {
                    "summary": "暂无健康数据记录，建议您定期记录健康数据，以便获得更准确的健康分析。",
                    "overall": {"level": "unknown", "score": 0, "desc": "数据不足"},
                    "suggestions": ["建议您定期测量血压、血糖、心率等指标，并记录在系统中，以便系统为您生成更准确的健康分析报告。"]
                }
                return JsonResponse(msg)

            record_count = health_data.count()

            # 血压分析
            bp_records = health_data.exclude(xueyashousuoya__isnull=True, xueyashuzhangya__isnull=True)
            if bp_records.exists():
                latest_bp = bp_records.first()
                bp_sys = int(latest_bp.xueyashousuoya)
                bp_dia = int(latest_bp.xueyashuzhangya)
                bp_avg_sys = bp_records.aggregate(avg=Avg('xueyashousuoya'))['avg']
                bp_avg_dia = bp_records.aggregate(avg=Avg('xueyashuzhangya'))['avg']
                indicators["bp"]["value"] = f"{bp_sys}/{bp_dia}"
                indicators["bp"]["avg"] = f"{bp_avg_sys:.0f}/{bp_avg_dia:.0f}"

                if bp_sys >= 180 or bp_dia >= 110:
                    indicators["bp"]["status"] = "danger"
                    indicators["bp"]["detail"] = f"血压重度偏高({bp_sys}/{bp_dia})"
                elif bp_sys >= 140 or bp_dia >= 90:
                    indicators["bp"]["status"] = "warning"
                    indicators["bp"]["detail"] = f"血压偏高({bp_sys}/{bp_dia})"
                elif bp_sys < 90 or bp_dia < 60:
                    indicators["bp"]["status"] = "low"
                    indicators["bp"]["detail"] = f"血压偏低({bp_sys}/{bp_dia})"
                else:
                    indicators["bp"]["detail"] = f"血压正常({bp_sys}/{bp_dia})"

            # 血糖分析
            bs_records = health_data.exclude(xuetangzhi__isnull=True)
            if bs_records.exists():
                latest_bs = float(bs_records.first().xuetangzhi)
                bs_avg = bs_records.aggregate(avg=Avg('xuetangzhi'))['avg']
                indicators["bs"]["value"] = f"{latest_bs:.1f}"
                indicators["bs"]["avg"] = f"{bs_avg:.1f}"

                if latest_bs >= 11.1:
                    indicators["bs"]["status"] = "danger"
                    indicators["bs"]["detail"] = f"血糖重度偏高({latest_bs:.1f})"
                elif latest_bs >= 7.0:
                    indicators["bs"]["status"] = "warning"
                    indicators["bs"]["detail"] = f"血糖偏高({latest_bs:.1f})"
                elif latest_bs < 3.9:
                    indicators["bs"]["status"] = "low"
                    indicators["bs"]["detail"] = f"血糖偏低({latest_bs:.1f})"
                else:
                    indicators["bs"]["detail"] = f"血糖正常({latest_bs:.1f})"

            # 心率分析
            hr_records = health_data.exclude(xinlv__isnull=True)
            if hr_records.exists():
                latest_hr = float(hr_records.first().xinlv)
                hr_avg = hr_records.aggregate(avg=Avg('xinlv'))['avg']
                indicators["hr"]["value"] = f"{latest_hr:.0f}"
                indicators["hr"]["avg"] = f"{hr_avg:.0f}"

                if latest_hr > 120:
                    indicators["hr"]["status"] = "danger"
                    indicators["hr"]["detail"] = f"心率重度偏快({latest_hr:.0f})"
                elif latest_hr > 100:
                    indicators["hr"]["status"] = "warning"
                    indicators["hr"]["detail"] = f"心率偏快({latest_hr:.0f})"
                elif latest_hr < 50:
                    indicators["hr"]["status"] = "danger"
                    indicators["hr"]["detail"] = f"心率过缓({latest_hr:.0f})"
                elif latest_hr < 60:
                    indicators["hr"]["status"] = "low"
                    indicators["hr"]["detail"] = f"心率偏缓({latest_hr:.0f})"
                else:
                    indicators["hr"]["detail"] = f"心率正常({latest_hr:.0f})"

            # 胆固醇分析
            chol_records = health_data.exclude(danguchun__isnull=True)
            if chol_records.exists():
                latest_chol = float(chol_records.first().danguchun)
                chol_avg = chol_records.aggregate(avg=Avg('danguchun'))['avg']
                indicators["chol"]["value"] = f"{latest_chol:.1f}"
                indicators["chol"]["avg"] = f"{chol_avg:.1f}"

                if latest_chol >= 240:
                    indicators["chol"]["status"] = "danger"
                    indicators["chol"]["detail"] = f"胆固醇重度偏高({latest_chol:.1f})"
                elif latest_chol >= 200:
                    indicators["chol"]["status"] = "warning"
                    indicators["chol"]["detail"] = f"胆固醇偏高({latest_chol:.1f})"
                else:
                    indicators["chol"]["detail"] = f"胆固醇正常({latest_chol:.1f})"

            # 体重分析
            weight_records = health_data.exclude(tizhong__isnull=True)
            if weight_records.count() > 1:
                oldest_weight = float(weight_records.order_by('addtime').first().tizhong)
                latest_weight = float(weight_records.order_by('-addtime').first().tizhong)
                weight_change = latest_weight - oldest_weight
                indicators["weight"]["value"] = f"{latest_weight:.1f}"
                indicators["weight"]["avg"] = f"{(oldest_weight + latest_weight) / 2:.1f}"

                if weight_change > 5:
                    indicators["weight"]["status"] = "warning"
                    indicators["weight"]["detail"] = f"体重增加较多({weight_change:.1f}kg)"
                elif weight_change > 2:
                    indicators["weight"]["status"] = "low"
                    indicators["weight"]["detail"] = f"体重略有增加({weight_change:.1f}kg)"
                elif weight_change < -5:
                    indicators["weight"]["status"] = "warning"
                    indicators["weight"]["detail"] = f"体重下降较多({abs(weight_change):.1f}kg)"
                elif weight_change < -2:
                    indicators["weight"]["status"] = "low"
                    indicators["weight"]["detail"] = f"体重略有下降({abs(weight_change):.1f}kg)"
                else:
                    indicators["weight"]["detail"] = f"体重基本稳定({latest_weight:.1f}kg)"

            # 整体评估
            score = 100
            danger_count = 0
            warning_count = 0

            for key, ind in indicators.items():
                if ind["status"] == "danger":
                    score -= 30
                    danger_count += 1
                elif ind["status"] == "warning":
                    score -= 15
                    warning_count += 1
                elif ind["status"] == "low":
                    score -= 10

            score = max(0, min(100, score))

            if danger_count >= 2:
                overall_level = "danger"
                overall_desc = "多项指标重度异常，健康状况需要立即关注"
            elif danger_count == 1:
                overall_level = "warning"
                overall_desc = "部分指标异常，建议尽快就医检查"
            elif warning_count >= 2:
                overall_level = "caution"
                overall_desc = "多项指标偏常，需要注意调整生活习惯"
            elif warning_count == 1:
                overall_level = "good"
                overall_desc = "个别指标略高，保持关注即可"
            else:
                overall_level = "excellent"
                overall_desc = "各项指标正常，健康状况良好"

            # 生成摘要
            summary_parts = [f"共记录 {record_count} 条健康数据"]
            for key, ind in indicators.items():
                if ind["detail"]:
                    summary_parts.append(ind["detail"])
            summary_parts.append(overall_desc)
            summary_text = "。".join(summary_parts) + "。"

            # 生成建议
            suggestions = []

            if danger_count >= 2:
                suggestions.append("⚠️ 检测到多项重度异常指标，建议立即就医进行全面检查，避免病情恶化。")
            elif danger_count == 1:
                suggestions.append("⚠️ 检测到重度异常指标，建议尽快到医院进行详细检查。")

            if indicators["bp"]["status"] == "danger":
                suggestions.append("血压重度偏高，建议立即就医，严格限制盐分摄入，避免情绪激动，按医嘱服用降压药物。")
            elif indicators["bp"]["status"] == "warning":
                suggestions.append("血压偏高，建议减少腌制食品和高盐食物摄入，保持规律作息，适量进行有氧运动如散步、慢跑。")
            elif indicators["bp"]["status"] == "low":
                suggestions.append("血压偏低，建议加强营养摄入，适量增加有氧运动，起床时动作缓慢，避免突然站立。")

            if indicators["bs"]["status"] == "danger":
                suggestions.append("血糖重度偏高，需警惕糖尿病急性并发症，立即就医并按医嘱控制饮食和用药。")
            elif indicators["bs"]["status"] == "warning":
                suggestions.append("血糖偏高，建议减少甜食和精制碳水化合物摄入，多吃蔬菜和粗粮，按时进餐，避免暴饮暴食。")
            elif indicators["bs"]["status"] == "low":
                suggestions.append("血糖偏低，建议规律饮食，随身携带糖果或饼干，若出现头晕乏力可及时补充糖分。")

            if indicators["hr"]["status"] == "danger":
                suggestions.append("心率异常，建议尽快就医检查，排除心脏疾病，避免剧烈运动和情绪波动。")
            elif indicators["hr"]["status"] == "warning":
                suggestions.append("心率偏快，建议避免咖啡、浓茶等刺激性饮品，保持充足睡眠，适度进行放松训练。")
            elif indicators["hr"]["status"] == "low":
                suggestions.append("心率偏缓，若无头晕乏力等症状可继续观察，如有不适建议就医检查。")

            if indicators["chol"]["status"] == "danger":
                suggestions.append("胆固醇重度偏高，需警惕心血管疾病风险，建议就医并调整饮食结构。")
            elif indicators["chol"]["status"] == "warning":
                suggestions.append("胆固醇偏高，建议减少动物内脏、蛋黄等高胆固醇食物摄入，多吃深海鱼类和蔬菜水果。")

            if indicators["weight"]["status"] == "warning":
                suggestions.append("体重变化较大，建议调整饮食结构，增加运动量，将体重控制在健康范围内。")

            if indicators["bp"]["status"] != "normal" and indicators["bs"]["status"] != "normal":
                suggestions.append("检测到血压和血糖同时异常，这是心血管疾病的高危因素，需特别注意综合管理。")

            if indicators["bp"]["status"] != "normal" and indicators["chol"]["status"] != "normal":
                suggestions.append("血压和胆固醇同时异常，心血管风险较高，建议调整生活方式并密切监测。")

            if not suggestions:
                if overall_level == "excellent":
                    suggestions.append("✓ 各项指标均处于正常范围，请继续保持健康的生活方式：规律作息、均衡饮食、适量运动。")
                else:
                    suggestions.append("请继续保持健康的生活方式：规律作息、均衡饮食（少盐少糖少油）、适量运动、保持良好心态。")

            suggestions = suggestions[:5]

            msg["data"] = {
                "summary": summary_text,
                "overall": {
                    "level": overall_level,
                    "score": score,
                    "desc": overall_desc
                },
                "indicators": indicators,
                "suggestions": suggestions
            }
            return JsonResponse(msg)

        return JsonResponse({"code": -1, "msg": "不支持的请求方法"})

    except Exception as e:
        import sys
        exc_type, exc_obj, exc_tb = sys.exc_info()
        error_msg = f"Error: {str(e)}, Line: {exc_tb.tb_lineno if exc_tb else 'unknown'}"
        print(f"health_report_api error: {error_msg}")
        traceback.print_exc()
        return JsonResponse({"code": 500, "msg": f"服务器错误: {str(e)}"})
