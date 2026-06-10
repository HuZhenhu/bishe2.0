import os, django, random, datetime
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
django.setup()
from main.models import jiankangshuju, jiankangbaogao

# 清理旧的演示数据
old_huanzhes = [f"P{i:03d}" for i in range(1, 11)]
jiankangshuju.objects.filter(huanzhe__in=old_huanzhes).delete()
jiankangbaogao.objects.filter(yonghuzhanghao__in=old_huanzhes).delete()
jiankangbaogao.objects.filter(zhanghao__in=['2','3','4','5']).delete()
print("已清理旧数据")

start_date = datetime.date(2026, 4, 23)
end_date = datetime.date(2026, 5, 21)
days = (end_date - start_date).days + 1  # 29天

# 患者基础定义：高危、中危、正常三种类型
# doc001 的患者
patients_doc1 = [
    # 高危患者
    {"huanzhe":"P001","xingming":"张伟","xingbie":"男","nianling":"58","shengao":"172","tizhong":"78",
     "base_systolic":160,"base_diastolic":100,"base_xinlv":80,"base_xuetang":9,"base_danguchun":7,
     "jiuzhenkeshi":"心内科","jibingleixing":"高血压3级","xiyanshi":"有","yinjiushi":"经常",
     "yundongpinlv":"不规律","shuimianshizhang":"4-5","kangfupingfen":55.0,"risk":"高"},
    # 中危患者
    {"huanzhe":"P002","xingming":"李芳","xingbie":"女","nianling":"45","shengao":"160","tizhong":"62",
     "base_systolic":142,"base_diastolic":90,"base_xinlv":72,"base_xuetang":7,"base_danguchun":6,
     "jiuzhenkeshi":"内分泌科","jibingleixing":"2型糖尿病","xiyanshi":"无","yinjiushi":"偶尔",
     "yundongpinlv":"每周2-3次","shuimianshizhang":"5-6","kangfupingfen":72.0,"risk":"中"},
    # 正常患者
    {"huanzhe":"P003","xingming":"王强","xingbie":"男","nianling":"67","shengao":"168","tizhong":"75",
     "base_systolic":128,"base_diastolic":82,"base_xinlv":68,"base_xuetang":5,"base_danguchun":5,
     "jiuzhenkeshi":"心内科","jibingleixing":"高血压1级","xiyanshi":"无","yinjiushi":"无",
     "yundongpinlv":"每周3-4次","shuimianshizhang":"6-7","kangfupingfen":88.0,"risk":"正常"},
    # 高危患者
    {"huanzhe":"P004","xingming":"赵敏","xingbie":"女","nianling":"38","shengao":"165","tizhong":"55",
     "base_systolic":155,"base_diastolic":98,"base_xinlv":78,"base_xuetang":11,"base_danguchun":8,
     "jiuzhenkeshi":"内分泌科","jibingleixing":"2型糖尿病","xiyanshi":"无","yinjiushi":"无",
     "yundongpinlv":"不规律","shuimianshizhang":"4-5","kangfupingfen":48.0,"risk":"高"},
    # 中危患者
    {"huanzhe":"P005","xingming":"陈志远","xingbie":"男","nianling":"52","shengao":"175","tizhong":"85",
     "base_systolic":138,"base_diastolic":88,"base_xinlv":74,"base_xuetang":6,"base_danguchun":6,
     "jiuzhenkeshi":"心内科","jibingleixing":"冠心病","xiyanshi":"偶尔","yinjiushi":"偶尔",
     "yundongpinlv":"每周1-2次","shuimianshizhang":"5-6","kangfupingfen":68.0,"risk":"中"},
]

# doc002 的患者
patients_doc2 = [
    # 正常患者
    {"huanzhe":"P006","xingming":"刘洋","xingbie":"男","nianling":"42","shengao":"178","tizhong":"75",
     "base_systolic":122,"base_diastolic":78,"base_xinlv":65,"base_xuetang":5,"base_danguchun":5,
     "jiuzhenkeshi":"体检中心","jibingleixing":"无","xiyanshi":"无","yinjiushi":"无",
     "yundongpinlv":"每周4-5次","shuimianshizhang":"7-8","kangfupingfen":95.0,"risk":"正常"},
    # 中危患者
    {"huanzhe":"P007","xingming":"孙丽华","xingbie":"女","nianling":"63","shengao":"158","tizhong":"68",
     "base_systolic":148,"base_diastolic":92,"base_xinlv":76,"base_xuetang":7,"base_danguchun":6,
     "jiuzhenkeshi":"心内科","jibingleixing":"高血压2级","xiyanshi":"无","yinjiushi":"偶尔",
     "yundongpinlv":"每周1-2次","shuimianshizhang":"5-6","kangfupingfen":65.0,"risk":"中"},
    # 高危患者
    {"huanzhe":"P008","xingming":"周明","xingbie":"男","nianling":"70","shengao":"170","tizhong":"80",
     "base_systolic":170,"base_diastolic":105,"base_xinlv":85,"base_xuetang":12,"base_danguchun":9,
     "jiuzhenkeshi":"心内科","jibingleixing":"高血压合并糖尿病","xiyanshi":"有","yinjiushi":"有",
     "yundongpinlv":"不规律","shuimianshizhang":"4-5","kangfupingfen":42.0,"risk":"高"},
    # 正常患者
    {"huanzhe":"P009","xingming":"吴秀英","xingbie":"女","nianling":"35","shengao":"162","tizhong":"52",
     "base_systolic":118,"base_diastolic":75,"base_xinlv":62,"base_xuetang":5,"base_danguchun":4,
     "jiuzhenkeshi":"体检中心","jibingleixing":"无","xiyanshi":"无","yinjiushi":"无",
     "yundongpinlv":"每周5次以上","shuimianshizhang":"7-8","kangfupingfen":96.0,"risk":"正常"},
    # 中危患者
    {"huanzhe":"P010","xingming":"黄建平","xingbie":"男","nianling":"55","shengao":"173","tizhong":"70",
     "base_systolic":140,"base_diastolic":90,"base_xinlv":72,"base_xuetang":6,"base_danguchun":5,
     "jiuzhenkeshi":"内分泌科","jibingleixing":"糖尿病前期","xiyanshi":"偶尔","yinjiushi":"偶尔",
     "yundongpinlv":"每周2-3次","shuimianshizhang":"6-7","kangfupingfen":75.0,"risk":"中"},
]

all_patients = [(p, "doc001", "张医生") for p in patients_doc1] + [(p, "doc002", "李医生") for p in patients_doc2]

# 根据风险等级设定波动范围
risk_wave = {
    "高": {"systolic": (-8, 12), "diastolic": (-5, 8), "xinlv": (-5, 8), "xuetang": (-2, 3), "danguchun": (-1, 2)},
    "中": {"systolic": (-5, 8), "diastolic": (-3, 5), "xinlv": (-3, 5), "xuetang": (-1, 2), "danguchun": (-1, 1)},
    "正常": {"systolic": (-3, 3), "diastolic": (-2, 2), "xinlv": (-2, 2), "xuetang": (-1, 1), "danguchun": (-1, 1)},
}

total_records = 0
for base, doctor_account, doctor_name in all_patients:
    risk = base["risk"]
    wave = risk_wave[risk]
    for day_offset in range(days):
        current_date = start_date + datetime.timedelta(days=day_offset)
        addtime = current_date.strftime("%Y-%m-%d") + " " + f"{random.randint(8,17):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"

        systolic = base["base_systolic"] + random.randint(*wave["systolic"])
        diastolic = base["base_diastolic"] + random.randint(*wave["diastolic"])
        xinlv = base["base_xinlv"] + random.randint(*wave["xinlv"])
        xuetang = base["base_xuetang"] + random.randint(*wave["xuetang"])
        danguchun = base["base_danguchun"] + random.randint(*wave["danguchun"])
        tizhong = int(base["tizhong"]) + random.randint(-1, 1)

        jiankangshuju.objects.create(
            huanzhe=base["huanzhe"],
            xingming=base["xingming"],
            xingbie=base["xingbie"],
            nianling=base["nianling"],
            shengao=base["shengao"],
            tizhong=str(tizhong),
            xueyashousuoya=str(systolic),
            xueyashuzhangya=str(diastolic),
            xinlv=xinlv,
            xuetangzhi=xuetang,
            danguchun=danguchun,
            jiuzhenkeshi=base["jiuzhenkeshi"],
            jibingleixing=base["jibingleixing"],
            xiyanshi=base["xiyanshi"],
            yinjiushi=base["yinjiushi"],
            yundongpinlv=base["yundongpinlv"],
            shuimianshizhang=base["shuimianshizhang"],
            kangfupingfen=base["kangfupingfen"],
            zhuanjia_id=doctor_account,
            zhuanjia_name=doctor_name,
            addtime=addtime,
        )
        total_records += 1
    print(f"已插入 {base['xingming']}({base['huanzhe']}) {days}天记录 [{risk}风险]")

# 插入健康报告：每隔2-3天为每个患者生成一份报告
report_id = 1
for base, doctor_account, doctor_name in all_patients:
    risk = base["risk"]
    report_days = list(range(0, days, 3))  # 每3天一份
    for rd in report_days:
        current_date = start_date + datetime.timedelta(days=rd)
        fabu = current_date.strftime("%Y-%m-%d") + f" {random.randint(9,16):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"

        if risk == "高":
            fengxian = "高风险"
            jianyi = "多项指标异常，建议立即就医复查，加强药物治疗，严格控制饮食。"
        elif risk == "中":
            fengxian = "中风险"
            jianyi = "部分指标偏高，建议定期监测，调整生活方式，必要时调整用药方案。"
        else:
            fengxian = "低风险"
            jianyi = "各项指标正常，保持良好生活方式，定期体检。"

        jiankangbaogao.objects.create(
            baogaobianhao=f"BG{current_date.strftime('%Y%m%d')}{report_id:03d}",
            yonghuzhanghao=base["huanzhe"],
            yonghuxingming=base["xingming"],
            nianling=base["nianling"],
            zhanghao=doctor_account,
            fengxiandengji=fengxian,
            jiankangjianyi=jianyi,
            fabushijian=fabu,
            addtime=fabu,
        )
        report_id += 1

print(f"\n演示数据插入完成！")
print(f"  健康数据: {total_records} 条 ({days}天 x 10患者)")
print(f"  健康报告: {report_id - 1} 份")
print(f"  时间范围: {start_date} ~ {end_date}")
