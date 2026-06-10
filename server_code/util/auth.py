# coding:utf-8
# author:ila
import base64, copy, time
from django.http import JsonResponse
from django.apps import apps

from util.codes import *
from util import message as mes


class Auth(object):
    def authenticate(self, model, req_dict):
        """
        用户登录，登录成功返回token；登录失败返回失败原因
        :param username:账号
        :param password:密码
        :return: json
        """
        msg = {'code': normal_code, 'msg': mes.normal_code, 'data': {}}
        tablename = model.__tablename__
        # 只存储必要的字段，避免token过大
        params_minimal = {
            "id": req_dict.get("id"),
        }
        # 获取登录字段名（不同表的登录字段不同：yonghu是yonghuzhanghao，yisheng是zhanghao）
        try:
            login_column = model.__loginUserColumn__
            params_minimal[login_column] = req_dict.get(login_column)
        except:
            pass
        encode_dict = {
            "tablename": tablename,
            "params": params_minimal,
            "expire_time": time.time() + 3600  # 1小时过期
        }

        encode_str = base64.b64encode(str(encode_dict).encode("utf-8"))
        msg['data']["id"] = req_dict.get("id")
        msg["id"] = req_dict.get("id")
        # 获取登录字段名（用于后续权限校验）
        try:
            login_column = model.__loginUserColumn__
        except:
            login_column = None
        if login_column:
            msg['data']["login_column"] = login_column
            msg['data'][login_column] = req_dict.get(login_column)
        msg['token'] = encode_str.decode('utf-8')
        return JsonResponse(msg)

    def identify(self, request):
        """
        用户鉴权
        :param request:本次请求对象
        :return: list
        """

        msg = {'code': normal_code, 'msg': mes.normal_code, 'data': {}}
        # django的header被处理过了
        token = request.META.get('HTTP_TOKEN')

        if token  and token !="null":

            auth_token = copy.deepcopy(token)

            decoded_bytes = base64.b64decode(auth_token)
            try:
                decode_str = decoded_bytes.decode("utf-8")
            except UnicodeDecodeError:
                decode_str = decoded_bytes.decode("gbk")
            decode_str=decode_str.replace('"null"','""').replace('null','""')
            decode_dict = eval(decode_str)

            # 检查Token是否过期
            expire_time = decode_dict.get("expire_time")
            if expire_time and time.time() > expire_time:
                msg['code'] = 401
                msg['msg'] = '登录已过期，请重新登录'
                return msg

            tablename2 = decode_dict.get("tablename")

            params2 = decode_dict.get("params",{})

            datas=None
            allModels = apps.get_app_config('main').get_models()
            for model in allModels:
                if model.__tablename__ == tablename2:
                    datas = model.getbyparams(model, model, params2)

            if not datas:
                msg['code'] = 401
                msg['msg'] = '找不到该用户信息'
                result = msg
            else:
                request.session['tablename'] = tablename2
                request.session['params'] = params2
                msg['msg'] = '身份验证通过。'
                result = msg
        else:
            msg['code'] = 401
            msg['msg'] = '请先登录'
            result = msg
        return result
