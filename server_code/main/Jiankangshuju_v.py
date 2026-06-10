#coding:utf-8
__author__ = "ila"
import base64, copy, csv, io, logging, os, time, xlrd, json
from django.http import JsonResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count,Sum
from django.db.models import Case, When, IntegerField, F
from django.forms import model_to_dict
from .models import jiankangshuju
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
from util.baidubce_api import BaiDuBce
from .models import config
from .safe_query import safe_parse_conditions, build_value_query



rename={
        "huanzhe":"huanzhe",
        "xingming":"xingming",
        "xingbie":"xingbie",
        "nianling":"nianling",
        "shengao":"shengao",
        "tizhong":"tizhong",
        "xueyashousuoya":"xueyashousuoya",
        "xueyashuzhangya":"xueyashuzhangya",
        "xinlv":"xinlv",
        "xuetangzhi":"xuetangzhi",
        "danguchun":"danguchun",
        "jiuzhenkeshi":"jiuzhenkeshi",
        "jiuzhenleixing":"jiuzhenleixing",
        "jibingleixing":"jibingleixing",
        "xiyanshi":"xiyanshi",
        "yinjiushi":"yinjiushi",
        "yundongpinlv":"yundongpinlv",
        "shuimianshizhang":"shuimianshizhang",
        "guominshi":"guominshi",
        "jiazubingshi":"jiazubingshi",
        "yiliaofeiyong":"yiliaofeiyong",
        "kangfupingfen":"kangfupingfen",
    }

# CSV字段映射字典：CSV列名（支持多个别名） -> 数据库字段名
csv_field_mapping = {
    "huanzhe": ["患者ID", "病历号", "ID", "患者id", "huanzhe", "patientid", "patient_id"],
    "xingming": ["姓名", "患者姓名", "xingming", "name", "patientname"],
    "xingbie": ["性别", "xingbie", "gender", "sex"],
    "nianling": ["年龄", "nianling", "age"],
    "shengao": ["身高", "身高cm", "shengao", "height"],
    "tizhong": ["体重", "体重kg", "tizhong", "weight"],
    "xueyashousuoya": ["收缩压", "高压", "xueyashousuoya", "systolic", "sys"],
    "xueyashuzhangya": ["舒张压", "低压", "xueyashuzhangya", "diastolic", "dia"],
    "xinlv": ["心率", "xinlv", "heartrate", "hr"],
    "xuetangzhi": ["血糖", "血糖值", "xuetangzhi", "glucose", "bloodsugar"],
    "danguchun": ["胆固醇", "danguchun", "cholesterol"],
    "jiuzhenkeshi": ["就诊科室", "科室", "jiuzhenkeshi", "department"],
    "jiuzhenleixing": ["就诊类型", "jiuzhenleixing", "visittype"],
    "jibingleixing": ["疾病类型", "诊断", "jibingleixing", "diagnosis", "disease"],
    "xiyanshi": ["吸烟史", "吸烟", "xiyanshi", "smoking"],
    "yinjiushi": ["饮酒史", "饮酒", "yinjiushi", "drinking", "alcohol"],
    "yundongpinlv": ["运动频率", "yundongpinlv", "exercise"],
    "shuimianshizhang": ["睡眠时长", "睡眠时长(小时/天)", "shuimianshizhang", "sleep"],
    "guominshi": ["过敏史", "guominshi", "allergy"],
    "jiazubingshi": ["家族病史", "jiazubingshi", "familyhistory"],
    "yiliaofeiyong": ["医疗费用", "医疗费用(元)", "yiliaofeiyong", "medicalcost"],
    "kangfupingfen": ["康复评分", "kangfupingfen", "rehabscore"],
}

def jiankangshuju_default(request):

    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        req_dict.update({"isdefault":"是"})
        data=jiankangshuju.getbyparams(jiankangshuju, jiankangshuju, req_dict)
        if len(data)>0:
            msg['data']  = data[0]
        else:
            msg['data']  = {}
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_page(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict", {})

        global jiankangshuju
        #当前登录用户信息
        tablename = request.session.get("tablename")

        # 患者端过滤：只能查看自己的健康数据
        if tablename == 'yonghu':
            from .models import yonghu
            current_user = request.session.get("params")
            if current_user:
                # 获取当前登录账号，然后查询对应的真实姓名
                login_name = current_user.get(yonghu.__loginUserColumn__, '')
                if login_name:
                    # 查询数据库获取用户的真实姓名
                    user_obj = yonghu.objects.filter(**{yonghu.__loginUserColumn__: login_name}).first()
                    if user_obj:
                        current_name = getattr(user_obj, 'yonghuxingming', '')
                        if current_name:
                            # 自动过滤：只显示当前患者的健康数据（按姓名匹配）
                            req_dict['xingming'] = current_name

        # 医生端过滤：只能查看自己负责的患者健康数据
        if tablename == 'yisheng':
            from .models import yisheng
            current_user = request.session.get("params")
            if current_user:
                # 获取当前登录医生的账号
                doctor_account = current_user.get('zhanghao', '')
                if doctor_account:
                    # 自动过滤：只显示当前医生负责的患者的健康数据
                    req_dict['zhuanjia_id'] = doctor_account

        # 处理前端传来的患者姓名搜索参数（yonghuxingming -> xingming）
        if req_dict.get('yonghuxingming'):
            req_dict['xingming'] = req_dict['yonghuxingming']
            del req_dict['yonghuxingming']

        # 日期范围过滤
        q = Q()
        if req_dict.get('addtime') and ',' in str(req_dict.get('addtime')):
            addtime_str = str(req_dict['addtime'])
            addtime_range = addtime_str.split(',')
            if len(addtime_range) == 2:
                start_date = addtime_range[0]
                end_date = addtime_range[1]
                q = Q(addtime__gte=start_date, addtime__lte=end_date + ' 23:59:59')
                if 'addtime' in req_dict:
                    del req_dict['addtime']

        req_dict['sort']='addtime'
        req_dict['order']='desc'

        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  =jiankangshuju.page(jiankangshuju, jiankangshuju, req_dict, request, q)
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_autoSort(request):
    '''
    ．智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
主要信息列表（如商品列表，新闻列表）中使用，显示最近点击的或最新添加的5条记录就行
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if "clickNumber"  in jiankangshuju.getallcolumn(jiankangshuju,jiankangshuju):
            req_dict['sort']='clickNumber'
        elif "browseduration"  in jiankangshuju.getallcolumn(jiankangshuju,jiankangshuju):
            req_dict['sort']='browseduration'
        elif "clicktime"  in jiankangshuju.getallcolumn(jiankangshuju,jiankangshuju):
            req_dict['sort']='clicktime'
        else:
            req_dict['sort']='addtime'
        req_dict['order']='desc'
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = jiankangshuju.page(jiankangshuju,jiankangshuju, req_dict)

        return JsonResponse(msg, encoder=CustomJsonEncoder)

#分类列表
def jiankangshuju_lists(request):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":[]}
        try:
            all_records = jiankangshuju.objects.all().values()
            msg['data'] = list(all_records)
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"发生错误：{e}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_query(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            query_result = jiankangshuju.objects.filter(**request.session.get("req_dict")).values()
            msg['data'] = query_result[0]
        except Exception as e:

            msg['code'] = crud_error_code
            msg['msg'] = f"发生错误：{e}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_list(request):
    '''
    前台分页
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if req_dict.__contains__('vipread'):
            del req_dict['vipread']

        #获取全部列名
        columns=  jiankangshuju.getallcolumn( jiankangshuju, jiankangshuju)
        #表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
        try:
            __foreEndList__=jiankangshuju.__foreEndList__
        except:
            __foreEndList__=None

        #forrEndListAuth
        try:
            __foreEndListAuth__=jiankangshuju.__foreEndListAuth__
        except:
            __foreEndListAuth__=None


        #authSeparate
        try:
            __authSeparate__=jiankangshuju.__authSeparate__
        except:
            __authSeparate__=None

        if __foreEndListAuth__ =="是" and __authSeparate__=="是":
            tablename=request.session.get("tablename")
            if tablename!="users":
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        tablename = request.session.get("tablename")
        if tablename == "users" and req_dict.get("userid") != None:#判断是否存在userid列名
            del req_dict["userid"]
        else:
            __isAdmin__ = None

            allModels = apps.get_app_config('main').get_models()
            for m in allModels:
                if m.__tablename__==tablename:

                    try:
                        __isAdmin__ = m.__isAdmin__
                    except:
                        __isAdmin__ = None
                    break

            if __isAdmin__ == "是":
                if req_dict.get("userid"):
                    # del req_dict["userid"]
                    pass
            else:
                #非管理员权限的表,判断当前表字段名是否有userid
                if "userid" in columns:
                    try:
                        pass
                    except:
                            pass
        #当列属性authTable有值(某个用户表)[该列的列名必须和该用户表的登陆字段名一致]，则对应的表有个隐藏属性authTable为”是”，那么该用户查看该表信息时，只能查看自己的
        try:
            __authTables__=jiankangshuju.__authTables__
        except:
            __authTables__=None

        if __authTables__!=None and  __authTables__!={} and __foreEndListAuth__=="是":
            for authColumn,authTable in __authTables__.items():
                if authTable==tablename:
                    try:
                        del req_dict['userid']
                    except:
                        pass
                    params = request.session.get("params")
                    req_dict[authColumn]=params.get(authColumn)
                    username=params.get(authColumn)
                    break
        
        if jiankangshuju.__tablename__[:7]=="discuss":
            try:
                del req_dict['userid']
            except:
                pass

        # 患者端过滤：只能查看自己的健康数据
        if tablename == 'yonghu':
            from .models import yonghu
            current_user = request.session.get("params")
            if current_user:
                # 获取当前登录账号，然后查询对应的真实姓名
                login_name = current_user.get(yonghu.__loginUserColumn__, '')
                if login_name:
                    # 查询数据库获取用户的真实姓名
                    user_obj = yonghu.objects.filter(**{yonghu.__loginUserColumn__: login_name}).first()
                    if user_obj:
                        current_name = getattr(user_obj, 'yonghuxingming', '')
                        if current_name:
                            # 自动过滤：只显示当前患者的健康数据（按姓名匹配）
                            req_dict['xingming'] = current_name

        # 医生端过滤：只能查看自己负责的患者健康数据
        if tablename == 'yisheng':
            from .models import yisheng
            current_user = request.session.get("params")
            if current_user:
                # 获取当前登录医生的账号
                doctor_account = current_user.get('zhanghao', '')
                if doctor_account:
                    # 自动过滤：只显示当前医生负责的患者的健康数据
                    req_dict['zhuanjia_id'] = doctor_account

        # 处理前端传来的患者姓名搜索参数（yonghuxingming -> xingming）
        if req_dict.get('yonghuxingming'):
            req_dict['xingming'] = req_dict['yonghuxingming']
            del req_dict['yonghuxingming']

        # 日期范围过滤
        q = Q()
        if req_dict.get('addtime') and ',' in str(req_dict.get('addtime')):
            addtime_str = str(req_dict['addtime'])
            addtime_range = addtime_str.split(',')
            if len(addtime_range) == 2:
                start_date = addtime_range[0]
                end_date = addtime_range[1]
                q = Q(addtime__gte=start_date, addtime__lte=end_date + ' 23:59:59')
                if 'addtime' in req_dict:
                    del req_dict['addtime']

        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = jiankangshuju.page(jiankangshuju, jiankangshuju, req_dict, request, q)

        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_save(request):
    '''
    后台新增
    '''
    request.funname = __name__+"."+jiankangshuju_save.__name__
    request.operation = "新增健康数据"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        if 'clicktime' in req_dict.keys():
            del req_dict['clicktime']
        tablename=request.session.get("tablename")
        __isAdmin__ = None
        allModels = apps.get_app_config('main').get_models()
        for m in allModels:
            if m.__tablename__==tablename:

                try:
                    __isAdmin__ = m.__isAdmin__
                except:
                    __isAdmin__ = None
                break

        #获取全部列名
        columns=  jiankangshuju.getallcolumn( jiankangshuju, jiankangshuju)
        if tablename!='users' and req_dict.get("userid")!=None and 'userid' in columns  and __isAdmin__!='是':
            params=request.session.get("params")
            req_dict['userid']=params.get('id')

        if 'addtime' in req_dict.keys():
            del req_dict['addtime']

        req_dict['addtime'] = datetime.datetime.now()

        try:
            req_dict.pop('ids', None)
            # 过滤掉模型中不存在的字段
            model_fields = {f.name for f in jiankangshuju._meta.fields}
            req_dict = {k: v for k, v in req_dict.items() if k in model_fields}
            obj = jiankangshuju.objects.create(**req_dict)
            msg['data'] = {'id': obj.huanzhe}
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = "保存失败:" + str(e)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_add(request):
    '''
    前台新增
    '''
    request.funname = __name__+"."+jiankangshuju_add.__name__
    request.operation = "新增健康数据"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        #获取全部列名
        columns=  jiankangshuju.getallcolumn( jiankangshuju, jiankangshuju)
        try:
            __authSeparate__=jiankangshuju.__authSeparate__
        except:
            __authSeparate__=None

        if __authSeparate__=="是":
            tablename=request.session.get("tablename")
            if tablename!="users" and 'userid' in columns:
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        try:
            __foreEndListAuth__=jiankangshuju.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        if __foreEndListAuth__ and __foreEndListAuth__!="否":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict['userid']=request.session.get("params").get("id")

        # 过滤掉模型中不存在的字段
        model_fields = {f.name for f in jiankangshuju._meta.fields}
        req_dict = {k: v for k, v in req_dict.items() if k in model_fields}

        error= jiankangshuju.createbyreq(jiankangshuju,jiankangshuju, req_dict,"否")
        if error is Exception or (type(error) is str and "Exception" in error):
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_thumbsup(request,id_):
    '''
     点赞：表属性thumbsUp[是/否]，刷表新增thumbsupnum赞和crazilynum踩字段，
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        rets=jiankangshuju.getbyid(jiankangshuju,jiankangshuju,id_)

        update_dict={
        "id":id_,
        }
        if type_==1:#赞
            update_dict["thumbsupNumber"]=int(rets[0].get('thumbsupNumber'))+1
        elif type_==2:#踩
            update_dict["crazilyNumber"]=int(rets[0].get('crazilyNumber'))+1
        error = jiankangshuju.updatebyparams(jiankangshuju,jiankangshuju, update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_info(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            try:
                obj = jiankangshuju.objects.get(pk=id_)
            except jiankangshuju.MultipleObjectsReturned:
                obj = jiankangshuju.objects.filter(huanzhe=id_).order_by('-addtime').first()
            except jiankangshuju.DoesNotExist:
                obj = jiankangshuju.objects.filter(huanzhe=id_).order_by('-addtime').first()
            if not obj:
                msg['code'] = crud_error_code
                msg['msg'] = '未找到记录'
                return JsonResponse(msg, encoder=CustomJsonEncoder)
            data_dict = model_to_dict(obj)
            for field in jiankangshuju._meta.fields:
                if 'DateTimeField' in field.get_internal_type():
                    val = getattr(obj, field.name, None)
                    if val:
                        data_dict[field.name] = str(val)[:19].replace('T', ' ')
            msg['data'] = data_dict
        except:
            pass
        #浏览点击次数
        try:
            __browseClick__= jiankangshuju.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__=="是"  and  "clickNumber" in jiankangshuju.getallcolumn(jiankangshuju,jiankangshuju):
            try:
                clickNumber=int(data[0].get("clickNumber",0))+1
            except:
                clickNumber=0+1
            click_dict={"id":int(id_),"clickNumber":clickNumber,"clicktime":datetime.datetime.now()}
            ret=jiankangshuju.updatebyparams(jiankangshuju,jiankangshuju,click_dict)
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_detail(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            # jiankangshuju uses huanzhe (patient account) as primary key, no auto-increment id
            # Query by huanzhe (patient account), get the latest record
            data = jiankangshuju.objects.filter(huanzhe=id_).order_by('-addtime').first()

            if data:
                data_dict = {
                    "huanzhe": data.huanzhe,
                    "addtime": data.addtime.strftime("%Y-%m-%d %H:%M:%S") if data.addtime else "",
                    "xingming": data.xingming if data.xingming else "",
                    "xingbie": data.xingbie if data.xingbie else "",
                    "nianling": data.nianling if data.nianling else "",
                    "shengao": data.shengao if data.shengao else "",
                    "tizhong": data.tizhong if data.tizhong else "",
                    "xueyashousuoya": data.xueyashousuoya if data.xueyashousuoya else "",
                    "xueyashuzhangya": data.xueyashuzhangya if data.xueyashuzhangya else "",
                    "xinlv": data.xinlv if data.xinlv else None,
                    "xuetangzhi": data.xuetangzhi if data.xuetangzhi else None,
                    "danguchun": data.danguchun if data.danguchun else None,
                    "jiuzhenkeshi": data.jiuzhenkeshi if data.jiuzhenkeshi else "",
                    "jiuzhenleixing": data.jiuzhenleixing if data.jiuzhenleixing else "",
                    "jibingleixing": data.jibingleixing if data.jibingleixing else "",
                    "xiyanshi": data.xiyanshi if data.xiyanshi else "",
                    "yinjiushi": data.yinjiushi if data.yinjiushi else "",
                    "yundongpinlv": data.yundongpinlv if data.yundongpinlv else "",
                    "shuimianshizhang": data.shuimianshizhang if data.shuimianshizhang else "",
                    "guominshi": data.guominshi if data.guominshi else "",
                    "jiazubingshi": data.jiazubingshi if data.jiazubingshi else "",
                    "yiliaofeiyong": data.yiliaofeiyong if data.yiliaofeiyong else "",
                    "kangfupingfen": data.kangfupingfen if data.kangfupingfen else None,
                    "zhuanjia_id": data.zhuanjia_id if data.zhuanjia_id else "",
                    "zhuanjia_name": data.zhuanjia_name if data.zhuanjia_name else "",
                    "xuezhi": data.xuezhi if data.xuezhi else "",
                    "maibo": data.maibo if data.maibo else "",
                    "bushu": data.bushu if data.bushu else "",
                }
                msg['data'] = data_dict
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = str(e)
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_update(request):
    '''
    '''
    request.funname = __name__+"."+jiankangshuju_update.__name__
    request.operation = "更新健康数据"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        if req_dict.get("mima") and "mima" not in jiankangshuju.getallcolumn(jiankangshuju,jiankangshuju) :
            del req_dict["mima"]
        try:
            del req_dict["clickNumber"]
        except:
            pass

        # 过滤掉模型中不存在的字段
        model_fields = {f.name for f in jiankangshuju._meta.fields}
        req_dict = {k: v for k, v in req_dict.items() if k in model_fields}

        error = jiankangshuju.updatebyparams(jiankangshuju, jiankangshuju, req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_delete(request):
    '''
    批量删除
    '''
    request.funname = __name__+"."+jiankangshuju_delete.__name__
    request.operation = "删除健康数据"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        error=jiankangshuju.deletes(jiankangshuju,
            jiankangshuju,
             req_dict.get("ids")
        )
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_vote(request,id_):
    '''
    浏览点击次数（表属性[browseClick:是/否]，点击字段（clickNumber），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1）
统计商品或新闻的点击次数；提供新闻的投票功能
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}


        data= jiankangshuju.getbyid(jiankangshuju, jiankangshuju, int(id_))
        for i in data:
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=jiankangshuju.updatebyparams(jiankangshuju,jiankangshuju,params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_importExcel(request):
    request.funname = __name__+"."+jiankangshuju_importExcel.__name__
    request.operation = "导入健康数据"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        excel_file = request.FILES.get("file", "")
        if excel_file.size > 100 * 1024 * 1024:  # 限制为 100MB
            msg['code'] = 400
            msg["msg"] = '文件大小不能超过100MB'
            return JsonResponse(msg, encoder=CustomJsonEncoder)
        file_type = excel_file.name.split('.')[1]
        
        if file_type == 'xlsx':
            import io
            from openpyxl import load_workbook
            excel_data = excel_file.read()
            wb = load_workbook(filename=io.BytesIO(excel_data), data_only=True)
            sheet = wb.active
            rows = sheet.max_row

            try:
                for row in range(2, rows + 1):
                    row_values = []
                    for col in range(1, 22):
                        cell_value = sheet.cell(row=row, column=col).value
                        row_values.append(cell_value)
                    req_dict = {}
                    if '.0' in str(row_values[0]):
                        req_dict['huanzhe'] = str(row_values[0]).split('.')[0]
                    elif str(row_values[0]) != '':
                        req_dict['huanzhe'] = row_values[0]
                    else:
                        req_dict['huanzhe'] = None
                    if '.0' in str(row_values[1]):
                        req_dict['xingming'] = str(row_values[1]).split('.')[0]
                    elif str(row_values[1]) != '':
                        req_dict['xingming'] = row_values[1]
                    else:
                        req_dict['xingming'] = None
                    if '.0' in str(row_values[2]):
                        req_dict['xingbie'] = str(row_values[2]).split('.')[0]
                    elif str(row_values[2]) != '':
                        req_dict['xingbie'] = row_values[2]
                    else:
                        req_dict['xingbie'] = None
                    if '.0' in str(row_values[3]):
                        req_dict['nianling'] = str(row_values[3]).split('.')[0]
                    elif str(row_values[3]) != '':
                        req_dict['nianling'] = row_values[3]
                    else:
                        req_dict['nianling'] = None
                    if '.0' in str(row_values[4]):
                        req_dict['shengao'] = str(row_values[4]).split('.')[0]
                    elif str(row_values[4]) != '':
                        req_dict['shengao'] = row_values[4]
                    else:
                        req_dict['shengao'] = None
                    if '.0' in str(row_values[5]):
                        req_dict['tizhong'] = str(row_values[5]).split('.')[0]
                    elif str(row_values[5]) != '':
                        req_dict['tizhong'] = row_values[5]
                    else:
                        req_dict['tizhong'] = None
                    if '.0' in str(row_values[6]):
                        req_dict['xueyashousuoya'] = str(row_values[6]).split('.')[0]
                    elif str(row_values[6]) != '':
                        req_dict['xueyashousuoya'] = row_values[6]
                    else:
                        req_dict['xueyashousuoya'] = None
                    if '.0' in str(row_values[7]):
                        req_dict['xueyashuzhangya'] = str(row_values[7]).split('.')[0]
                    elif str(row_values[7]) != '':
                        req_dict['xueyashuzhangya'] = row_values[7]
                    else:
                        req_dict['xueyashuzhangya'] = None
                    if '.0' in str(row_values[8]):
                        req_dict['xinlv'] = str(row_values[8]).split('.')[0]
                    elif str(row_values[8]) != '':
                        req_dict['xinlv'] = row_values[8]
                    else:
                        req_dict['xinlv'] = None
                    if '.0' in str(row_values[9]):
                        req_dict['xuetangzhi'] = str(row_values[9]).split('.')[0]
                    elif str(row_values[9]) != '':
                        req_dict['xuetangzhi'] = row_values[9]
                    else:
                        req_dict['xuetangzhi'] = None
                    if '.0' in str(row_values[10]):
                        req_dict['danguchun'] = str(row_values[10]).split('.')[0]
                    elif str(row_values[10]) != '':
                        req_dict['danguchun'] = row_values[10]
                    else:
                        req_dict['danguchun'] = None
                    if '.0' in str(row_values[11]):
                        req_dict['jiuzhenkeshi'] = str(row_values[11]).split('.')[0]
                    elif str(row_values[11]) != '':
                        req_dict['jiuzhenkeshi'] = row_values[11]
                    else:
                        req_dict['jiuzhenkeshi'] = None
                    if '.0' in str(row_values[12]):
                        req_dict['jiuzhenleixing'] = str(row_values[12]).split('.')[0]
                    elif str(row_values[12]) != '':
                        req_dict['jiuzhenleixing'] = row_values[12]
                    else:
                        req_dict['jiuzhenleixing'] = None
                    if '.0' in str(row_values[13]):
                        req_dict['jibingleixing'] = str(row_values[13]).split('.')[0]
                    elif str(row_values[13]) != '':
                        req_dict['jibingleixing'] = row_values[13]
                    else:
                        req_dict['jibingleixing'] = None
                    if '.0' in str(row_values[14]):
                        req_dict['xiyanshi'] = str(row_values[14]).split('.')[0]
                    elif str(row_values[14]) != '':
                        req_dict['xiyanshi'] = row_values[14]
                    else:
                        req_dict['xiyanshi'] = None
                    if '.0' in str(row_values[15]):
                        req_dict['yinjiushi'] = str(row_values[15]).split('.')[0]
                    elif str(row_values[15]) != '':
                        req_dict['yinjiushi'] = row_values[15]
                    else:
                        req_dict['yinjiushi'] = None
                    if '.0' in str(row_values[16]):
                        req_dict['yundongpinlv'] = str(row_values[16]).split('.')[0]
                    elif str(row_values[16]) != '':
                        req_dict['yundongpinlv'] = row_values[16]
                    else:
                        req_dict['yundongpinlv'] = None
                    if '.0' in str(row_values[17]):
                        req_dict['shuimianshizhang'] = str(row_values[17]).split('.')[0]
                    elif str(row_values[17]) != '':
                        req_dict['shuimianshizhang'] = row_values[17]
                    else:
                        req_dict['shuimianshizhang'] = None
                    if '.0' in str(row_values[18]):
                        req_dict['guominshi'] = str(row_values[18]).split('.')[0]
                    elif str(row_values[18]) != '':
                        req_dict['guominshi'] = row_values[18]
                    else:
                        req_dict['guominshi'] = None
                    if '.0' in str(row_values[19]):
                        req_dict['jiazubingshi'] = str(row_values[19]).split('.')[0]
                    elif str(row_values[19]) != '':
                        req_dict['jiazubingshi'] = row_values[19]
                    else:
                        req_dict['jiazubingshi'] = None
                    if '.0' in str(row_values[20]):
                        req_dict['yiliaofeiyong'] = str(row_values[20]).split('.')[0]
                    elif str(row_values[20]) != '':
                        req_dict['yiliaofeiyong'] = row_values[20]
                    else:
                        req_dict['yiliaofeiyong'] = None
                    if str(row_values[21]) != '':
                        req_dict['kangfupingfen'] = float(row_values[21])
                    else:
                        req_dict['kangfupingfen'] = None
                    jiankangshuju.createbyreq(jiankangshuju, jiankangshuju, req_dict,"否")
            except:
                pass
        elif file_type == 'xls':
            data = xlrd.open_workbook(filename=None, file_contents=excel_file.read())
            table = data.sheets()[0]
            rows = table.nrows

            try:
                for row in range(1, rows):
                    row_values = table.row_values(row)
                    req_dict = {}
                    if '.0' in str(row_values[0]):
                        req_dict['huanzhe'] = str(row_values[0]).split('.')[0]
                    elif str(row_values[0]) != '':
                        req_dict['huanzhe'] = row_values[0]
                    else:
                        req_dict['huanzhe'] = None
                    if '.0' in str(row_values[1]):
                        req_dict['xingming'] = str(row_values[1]).split('.')[0]
                    elif str(row_values[1]) != '':
                        req_dict['xingming'] = row_values[1]
                    else:
                        req_dict['xingming'] = None
                    if '.0' in str(row_values[2]):
                        req_dict['xingbie'] = str(row_values[2]).split('.')[0]
                    elif str(row_values[2]) != '':
                        req_dict['xingbie'] = row_values[2]
                    else:
                        req_dict['xingbie'] = None
                    if '.0' in str(row_values[3]):
                        req_dict['nianling'] = str(row_values[3]).split('.')[0]
                    elif str(row_values[3]) != '':
                        req_dict['nianling'] = row_values[3]
                    else:
                        req_dict['nianling'] = None
                    if '.0' in str(row_values[4]):
                        req_dict['shengao'] = str(row_values[4]).split('.')[0]
                    elif str(row_values[4]) != '':
                        req_dict['shengao'] = row_values[4]
                    else:
                        req_dict['shengao'] = None
                    if '.0' in str(row_values[5]):
                        req_dict['tizhong'] = str(row_values[5]).split('.')[0]
                    elif str(row_values[5]) != '':
                        req_dict['tizhong'] = row_values[5]
                    else:
                        req_dict['tizhong'] = None
                    if '.0' in str(row_values[6]):
                        req_dict['xueyashousuoya'] = str(row_values[6]).split('.')[0]
                    elif str(row_values[6]) != '':
                        req_dict['xueyashousuoya'] = row_values[6]
                    else:
                        req_dict['xueyashousuoya'] = None
                    if '.0' in str(row_values[7]):
                        req_dict['xueyashuzhangya'] = str(row_values[7]).split('.')[0]
                    elif str(row_values[7]) != '':
                        req_dict['xueyashuzhangya'] = row_values[7]
                    else:
                        req_dict['xueyashuzhangya'] = None
                    if '.0' in str(row_values[8]):
                        req_dict['xinlv'] = str(row_values[8]).split('.')[0]
                    elif str(row_values[8]) != '':
                        req_dict['xinlv'] = row_values[8]
                    else:
                        req_dict['xinlv'] = None
                    if '.0' in str(row_values[9]):
                        req_dict['xuetangzhi'] = str(row_values[9]).split('.')[0]
                    elif str(row_values[9]) != '':
                        req_dict['xuetangzhi'] = row_values[9]
                    else:
                        req_dict['xuetangzhi'] = None
                    if '.0' in str(row_values[10]):
                        req_dict['danguchun'] = str(row_values[10]).split('.')[0]
                    elif str(row_values[10]) != '':
                        req_dict['danguchun'] = row_values[10]
                    else:
                        req_dict['danguchun'] = None
                    if '.0' in str(row_values[11]):
                        req_dict['jiuzhenkeshi'] = str(row_values[11]).split('.')[0]
                    elif str(row_values[11]) != '':
                        req_dict['jiuzhenkeshi'] = row_values[11]
                    else:
                        req_dict['jiuzhenkeshi'] = None
                    if '.0' in str(row_values[12]):
                        req_dict['jiuzhenleixing'] = str(row_values[12]).split('.')[0]
                    elif str(row_values[12]) != '':
                        req_dict['jiuzhenleixing'] = row_values[12]
                    else:
                        req_dict['jiuzhenleixing'] = None
                    if '.0' in str(row_values[13]):
                        req_dict['jibingleixing'] = str(row_values[13]).split('.')[0]
                    elif str(row_values[13]) != '':
                        req_dict['jibingleixing'] = row_values[13]
                    else:
                        req_dict['jibingleixing'] = None
                    if '.0' in str(row_values[14]):
                        req_dict['xiyanshi'] = str(row_values[14]).split('.')[0]
                    elif str(row_values[14]) != '':
                        req_dict['xiyanshi'] = row_values[14]
                    else:
                        req_dict['xiyanshi'] = None
                    if '.0' in str(row_values[15]):
                        req_dict['yinjiushi'] = str(row_values[15]).split('.')[0]
                    elif str(row_values[15]) != '':
                        req_dict['yinjiushi'] = row_values[15]
                    else:
                        req_dict['yinjiushi'] = None
                    if '.0' in str(row_values[16]):
                        req_dict['yundongpinlv'] = str(row_values[16]).split('.')[0]
                    elif str(row_values[16]) != '':
                        req_dict['yundongpinlv'] = row_values[16]
                    else:
                        req_dict['yundongpinlv'] = None
                    if '.0' in str(row_values[17]):
                        req_dict['shuimianshizhang'] = str(row_values[17]).split('.')[0]
                    elif str(row_values[17]) != '':
                        req_dict['shuimianshizhang'] = row_values[17]
                    else:
                        req_dict['shuimianshizhang'] = None
                    if '.0' in str(row_values[18]):
                        req_dict['guominshi'] = str(row_values[18]).split('.')[0]
                    elif str(row_values[18]) != '':
                        req_dict['guominshi'] = row_values[18]
                    else:
                        req_dict['guominshi'] = None
                    if '.0' in str(row_values[19]):
                        req_dict['jiazubingshi'] = str(row_values[19]).split('.')[0]
                    elif str(row_values[19]) != '':
                        req_dict['jiazubingshi'] = row_values[19]
                    else:
                        req_dict['jiazubingshi'] = None
                    if '.0' in str(row_values[20]):
                        req_dict['yiliaofeiyong'] = str(row_values[20]).split('.')[0]
                    elif str(row_values[20]) != '':
                        req_dict['yiliaofeiyong'] = row_values[20]
                    else:
                        req_dict['yiliaofeiyong'] = None
                    if str(row_values[21]) != '':
                        req_dict['kangfupingfen'] = float(row_values[21])
                    else:
                        req_dict['kangfupingfen'] = None
                    jiankangshuju.createbyreq(jiankangshuju, jiankangshuju, req_dict,"否")
            except:
                pass
                
        else:
            msg.code = 500
            msg.msg = "文件类型错误"
                
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangshuju_sendemail(request):
    if request.method in ["POST", "GET"]:
        req_dict = request.session.get("req_dict")

        code = random.sample(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'], 4)
        to = []
        to.append(req_dict['email'])

        send_mail('用户注册', '您的注册验证码是【'+''.join(code)+'】，请不要把验证码泄漏给其他人，如非本人请勿操作。', 'yclw9@qq.com', to, fail_silently = False)

        cursor = connection.cursor()
        cursor.execute("insert into emailregistercode(email,role,code) values('"+req_dict['email']+"','用户','"+''.join(code)+"')")

        msg = {
            "msg": "发送成功",
            "code": 0
        }

        return JsonResponse(msg, encoder=CustomJsonEncoder)


# 推荐算法接口
def jiankangshuju_autoSort2(request):
    
    if request.method in ["POST", "GET"]:
        req_dict = request.session.get("req_dict")
        cursor = connection.cursor()
        leixing = set()
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        user_id = decode_str['params']["id"]
        try:
            cursor.execute("select inteltype from storeup where userid = %d"%(user_id)+" and tablename = 'jiankangshuju' order by addtime desc")
            rows = cursor.fetchall()
            for row in rows:
                for item in row:
                    if item != None:
                        leixing.add(item)
        except:
            leixing = set()
        
        L = []
        cursor.execute("select * from jiankangshuju where $intelRecomColumn in ('%s"%("','").join(leixing)+"') union all select * from jiankangshuju where $intelRecomColumn not in('%s"%("','").join(leixing)+"')")
        desc = cursor.description
        data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()] 
        for online_dict in data_dict:
            for key in online_dict:
                if 'datetime.datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime(
                        "%Y-%m-%d %H:%M:%S")
                else:
                    pass
            L.append(online_dict)


        return JsonResponse({"code": 0, "msg": '',  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":5,"list": L[0:int(req_dict["limit"])]}})

#对日期进行排序
def order_time(data,type,xColumnName,rev):
    if type=="日":
        result_data = sorted(
            data,
            key=lambda x: (
                int(x[xColumnName].split("-")[0]),
                int(x[xColumnName].split("-")[1]),
                int(x[xColumnName].split("-")[2]),
            ),
            reverse=rev  # 设置排列
        )
    elif type=="月":
        result_data = sorted(
            data,
            key=lambda x: (
                int(x[xColumnName].split("-")[0]),
                int(x[xColumnName].split("-")[1])
            ),
            reverse=rev  # 设置排列
        )
    elif type=="年":
        result_data = sorted(
            data,
            key=lambda x: (
                int(x[xColumnName].split("-")[0]),  # 提取年份并转为整数
            ),
            reverse=rev  # 设置排列
        )
    else:
        result_data = sorted(data, key=lambda x: x[xColumnName], reverse=rev)
    return result_data


def jiankangshuju_group(request, columnName):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        # 使用rename字典映射字段名
        columnName = rename.get(columnName, columnName)

        # 无用字段黑名单（根据需求文档，这些统计无临床意义）
        useless_fields = ['xingming', 'xingbie', 'xiyanshi', 'yinjiushi', 'jiuzhenkeshi']
        if columnName in useless_fields:
            # 直接返回空数据，避免无用统计
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 导入模型和安全查询工具
        from .models import jiankangshuju
        from .safe_query import safe_parse_conditions, build_group_query

        try:
            # 安全解析查询条件
            conditions, q_objects = safe_parse_conditions(request, jiankangshuju, rename)

            # 构建安全的分组查询
            query_result = build_group_query(jiankangshuju, columnName, conditions, q_objects)

            # 转换结果格式
            L = []
            for item in query_result:
                # 处理可能的None值
                if item['total'] is None:
                    item['total'] = 0

                # 确保字段名与前端期望的一致
                result_item = {
                    columnName: item[columnName],
                    'total': item['total']
                }
                L.append(result_item)

            msg['data'] = L

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"查询失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 保持原有的排序和限制逻辑
        req_dict = request.session.get("req_dict")
        if "order" in req_dict:
            order = req_dict["order"]
            if order == "desc":
                msg['data'] = sorted(msg['data'], key=lambda x: x['total'], reverse=True)
            else:
                msg['data'] = sorted(msg['data'], key=lambda x: x['total'])
        else:
            msg['data'] = sorted(msg['data'], key=lambda x: x['total'], reverse=True)

        if "limit" in req_dict and int(req_dict["limit"]) < len(msg['data']):
            msg['data'] = msg['data'][:int(req_dict["limit"])]

        return JsonResponse(msg, encoder=CustomJsonEncoder)

# （按值统计）时间统计类型
def jiankangshuju_value(request, xColumnName, yColumnName, timeStatType):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        try:
            # 使用rename字典映射字段名
            xColumnName_safe = rename.get(xColumnName, xColumnName)
            yColumnName_safe = rename.get(yColumnName, yColumnName)

            # 导入模型
            from .models import jiankangshuju

            # 安全解析查询条件
            conditions, q_objects = safe_parse_conditions(request, jiankangshuju, rename)

            # 获取统计函数
            req_dict = request.session.get("req_dict", {})
            statistic_func = "sum"
            func_params = req_dict.get("func")
            if func_params == "平均":
                statistic_func = "avg"
            elif func_params == "最大":
                statistic_func = "max"
            elif func_params == "最小":
                statistic_func = "min"
            elif func_params == "总和":
                statistic_func = "count"

            # 构建安全的时间统计查询
            query_result = build_value_query(
                model_class=jiankangshuju,
                x_column=xColumnName_safe,
                y_column=yColumnName_safe,
                conditions=conditions,
                q_objects=q_objects,
                statistic_func=statistic_func,
                time_stat_type=timeStatType
            )

            # 处理结果格式，确保与原始接口兼容
            L = []
            for item in query_result:
                # 处理可能的None值
                if item.get('total') is None:
                    item['total'] = 0
                else:
                    # 保留2位小数（与原逻辑一致）
                    try:
                        item['total'] = round(float(item['total']), 2)
                    except (ValueError, TypeError):
                        item['total'] = 0

                # 处理日期时间格式
                for key in item:
                    if isinstance(item[key], datetime.datetime):
                        item[key] = item[key].strftime("%Y-%m-%d %H:%M:%S")

                L.append(item)

            msg['data'] = L

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"统计失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 保持原有的排序和限制逻辑
        req_dict = request.session.get("req_dict")
        if "order" in req_dict:
            order = req_dict["order"]
            orderType = req_dict.get("orderType")

            if orderType == 'x':
                if order == "desc":
                    msg['data'] = order_time(msg['data'], timeStatType, xColumnName_safe, True)
                else:
                    msg['data'] = order_time(msg['data'], timeStatType, xColumnName_safe, False)
            else:
                if order == "desc":
                    msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),
                                         key=lambda x: x['total'], reverse=True)
                else:
                    msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),
                                         key=lambda x: x['total'])

        if "limit" in req_dict and int(req_dict["limit"]) < len(msg['data']):
            msg['data'] = msg['data'][:int(req_dict["limit"])]

        return JsonResponse(msg, encoder=CustomJsonEncoder)

# 按值统计
def jiankangshuju_o_value(request, xColumnName, yColumnName):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        # 使用rename字典映射字段名
        xColumnName = rename.get(xColumnName, xColumnName)
        yColumnName = rename.get(yColumnName, yColumnName)

        # 导入模型和安全查询工具
        from .models import jiankangshuju
        from .safe_query import safe_parse_conditions, build_value_query

        try:
            # 安全解析查询条件
            conditions, q_objects = safe_parse_conditions(request, jiankangshuju, rename)

            # 获取统计函数
            req_dict = request.session.get("req_dict", {})
            statistic_func = "sum"
            func_params = req_dict.get("func")
            if func_params == "平均":
                statistic_func = "avg"
            elif func_params == "最大":
                statistic_func = "max"
            elif func_params == "最小":
                statistic_func = "min"
            elif func_params == "总和":
                statistic_func = "count"

            # 构建安全的按值统计查询
            query_result = build_value_query(
                model_class=jiankangshuju,
                x_column=xColumnName,
                y_column=yColumnName,
                conditions=conditions,
                q_objects=q_objects,
                statistic_func=statistic_func,
                time_stat_type=None
            )

            # 转换结果格式
            L = []
            for item in query_result:
                # 处理可能的None值
                if item['total'] is None:
                    item['total'] = 0
                else:
                    # 保留2位小数（与原逻辑一致）
                    try:
                        item['total'] = round(float(item['total']), 2)
                    except (ValueError, TypeError):
                        item['total'] = 0

                result_item = {
                    xColumnName: item[xColumnName],
                    'total': item['total']
                }
                L.append(result_item)

            msg['data'] = L

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"统计失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 保持原有的排序和限制逻辑
        req_dict = request.session.get("req_dict")
        if "order" in req_dict:
            order = req_dict["order"]
            if order == "desc":
                msg['data'] = sorted(msg['data'], key=lambda x: x['total'], reverse=True)
            else:
                msg['data'] = sorted(msg['data'], key=lambda x: x['total'])
        else:
            msg['data'] = sorted(msg['data'], key=lambda x: x['total'], reverse=True)

        if "limit" in req_dict and int(req_dict["limit"]) < len(msg['data']):
            msg['data'] = msg['data'][:int(req_dict["limit"])]

        return JsonResponse(msg, encoder=CustomJsonEncoder)

#（按值统计）时间统计类型(多)
def jiankangshuju_valueMul(request, xColumnName, timeStatType):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": []}

        try:
            # 使用rename字典映射字段名
            xColumnName_safe = rename.get(xColumnName, xColumnName)

            # 导入模型
            from .models import jiankangshuju

            # 安全解析查询条件
            conditions, q_objects = safe_parse_conditions(request, jiankangshuju, rename)

            # 获取统计函数
            req_dict = request.session.get("req_dict", {})
            statistic_func = "sum"
            func_params = req_dict.get("func")
            if func_params == "平均":
                statistic_func = "avg"
            elif func_params == "最大":
                statistic_func = "max"
            elif func_params == "最小":
                statistic_func = "min"
            elif func_params == "总和":
                statistic_func = "count"

            # 检查是否有多个y指标
            if 'yColumnNameMul' not in req_dict:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少yColumnNameMul参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 处理每个y指标
            for y_column in req_dict['yColumnNameMul'].split(','):
                y_column_safe = rename.get(y_column, y_column)

                # 构建安全的时间统计查询
                query_result = build_value_query(
                    model_class=jiankangshuju,
                    x_column=xColumnName_safe,
                    y_column=y_column_safe,
                    conditions=conditions,
                    q_objects=q_objects,
                    statistic_func=statistic_func,
                    time_stat_type=timeStatType
                )

                # 处理结果格式，确保与原始接口兼容
                L = []
                for item in query_result:
                    # 处理可能的None值
                    if item.get('total') is None:
                        item['total'] = 0
                    else:
                        # 保留2位小数（与原逻辑一致）
                        try:
                            item['total'] = round(float(item['total']), 2)
                        except (ValueError, TypeError):
                            item['total'] = 0

                    # 处理日期时间格式
                    for key in item:
                        if isinstance(item[key], datetime.datetime):
                            item[key] = item[key].strftime("%Y-%m-%d %H:%M:%S")

                    L.append(item)

                # 对结果进行排序（针对每个指标单独排序）
                order = req_dict.get('order')
                orderType = req_dict.get('orderType')
                if orderType == 'x':
                    if order == "desc":
                        L = order_time(L, timeStatType, xColumnName_safe, True)
                    else:
                        L = order_time(L, timeStatType, xColumnName_safe, False)
                else:
                    if order == "desc":
                        L = sorted((x for x in L if x['total'] is not None),
                                   key=lambda x: x['total'], reverse=True)
                    else:
                        L = sorted((x for x in L if x['total'] is not None),
                                   key=lambda x: x['total'])

                # 截取列表个数
                if "limit" in req_dict and int(req_dict["limit"]) < len(L):
                    L = L[:int(req_dict["limit"])]

                msg['data'].append(L)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"多指标统计失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        return JsonResponse(msg, encoder=CustomJsonEncoder)

#（按值统计(多)）
def jiankangshuju_o_valueMul(request, xColumnName):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": []}

        try:
            # 使用rename字典映射字段名
            xColumnName_safe = rename.get(xColumnName, xColumnName)

            # 导入模型
            from .models import jiankangshuju

            # 安全解析查询条件
            conditions, q_objects = safe_parse_conditions(request, jiankangshuju, rename)

            # 获取统计函数
            req_dict = request.session.get("req_dict", {})
            statistic_func = "sum"
            func_params = req_dict.get("func")
            if func_params == "平均":
                statistic_func = "avg"
            elif func_params == "最大":
                statistic_func = "max"
            elif func_params == "最小":
                statistic_func = "min"
            elif func_params == "总和":
                statistic_func = "count"

            # 检查是否有多个y指标
            if 'yColumnNameMul' not in req_dict:
                msg['code'] = crud_error_code
                msg['msg'] = "缺少yColumnNameMul参数"
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 处理每个y指标
            for y_column in req_dict['yColumnNameMul'].split(','):
                y_column_safe = rename.get(y_column, y_column)

                # 构建安全的多指标统计查询（非时间统计）
                query_result = build_value_query(
                    model_class=jiankangshuju,
                    x_column=xColumnName_safe,
                    y_column=y_column_safe,
                    conditions=conditions,
                    q_objects=q_objects,
                    statistic_func=statistic_func,
                    time_stat_type=None  # 非时间统计
                )

                # 处理结果格式，确保与原始接口兼容
                L = []
                for item in query_result:
                    # 处理可能的None值
                    if item.get('total') is None:
                        item['total'] = 0
                    else:
                        # 保留2位小数（与原逻辑一致）
                        try:
                            item['total'] = round(float(item['total']), 2)
                        except (ValueError, TypeError):
                            item['total'] = 0

                    # 处理日期时间格式
                    for key in item:
                        if isinstance(item[key], datetime.datetime):
                            item[key] = item[key].strftime("%Y-%m-%d %H:%M:%S")

                    L.append(item)

                msg['data'].append(L)

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"多指标统计失败: {str(e)}"
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_count(request):
    '''
    总数接口
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        # 导入模型和安全查询工具
        from .models import jiankangshuju
        from .safe_query import safe_parse_conditions

        try:
            # 安全解析查询条件
            conditions, q_objects = safe_parse_conditions(request, jiankangshuju, rename)

            # 使用ORM安全计数
            queryset = jiankangshuju.objects.all()

            # 应用条件字典
            if conditions:
                queryset = queryset.filter(**conditions)

            # 应用Q对象条件
            if q_objects:
                queryset = queryset.filter(q_objects)

            count = queryset.count()
            msg['data'] = count

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"计数失败: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


# CSV导入功能
def jiankangshuju_importCSV(request):
    '''
    CSV/TXT文件导入功能，支持智能字段映射、数据验证、预览
    参数：
    - file: CSV/TXT文件
    - preview: 是否仅预览（true/false），默认false
    - separator: 指定分隔符（可选，自动检测逗号、分号、制表符）
    - mapping: 自定义字段映射JSON（可选）
    '''
    request.funname = __name__ + "." + jiankangshuju_importCSV.__name__
    request.operation = "CSV导入健康数据"

    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        # 获取文件
        csv_file = request.FILES.get("file", None)
        if not csv_file:
            msg['code'] = 400
            msg["msg"] = '请上传CSV/TXT文件'
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 文件大小限制（100MB）
        if csv_file.size > 100 * 1024 * 1024:
            msg['code'] = 400
            msg["msg"] = '文件大小不能超过100MB'
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        # 获取参数
        preview = request.POST.get("preview", "false").lower() == "true"
        separator = request.POST.get("separator", "")  # 空字符串表示自动检测
        custom_mapping_json = request.POST.get("mapping", "")

        try:
            # 读取文件内容
            content = csv_file.read().decode('utf-8-sig')  # 处理BOM
            lines = content.splitlines()

            if not lines:
                msg['code'] = 400
                msg["msg"] = '文件为空'
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 自动检测分隔符
            def detect_separator(first_line):
                # 统计各种分隔符的出现次数
                comma_count = first_line.count(',')
                semicolon_count = first_line.count(';')
                tab_count = first_line.count('\t')
                pipe_count = first_line.count('|')

                # 选择出现次数最多的分隔符
                separators = [(comma_count, ','), (semicolon_count, ';'),
                             (tab_count, '\t'), (pipe_count, '|')]
                separators.sort(reverse=True)

                if separators[0][0] > 0:
                    return separators[0][1]
                return ','  # 默认逗号

            # 使用指定分隔符或自动检测
            if separator:
                sep = separator
            else:
                sep = detect_separator(lines[0])

            # 解析CSV
            csv_reader = csv.reader(lines, delimiter=sep)
            rows = list(csv_reader)

            if len(rows) < 1:
                msg['code'] = 400
                msg["msg"] = '文件没有数据行'
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 获取列标题（第一行）
            headers = [str(col).strip() for col in rows[0]]

            # 智能字段映射：将CSV列标题映射到数据库字段
            field_mapping = {}  # csv列索引 -> 数据库字段名
            unmapped_columns = []

            # 如果有自定义映射，使用自定义映射
            custom_mapping = {}
            if custom_mapping_json:
                try:
                    custom_mapping = json.loads(custom_mapping_json)
                except:
                    pass

            for i, header in enumerate(headers):
                mapped = False

                # 首先检查自定义映射
                if header in custom_mapping:
                    db_field = custom_mapping[header]
                    if db_field in csv_field_mapping:  # 验证字段存在
                        field_mapping[i] = db_field
                        mapped = True

                # 然后使用智能映射
                if not mapped:
                    for db_field, aliases in csv_field_mapping.items():
                        if header in aliases:
                            field_mapping[i] = db_field
                            mapped = True
                            break

                if not mapped:
                    unmapped_columns.append(header)

            # 数据验证规则
            validation_rules = {
                "huanzhe": {"required": True, "type": str},
                "xingming": {"required": True, "type": str},
                "xingbie": {"required": False, "type": str, "values": ["男", "女", "Male", "Female", "M", "F"]},
                "nianling": {"required": False, "type": (int, float), "range": (0, 150)},
                "shengao": {"required": False, "type": (int, float), "range": (30, 250)},  # cm
                "tizhong": {"required": False, "type": (int, float), "range": (2, 300)},  # kg
                "xueyashousuoya": {"required": False, "type": (int, float), "range": (50, 300)},  # mmHg
                "xueyashuzhangya": {"required": False, "type": (int, float), "range": (30, 200)},  # mmHg
                "xinlv": {"required": False, "type": (int, float), "range": (30, 200)},  # bpm
                "xuetangzhi": {"required": False, "type": (int, float), "range": (1, 50)},  # mmol/L
                "danguchun": {"required": False, "type": (int, float), "range": (0, 1000)},  # mg/dL
                "kangfupingfen": {"required": False, "type": (int, float), "range": (0, 100)},
            }

            # 预览模式：只返回前10行数据和映射信息
            if preview:
                preview_data = []
                error_messages = []

                # 检查前10行数据（或所有行，如果少于10行）
                preview_rows = min(10, len(rows) - 1) if len(rows) > 1 else 0

                for row_idx in range(1, min(1 + preview_rows, len(rows))):
                    row_data = {}
                    validation_errors = []

                    for col_idx, db_field in field_mapping.items():
                        if col_idx < len(rows[row_idx]):
                            value = rows[row_idx][col_idx].strip()
                            if value == '':
                                value = None
                            row_data[db_field] = value

                            # 数据验证
                            if db_field in validation_rules and value not in (None, ''):
                                rule = validation_rules[db_field]
                                try:
                                    # 类型检查
                                    if "type" in rule:
                                        expected_type = rule["type"]
                                        if expected_type == str:
                                            # 字符串类型，直接使用
                                            pass
                                        else:
                                            # 数字类型（int或float）
                                            try:
                                                # 尝试转换为数字
                                                num_value = float(value)
                                                # 如果期望int且值是整数，则转换为int
                                                if expected_type == int or (isinstance(expected_type, tuple) and int in expected_type):
                                                    # 检查是否为整数
                                                    if num_value.is_integer():
                                                        num_value = int(num_value)
                                                    else:
                                                        # 如果是float但期望int，可能报错？这里我们允许float转为int（截断）
                                                        num_value = int(num_value)
                                            except (ValueError, TypeError):
                                                validation_errors.append(f"列'{db_field}'值'{value}'不是有效数字")
                                                continue

                                            # 范围检查
                                            if "range" in rule:
                                                min_val, max_val = rule["range"]
                                                if num_value < min_val or num_value > max_val:
                                                    validation_errors.append(f"列'{db_field}'值'{value}'超出范围({min_val}-{max_val})")

                                            # 值检查
                                            if "values" in rule:
                                                if value not in rule["values"]:
                                                    validation_errors.append(f"列'{db_field}'值'{value}'不在允许值{rule['values']}内")

                                except Exception as e:
                                    validation_errors.append(f"列'{db_field}'验证错误: {str(e)}")

                    # 检查必填字段
                    for db_field, rule in validation_rules.items():
                        if rule.get("required", False) and db_field not in row_data:
                            validation_errors.append(f"必填字段'{db_field}'缺失")

                    preview_data.append({
                        "row": row_idx,
                        "data": row_data,
                        "errors": validation_errors
                    })

                    if validation_errors:
                        error_messages.extend([f"第{row_idx}行: {err}" for err in validation_errors])

                msg['data'] = {
                    "preview": True,
                    "total_rows": len(rows) - 1,
                    "preview_rows": preview_rows,
                    "headers": headers,
                    "field_mapping": {str(i): db_field for i, db_field in field_mapping.items()},
                    "unmapped_columns": unmapped_columns,
                    "preview_data": preview_data,
                    "validation_errors": error_messages,
                    "separator": sep
                }

                if unmapped_columns:
                    msg['msg'] = f"检测到未映射的列: {', '.join(unmapped_columns)}"
                if error_messages:
                    msg['msg'] = f"预览中发现{len(error_messages)}个验证错误"

                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 实际导入模式
            else:
                imported_count = 0
                error_count = 0
                error_details = []

                for row_idx in range(1, len(rows)):
                    req_dict = {}
                    row_errors = []

                    # 构建数据字典
                    for col_idx, db_field in field_mapping.items():
                        if col_idx < len(rows[row_idx]):
                            value = rows[row_idx][col_idx].strip()
                            if value == '':
                                value = None
                            req_dict[db_field] = value

                            # 数据验证
                            if db_field in validation_rules and value not in (None, ''):
                                rule = validation_rules[db_field]
                                try:
                                    if "type" in rule:
                                        expected_type = rule["type"]
                                        if expected_type != str:
                                            # 数字类型（int或float）
                                            try:
                                                num_value = float(value)
                                                # 如果期望int或元组中包含int，则转换为int
                                                if expected_type == int or (isinstance(expected_type, tuple) and int in expected_type):
                                                    # 检查是否为整数
                                                    if num_value.is_integer():
                                                        num_value = int(num_value)
                                                    else:
                                                        # 如果是float但期望int，转换为int（截断）
                                                        num_value = int(num_value)
                                                req_dict[db_field] = str(num_value)  # 存储为字符串以匹配模型
                                            except (ValueError, TypeError):
                                                row_errors.append(f"列'{db_field}'值'{value}'不是有效数字")
                                                continue

                                            if "range" in rule:
                                                min_val, max_val = rule["range"]
                                                if num_value < min_val or num_value > max_val:
                                                    row_errors.append(f"列'{db_field}'值'{value}'超出范围({min_val}-{max_val})")

                                except Exception as e:
                                    row_errors.append(f"列'{db_field}'验证错误: {str(e)}")

                    # 检查必填字段
                    for db_field, rule in validation_rules.items():
                        if rule.get("required", False):
                            if db_field not in req_dict or req_dict.get(db_field) in (None, ''):
                                row_errors.append(f"必填字段'{db_field}'缺失")

                    # 如果有错误，记录并跳过
                    if row_errors:
                        error_count += 1
                        error_details.append({
                            "row": row_idx,
                            "errors": row_errors,
                            "data": req_dict
                        })
                        continue

                    # 导入数据
                    try:
                        # 调用现有的createbyreq方法
                        result = jiankangshuju.createbyreq(jiankangshuju, jiankangshuju, req_dict, "否")
                        if isinstance(result, Exception):
                            error_count += 1
                            error_details.append({
                                "row": row_idx,
                                "errors": [str(result)],
                                "data": req_dict
                            })
                        else:
                            imported_count += 1
                    except Exception as e:
                        error_count += 1
                        error_details.append({
                            "row": row_idx,
                            "errors": [str(e)],
                            "data": req_dict
                        })

                msg['data'] = {
                    "preview": False,
                    "total_rows": len(rows) - 1,
                    "imported_count": imported_count,
                    "error_count": error_count,
                    "unmapped_columns": unmapped_columns,
                    "separator": sep
                }

                if error_details:
                    msg['data']["error_details"] = error_details[:10]  # 只返回前10个错误详情

                msg['msg'] = f"导入完成: 成功 {imported_count} 条，失败 {error_count} 条"

                if unmapped_columns:
                    msg['msg'] += f"。未映射列: {', '.join(unmapped_columns)}"

                return JsonResponse(msg, encoder=CustomJsonEncoder)

        except UnicodeDecodeError:
            msg['code'] = 400
            msg["msg"] = '文件编码错误，请使用UTF-8编码'
            return JsonResponse(msg, encoder=CustomJsonEncoder)
        except Exception as e:
            msg['code'] = 500
            msg["msg"] = f'导入失败: {str(e)}'
            return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangshuju_search_patients(request):
    """
    搜索患者列表（用于智能报告等功能的患者选择）
    POST参数:
    - searchField: 搜索字段名（如 xingming, huanzhe）
    - searchValue: 搜索关键词
    - page: 页码（默认1）
    - limit: 每页数量（默认20）
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {"list": [], "total": 0, "page": 1, "limit": 20}}

        try:
            req_dict = request.session.get("req_dict", {})

            # 解析POST请求体
            if request.method == "POST":
                import json as json_module
                try:
                    post_data = json_module.loads(request.body.decode('utf-8'))
                    req_dict.update(post_data)
                except:
                    post_data = request.POST.dict()
                    req_dict.update(post_data)

            search_field = req_dict.get("searchField", "xingming")
            search_value = req_dict.get("searchValue", "")
            page = int(req_dict.get("page", 1))
            limit = int(req_dict.get("limit", 20))

            if not search_value:
                msg['data']['list'] = []
                return JsonResponse(msg, encoder=CustomJsonEncoder)

            # 构建查询 - 使用 OR 组合多个字段的模糊搜索
            q = Q()
            search_fields = ['xingming', 'huanzhe']  # 可能的搜索字段

            # 如果指定了搜索字段，只搜索该字段
            if search_field:
                field_name = search_field
                if hasattr(jiankangshuju, field_name):
                    q |= Q(**{'{}__icontains'.format(field_name): search_value})
            else:
                # 默认搜索多个字段（OR关系）
                for field in search_fields:
                    if hasattr(jiankangshuju, field):
                        q |= Q(**{'{}__icontains'.format(field): search_value})

            # 执行查询 - 去重（按huanzhe去重）
            all_patients = jiankangshuju.objects.filter(q).order_by('-addtime')

            # 按患者ID去重，保留每个患者最新的记录
            seen_huanzhe = set()
            unique_patients = []
            for patient in all_patients:
                if patient.huanzhe not in seen_huanzhe:
                    seen_huanzhe.add(patient.huanzhe)
                    unique_patients.append(patient)

            # 分页
            total = len(unique_patients)
            start_idx = (page - 1) * limit
            end_idx = start_idx + limit
            page_patients = unique_patients[start_idx:end_idx]

            # 转换数据格式
            patient_list = []
            for p in page_patients:
                patient_list.append({
                    'huanzhe': p.huanzhe,
                    'xingming': p.xingming,
                    'xingbie': p.xingbie,
                    'nianling': p.nianling,
                    'shengao': p.shengao,
                    'tizhong': p.tizhong,
                    'addtime': p.addtime.strftime("%Y-%m-%d %H:%M:%S") if p.addtime else ''
                })

            msg['data'] = {
                "list": patient_list,
                "total": total,
                "page": page,
                "limit": limit
            }

        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = f"搜索患者失败: {str(e)}"
            logging.error(f"搜索患者失败: {str(e)}", exc_info=True)

        return JsonResponse(msg, encoder=CustomJsonEncoder)




