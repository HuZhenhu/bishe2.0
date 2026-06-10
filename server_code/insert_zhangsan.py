import os, django, random, datetime
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
django.setup()
from main.models import jiankangshuju

start_date = datetime.date(2026, 4, 23)
end_date = datetime.date(2026, 5, 21)
days = (end_date - start_date).days + 1  # 29天

# 张三的基础参数（user001, doc001）
# 设计趋势：血压从偏高逐渐控制下来，血糖先高后降，体重缓慢下降
base = {
    "huanzhe": "user001",
    "xingming": "张三",
    "xingbie": "男",
    "nianling": "45",
    "shengao": "175",
    "tizhong_base": 82.0,  # 体重从82kg开始，目标降到79kg
    "xueyashousuoya_base": 148,  # 收缩压从148开始，逐渐降到130左右
    "xueyashuzhangya_base": 95,  # 舒张压从95开始，逐渐降到85左右
    "xinlv_base": 76,
    "xuetangzhi_base": 7.5,  # 血糖从7.5开始，逐渐降到6.0左右
    "danguchun": 5,
    "jiuzhenkeshi": "心内科",
    "jibingleixing": "高血压2级",
    "xiyanshi": "偶尔",
    "yinjiushi": "偶尔",
    "yundongpinlv": "每周2-3次",
    "shuimianshizhang": "6-7",
    "kangfupingfen": 70.0,
}

for day_offset in range(days):
    current_date = start_date + datetime.timedelta(days=day_offset)
    addtime = current_date.strftime("%Y-%m-%d") + f" {random.randint(8,17):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"

    # 血压趋势：从偏高逐渐下降（用药+运动改善）
    bp_drop = day_offset * 0.6  # 每天下降约0.6mmHg
    systolic = int(base["xueyashousuoya_base"] - bp_drop + random.randint(-4, 4))
    diastolic = int(base["xueyashuzhangya_base"] - bp_drop * 0.5 + random.randint(-3, 3))

    # 血糖趋势：从偏高逐渐下降（IntegerField存整数，7=偏高，6=正常，5=良好）
    bs_drop = day_offset * 0.07  # 每天下降约0.07
    xuetang = int(base["xuetangzhi_base"] - bs_drop + random.randint(-1, 1))
    xuetang = max(4, min(10, xuetang))  # 限制在4~10

    # 体重趋势：缓慢下降
    weight_drop = day_offset * 0.1  # 每天下降约0.1kg
    tizhong = round(base["tizhong_base"] - weight_drop + random.uniform(-0.3, 0.3), 1)

    # 心率
    xinlv = base["xinlv_base"] + random.randint(-3, 3)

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
        danguchun=base["danguchun"],
        jiuzhenkeshi=base["jiuzhenkeshi"],
        jibingleixing=base["jibingleixing"],
        xiyanshi=base["xiyanshi"],
        yinjiushi=base["yinjiushi"],
        yundongpinlv=base["yundongpinlv"],
        shuimianshizhang=base["shuimianshizhang"],
        kangfupingfen=base["kangfupingfen"],
        zhuanjia_id="doc001",
        zhuanjia_name="张医生",
        addtime=addtime,
    )

print(f"张三数据插入完成: {days}天")
print(f"  血压趋势: {base['xueyashousuoya_base']} -> ~{int(base['xueyashousuoya_base'] - (days-1)*0.6)}mmHg")
print(f"  血糖趋势: {base['xuetangzhi_base']} -> ~{round(base['xuetangzhi_base'] - (days-1)*0.05, 1)}mmol/L")
print(f"  体重趋势: {base['tizhong_base']} -> ~{round(base['tizhong_base'] - (days-1)*0.1, 1)}kg")
