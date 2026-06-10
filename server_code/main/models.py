#coding:utf-8
__author__ = "ila"
from django.db import models

from .model import BaseModel

from datetime import datetime



class config(BaseModel):
    __doc__ = u'''config'''
    __tablename__ = 'config'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称',db_column='name')
    value=models.TextField   (  null=True, unique=False, verbose_name='值',db_column='value')
    url=models.TextField   (  null=True, unique=False, verbose_name='链接',db_column='url')
    '''
    name=VARCHAR
    value=Text
    url=Text
    '''
    class Meta:
        db_table = 'config'
        verbose_name = verbose_name_plural = '轮播图'
class menu(BaseModel):
    __doc__ = u'''menu'''
    __tablename__ = 'menu'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    menujson=models.TextField   ( null=False, unique=False, verbose_name='菜单',db_column='menujson')
    '''
    menujson=Text
    '''
    class Meta:
        db_table = 'menu'
        verbose_name = verbose_name_plural = '菜单'
class users(BaseModel):
    __doc__ = u'''users'''
    __tablename__ = 'users'



    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='username'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='是' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户名',db_column='username')
    password=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码',db_column='password')
    role=models.CharField ( max_length=255, null=True, unique=False,default='管理员', verbose_name='角色',db_column='role')
    '''
    username=VARCHAR
    password=VARCHAR
    role=VARCHAR
    '''
    class Meta:
        db_table = 'users'
        verbose_name = verbose_name_plural = '管理员'
class news(BaseModel):
    __doc__ = u'''news'''
    __tablename__ = 'news'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题',db_column='title')
    introduction=models.TextField   (  null=True, unique=False, verbose_name='简介',db_column='introduction')
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片',db_column='picture')
    content=models.TextField   ( null=False, unique=False, verbose_name='内容',db_column='content')
    '''
    title=VARCHAR
    introduction=Text
    picture=Text
    content=Text
    '''
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = '公告'
class forum(BaseModel):
    __doc__ = u'''forum'''
    __tablename__ = 'forum'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255, null=True, unique=False, verbose_name='帖子标题',db_column='title')
    content=models.TextField   ( null=False, unique=False, verbose_name='帖子内容',db_column='content')
    parentid=models.BigIntegerField  (  null=True, unique=False, verbose_name='父节点id',db_column='parentid')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    username=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名',db_column='username')
    avatarurl=models.TextField   (  null=True, unique=False, verbose_name='头像',db_column='avatarurl')
    isdone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='状态',db_column='isdone')
    isTop=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否置顶',db_column='is_top')
    topTime=models.DateTimeField  (  null=True, unique=False, verbose_name='置顶时间',db_column='top_time')
    typeName=models.CharField ( max_length=255, null=True, unique=False, verbose_name='分类名称',db_column='type_name')
    cover=models.TextField   (  null=True, unique=False, verbose_name='封面',db_column='cover')
    isAnonymous=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否匿名',db_column='is_anonymous')
    isDel=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否删除',db_column='is_del')
    '''
    title=VARCHAR
    content=Text
    parentid=BigInteger
    userid=BigInteger
    username=VARCHAR
    avatarurl=Text
    isdone=VARCHAR
    isTop=Integer
    topTime=DateTime
    typeName=VARCHAR
    cover=Text
    isAnonymous=Integer
    isDel=Integer
    '''
    class Meta:
        db_table = 'forum'
        verbose_name = verbose_name_plural = '社区互动'
class forum_type(BaseModel):
    __doc__ = u'''forum_type'''
    __tablename__ = 'forumType'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    typeName=models.CharField ( max_length=255, null=True, unique=False, verbose_name='分类名称',db_column='type_name')
    '''
    typeName=VARCHAR
    '''
    class Meta:
        db_table = 'forum_type'
        verbose_name = verbose_name_plural = '论坛类型'
class forum_report(BaseModel):
    __doc__ = u'''forum_report'''
    __tablename__ = 'forumReport'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    forumId=models.BigIntegerField  (  null=True, unique=False, verbose_name='论坛Id',db_column='forum_id')
    title=models.CharField ( max_length=255, null=True, unique=False, verbose_name='帖子标题',db_column='title')
    reportUserid=models.BigIntegerField  ( null=False, unique=False, verbose_name='举报人id',db_column='report_userid')
    reportUsername=models.CharField ( max_length=255, null=True, unique=False, verbose_name='举报人账号',db_column='report_username')
    reportedUserid=models.BigIntegerField  ( null=False, unique=False, verbose_name='被举报人id',db_column='reported_userid')
    reportedUsername=models.CharField ( max_length=255, null=True, unique=False, verbose_name='被举报人账号',db_column='reported_username')
    reason=models.TextField   ( null=False, unique=False, verbose_name='举报原因',db_column='reason')
    images=models.TextField   (  null=True, unique=False, verbose_name='举报图片',db_column='images')
    suggestion=models.TextField   ( null=False, unique=False, verbose_name='处理建议',db_column='suggestion')
    status=models.CharField ( max_length=255, null=True, unique=False,default='待处理', verbose_name='处理状态',db_column='status')
    reportType=models.CharField ( max_length=255, null=True, unique=False,default='主题帖举报', verbose_name='举报类型',db_column='report_type')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    '''
    forumId=BigInteger
    title=VARCHAR
    reportUserid=BigInteger
    reportUsername=VARCHAR
    reportedUserid=BigInteger
    reportedUsername=VARCHAR
    reason=Text
    images=Text
    suggestion=Text
    status=VARCHAR
    reportType=VARCHAR
    userid=BigInteger
    '''
    class Meta:
        db_table = 'forum_report'
        verbose_name = verbose_name_plural = '论坛举报'
class chat(BaseModel):
    __doc__ = u'''chat'''
    __tablename__ = 'chat'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    adminid=models.BigIntegerField  (  null=True, unique=False, verbose_name='管理员id',db_column='adminid')
    ask=models.TextField   (  null=True, unique=False, verbose_name='提问内容',db_column='ask')
    reply=models.TextField   (  null=True, unique=False, verbose_name='回复内容',db_column='reply')
    isreply=models.IntegerField  (  null=True, unique=False, verbose_name='是否回复',db_column='isreply')
    adminTableName=models.CharField ( max_length=255, null=True, unique=False, verbose_name='管理表',db_column='admin_table_name')
    userTableName=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户表',db_column='user_table_name')
    isRead=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='已读1/未读0',db_column='is_read')
    userName=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名',db_column='user_name')
    userImage=models.TextField   (  null=True, unique=False, verbose_name='用户头像',db_column='user_image')
    type=models.IntegerField  (  null=True, unique=False,default='1', verbose_name='内容(1:文本,2:图片,3:视频,4:文件,5:表情)',db_column='type')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id',db_column='userid')
    '''
    adminid=BigInteger
    ask=Text
    reply=Text
    isreply=Integer
    adminTableName=VARCHAR
    userTableName=VARCHAR
    isRead=Integer
    userName=VARCHAR
    userImage=Text
    type=Integer
    userid=BigInteger
    '''
    class Meta:
        db_table = 'chat'
        verbose_name = verbose_name_plural = 'AI客服'
class chathelper(BaseModel):
    __doc__ = u'''chathelper'''
    __tablename__ = 'chathelper'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    ask=models.CharField ( max_length=255, null=True, unique=False, verbose_name='提问内容',db_column='ask')
    reply=models.TextField   (  null=True, unique=False, verbose_name='回复内容',db_column='reply')
    '''
    ask=VARCHAR
    reply=Text
    '''
    class Meta:
        db_table = 'chathelper'
        verbose_name = verbose_name_plural = '聊天助手'
class syslog(BaseModel):
    __doc__ = u'''syslog'''
    __tablename__ = 'syslog'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户名',db_column='username')
    operation=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户操作',db_column='operation')
    method=models.CharField ( max_length=255, null=True, unique=False, verbose_name='请求方法',db_column='method')
    params=models.TextField   (  null=True, unique=False, verbose_name='请求参数',db_column='params')
    time=models.BigIntegerField  (  null=True, unique=False, verbose_name='请求时长(毫秒)',db_column='time')
    ip=models.CharField ( max_length=255, null=True, unique=False, verbose_name='ip地址',db_column='ip')
    '''
    username=VARCHAR
    operation=VARCHAR
    method=VARCHAR
    params=Text
    time=BigInteger
    ip=VARCHAR
    '''
    class Meta:
        db_table = 'syslog'
        verbose_name = verbose_name_plural = '操作日志'
class popup_remind(BaseModel):
    __doc__ = u'''popup_remind'''
    __tablename__ = 'popupRemind'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='是'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='发布人用户ID',db_column='userid')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题',db_column='title')
    type=models.CharField ( max_length=255, null=True, unique=False,default='私人', verbose_name='类型',db_column='type')
    brief=models.TextField   (  null=True, unique=False, verbose_name='简介',db_column='brief')
    content=models.TextField   (  null=True, unique=False, verbose_name='内容',db_column='content')
    remindTime=models.DateTimeField  (  null=True, unique=False, verbose_name='提醒时间',db_column='remind_time')
    '''
    userid=BigInteger
    title=VARCHAR
    type=VARCHAR
    brief=Text
    content=Text
    remindTime=DateTime
    '''
    class Meta:
        db_table = 'popup_remind'
        verbose_name = verbose_name_plural = '弹窗提醒'
class sensitive_word(BaseModel):
    __doc__ = u'''sensitive_word'''
    __tablename__ = 'sensitiveWord'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    content=models.CharField ( max_length=255, null=True, unique=False,default='神经病,妈的,弱智', verbose_name='内容',db_column='content')
    '''
    content=VARCHAR
    '''
    class Meta:
        db_table = 'sensitive_word'
        verbose_name = verbose_name_plural = '敏感词'
class yonghu(BaseModel):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='yonghuzhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='yonghuzhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yonghuzhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='用户账号',db_column='yonghuzhanghao')
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码',db_column='mima')
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像',db_column='touxiang')
    yonghuxingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='用户姓名',db_column='yonghuxingming')
    xingbie=models.CharField ( max_length=255,null=False, unique=False, verbose_name='性别',db_column='xingbie')
    shoujihaoma=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机号码',db_column='shoujihaoma')
    nianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='年龄',db_column='nianling')
    jinjilianxiren=models.CharField ( max_length=255, null=True, unique=False, verbose_name='紧急联系人',db_column='jinjilianxiren')
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核',db_column='sfsh')
    shhf=models.TextField   (  null=True, unique=False, verbose_name='回复内容',db_column='shhf')
    maxPasswordWrong=models.IntegerField  ( null=False, unique=False,default='-1', verbose_name='最大密码输错次数',db_column='max_password_wrong')
    isLocked=models.IntegerField  ( null=False, unique=False,default='0', verbose_name='用户锁定状态',db_column='is_locked')
    '''
    yonghuzhanghao=VARCHAR
    mima=VARCHAR
    touxiang=Text
    yonghuxingming=VARCHAR
    xingbie=VARCHAR
    shoujihaoma=VARCHAR
    nianling=VARCHAR
    jinjilianxiren=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    maxPasswordWrong=Integer
    isLocked=Integer
    '''
    class Meta:
        db_table = 'yonghu'
        verbose_name = verbose_name_plural = '用户'
class yisheng(BaseModel):
    __doc__ = u'''yisheng'''
    __tablename__ = 'yisheng'

    __loginUser__='zhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='zhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    zhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='账号',db_column='zhanghao')
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码',db_column='mima')
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像',db_column='touxiang')
    xingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='姓名',db_column='xingming')
    xingbie=models.CharField ( max_length=255,null=False, unique=False, verbose_name='性别',db_column='xingbie')
    shoujihaoma=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机号码',db_column='shoujihaoma')
    yishizheng=models.TextField   (  null=True, unique=False, verbose_name='医师证',db_column='yishizheng')
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核',db_column='sfsh')
    shhf=models.TextField   (  null=True, unique=False, verbose_name='回复内容',db_column='shhf')
    '''
    zhanghao=VARCHAR
    mima=VARCHAR
    touxiang=Text
    xingming=VARCHAR
    xingbie=VARCHAR
    shoujihaoma=VARCHAR
    yishizheng=Text
    sfsh=VARCHAR
    shhf=Text
    '''
    class Meta:
        db_table = 'yisheng'
        verbose_name = verbose_name_plural = '医生'
class gerenjiankangxinxi(BaseModel):
    __doc__ = u'''gerenjiankangxinxi'''
    __tablename__ = 'gerenjiankangxinxi'



    __authTables__={'yonghuzhanghao':'yonghu','zhanghao':'yisheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yonghuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户账号',db_column='yonghuzhanghao')
    yonghuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户姓名',db_column='yonghuxingming')
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别',db_column='xingbie')
    nianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='年龄',db_column='nianling')
    xuezhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='血脂',db_column='xuezhi')
    xuetang=models.CharField ( max_length=255,null=False, unique=False, verbose_name='血糖',db_column='xuetang')
    xueya=models.CharField ( max_length=255, null=True, unique=False, verbose_name='血压',db_column='xueya')
    maibo=models.CharField ( max_length=255, null=True, unique=False, verbose_name='脉搏',db_column='maibo')
    tizhong=models.CharField ( max_length=255, null=True, unique=False, verbose_name='体重',db_column='tizhong')
    xinlv=models.CharField ( max_length=255, null=True, unique=False, verbose_name='心率',db_column='xinlv')
    bushu=models.CharField ( max_length=255, null=True, unique=False, verbose_name='步数',db_column='bushu')
    shuimianshizhang=models.CharField ( max_length=255, null=True, unique=False, verbose_name='睡眠时长',db_column='shuimianshizhang')
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号',db_column='zhanghao')
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名',db_column='xingming')
    jilushijian=models.DateTimeField  (  null=True, unique=False, verbose_name='记录时间',db_column='jilushijian')
    '''
    yonghuzhanghao=VARCHAR
    yonghuxingming=VARCHAR
    xingbie=VARCHAR
    nianling=VARCHAR
    xuezhi=VARCHAR
    xuetang=VARCHAR
    xueya=VARCHAR
    maibo=VARCHAR
    tizhong=VARCHAR
    xinlv=VARCHAR
    bushu=VARCHAR
    shuimianshizhang=VARCHAR
    zhanghao=VARCHAR
    xingming=VARCHAR
    jilushijian=DateTime
    '''
    class Meta:
        db_table = 'gerenjiankangxinxi'
        verbose_name = verbose_name_plural = '个人健康信息'
class jiankangshuju(BaseModel):
    __doc__ = u'''jiankangshuju'''
    __tablename__ = 'jiankangshuju'

    __sort__ = 'addtime'  # 默认排序字段（该表没有id字段，主键是huanzhe）



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    huanzhe=models.CharField ( max_length=255, primary_key=True, null=False, unique=True, verbose_name='患者ID',db_column='huanzhe')
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名',db_column='xingming')
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别',db_column='xingbie')
    nianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='年龄',db_column='nianling')
    shengao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='身高(cm)',db_column='shengao')
    tizhong=models.CharField ( max_length=255, null=True, unique=False, verbose_name='体重(kg）',db_column='tizhong')
    xueyashousuoya=models.CharField ( max_length=255, null=True, unique=False, verbose_name='血压收缩压(mmHg)',db_column='xueyashousuoya')
    xueyashuzhangya=models.CharField ( max_length=255, null=True, unique=False, verbose_name='血压舒张压(mmHg)',db_column='xueyashuzhangya')
    xinlv=models.IntegerField  (  null=True, unique=False, verbose_name='心率(次/分钟)',db_column='xinlv')
    xuetangzhi=models.IntegerField  (  null=True, unique=False, verbose_name='血糖值(mmol/L)',db_column='xuetangzhi')
    danguchun=models.IntegerField  (  null=True, unique=False, verbose_name='胆固醇(mg/dL)',db_column='danguchun')
    jiuzhenkeshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='就诊科室',db_column='jiuzhenkeshi')
    jiuzhenleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='就诊类型',db_column='jiuzhenleixing')
    jibingleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='疾病类型',db_column='jibingleixing')
    xiyanshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='吸烟史',db_column='xiyanshi')
    yinjiushi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='饮酒史',db_column='yinjiushi')
    yundongpinlv=models.CharField ( max_length=255, null=True, unique=False, verbose_name='运动频率',db_column='yundongpinlv')
    shuimianshizhang=models.CharField ( max_length=255, null=True, unique=False, verbose_name='睡眠时长(小时/天)',db_column='shuimianshizhang')
    guominshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='过敏史',db_column='guominshi')
    jiazubingshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='家族病史',db_column='jiazubingshi')
    yiliaofeiyong=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医疗费用(元)',db_column='yiliaofeiyong')
    kangfupingfen=models.FloatField   (  null=True, unique=False, verbose_name='康复评分',db_column='kangfupingfen')
    zhuanjia_id=models.CharField ( max_length=255, null=True, unique=False, verbose_name='主治医生账号',db_column='zhuanjia_id')
    zhuanjia_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='主治医生姓名',db_column='zhuanjia_name')
    xuezhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='血脂',db_column='xuezhi')
    maibo=models.CharField ( max_length=255, null=True, unique=False, verbose_name='脉搏',db_column='maibo')
    bushu=models.CharField ( max_length=255, null=True, unique=False, verbose_name='步数',db_column='bushu')
    '''
    huanzhe=VARCHAR PRIMARY KEY
    xingming=VARCHAR
    xingbie=VARCHAR
    nianling=VARCHAR
    shengao=VARCHAR
    tizhong=VARCHAR
    xueyashousuoya=VARCHAR
    xueyashuzhangya=VARCHAR
    xinlv=Integer
    xuetangzhi=Integer
    danguchun=Integer
    jiuzhenkeshi=VARCHAR
    jiuzhenleixing=VARCHAR
    jibingleixing=VARCHAR
    xiyanshi=VARCHAR
    yinjiushi=VARCHAR
    yundongpinlv=VARCHAR
    shuimianshizhang=VARCHAR
    guominshi=VARCHAR
    jiazubingshi=VARCHAR
    yiliaofeiyong=VARCHAR
    kangfupingfen=Float
    xuezhi=VARCHAR
    maibo=VARCHAR
    bushu=VARCHAR
    '''
    class Meta:
        db_table = 'jiankangshuju'
        verbose_name = verbose_name_plural = '健康数据'
class jiankangbaogao(BaseModel):
    __doc__ = u'''jiankangbaogao'''
    __tablename__ = 'jiankangbaogao'



    __authTables__={'yonghuzhanghao':'yonghu','zhanghao':'yisheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    baogaobianhao=models.CharField ( max_length=255, null=True,unique=True, verbose_name='报告编号',db_column='baogaobianhao')
    yonghuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户账号',db_column='yonghuzhanghao')
    yonghuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户姓名',db_column='yonghuxingming')
    nianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='年龄',db_column='nianling')
    baogaofujian=models.TextField   (  null=True, unique=False, verbose_name='报告附件',db_column='baogaofujian')
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号',db_column='zhanghao')
    fengxiandengji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='风险等级',db_column='fengxiandengji')
    jiankangjianyi=models.TextField   (  null=True, unique=False, verbose_name='健康建议',db_column='jiankangjianyi')
    fabushijian=models.DateTimeField  (  null=True, unique=False, verbose_name='发布时间',db_column='fabushijian')
    '''
    baogaobianhao=VARCHAR
    yonghuzhanghao=VARCHAR
    yonghuxingming=VARCHAR
    nianling=VARCHAR
    baogaofujian=Text
    zhanghao=VARCHAR
    fengxiandengji=VARCHAR
    jiankangjianyi=Text
    fabushijian=DateTime
    '''
    class Meta:
        db_table = 'jiankangbaogao'
        verbose_name = verbose_name_plural = '健康报告'
class suifangjihua(BaseModel):
    __doc__ = u'''suifangjihua'''
    __tablename__ = 'suifangjihua'



    __authTables__={'yonghuzhanghao':'yonghu','zhanghao':'yisheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yonghuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户账号',db_column='yonghuzhanghao')
    yonghuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户姓名',db_column='yonghuxingming')
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别',db_column='xingbie')
    nianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='年龄',db_column='nianling')
    jihuapinci=models.CharField ( max_length=255, null=True, unique=False, verbose_name='计划频次',db_column='jihuapinci')
    suifangmoshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='随访模式',db_column='suifangmoshi')
    suifangneirong=models.TextField   (  null=True, unique=False, verbose_name='随访内容',db_column='suifangneirong')
    jihuashijian=models.DateField   (  null=True, unique=False, verbose_name='计划时间',db_column='jihuashijian')
    fabushijian=models.DateField   (  null=True, unique=False, verbose_name='发布时间',db_column='fabushijian')
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号',db_column='zhanghao')
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名',db_column='xingming')
    '''
    yonghuzhanghao=VARCHAR
    yonghuxingming=VARCHAR
    xingbie=VARCHAR
    nianling=VARCHAR
    jihuapinci=VARCHAR
    suifangmoshi=VARCHAR
    suifangneirong=Text
    jihuashijian=Date
    fabushijian=Date
    zhanghao=VARCHAR
    xingming=VARCHAR
    '''
    class Meta:
        db_table = 'suifangjihua'
        verbose_name = verbose_name_plural = '随访计划'
class tijianbaogaoshangchuan(BaseModel):
    __doc__ = u'''tijianbaogaoshangchuan'''
    __tablename__ = 'tijianbaogaoshangchuan'



    __authTables__={'yonghuzhanghao':'yonghu','zhanghao':'yisheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否' #表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yonghuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户账号',db_column='yonghuzhanghao')
    tijiantupian=models.TextField   (  null=True, unique=False, verbose_name='体检图片',db_column='tijiantupian')
    tijianbaogao=models.TextField   (  null=True, unique=False, verbose_name='体检报告',db_column='tijianbaogao')
    tijianshijian=models.DateField   (  null=True, unique=False, verbose_name='体检时间',db_column='tijianshijian')
    shangchuanshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='上传时间',db_column='shangchuanshijian')
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号',db_column='zhanghao')
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名',db_column='xingming')
    '''
    yonghuzhanghao=VARCHAR
    tijiantupian=Text
    tijianbaogao=Text
    tijianshijian=Date
    shangchuanshijian=DateTime
    zhanghao=VARCHAR
    xingming=VARCHAR
    '''
    class Meta:
        db_table = 'tijianbaogaoshangchuan'
        verbose_name = verbose_name_plural = '体检报告上传'


class doctor_analysis_config(BaseModel):
    __doc__ = u'''医生分析配置'''
    __tablename__ = 'doctor_analysis_config'

    __authTables__ = {}
    __authPeople__ = '是'  # 用户表，关联医生
    __sfsh__ = '否'
    __authSeparate__ = '否'
    __thumbsUp__ = '否'
    __intelRecom__ = '否'
    __browseClick__ = '否'
    __foreEndListAuth__ = '是'  # 前台列表权限
    __foreEndList__ = '否'
    __isAdmin__ = '否'

    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    doctor_id = models.CharField(max_length=255, null=True, unique=False, verbose_name='医生ID', db_column='doctor_id')
    config_name = models.CharField(max_length=255, null=True, unique=False, verbose_name='配置名称', db_column='config_name')
    config_type = models.CharField(max_length=50, null=True, unique=False, verbose_name='配置类型', db_column='config_type')
    is_default = models.CharField(max_length=10, null=True, unique=False, verbose_name='是否默认', db_column='is_default')

    # 指标正常范围配置
    blood_pressure_systolic_min = models.FloatField(null=True, unique=False, verbose_name='收缩压最小值', db_column='blood_pressure_systolic_min')
    blood_pressure_systolic_max = models.FloatField(null=True, unique=False, verbose_name='收缩压最大值', db_column='blood_pressure_systolic_max')
    blood_pressure_diastolic_min = models.FloatField(null=True, unique=False, verbose_name='舒张压最小值', db_column='blood_pressure_diastolic_min')
    blood_pressure_diastolic_max = models.FloatField(null=True, unique=False, verbose_name='舒张压最大值', db_column='blood_pressure_diastolic_max')
    blood_sugar_fasting_min = models.FloatField(null=True, unique=False, verbose_name='空腹血糖最小值', db_column='blood_sugar_fasting_min')
    blood_sugar_fasting_max = models.FloatField(null=True, unique=False, verbose_name='空腹血糖最大值', db_column='blood_sugar_fasting_max')
    bmi_min = models.FloatField(null=True, unique=False, verbose_name='BMI最小值', db_column='bmi_min')
    bmi_max = models.FloatField(null=True, unique=False, verbose_name='BMI最大值', db_column='bmi_max')
    heart_rate_min = models.FloatField(null=True, unique=False, verbose_name='心率最小值', db_column='heart_rate_min')
    heart_rate_max = models.FloatField(null=True, unique=False, verbose_name='心率最大值', db_column='heart_rate_max')
    cholesterol_max = models.FloatField(null=True, unique=False, verbose_name='胆固醇最大值', db_column='cholesterol_max')

    # 风险评估权重配置
    risk_weight_age = models.FloatField(null=True, unique=False, verbose_name='年龄权重', db_column='risk_weight_age')
    risk_weight_bmi = models.FloatField(null=True, unique=False, verbose_name='BMI权重', db_column='risk_weight_bmi')
    risk_weight_blood_pressure = models.FloatField(null=True, unique=False, verbose_name='血压权重', db_column='risk_weight_blood_pressure')
    risk_weight_blood_sugar = models.FloatField(null=True, unique=False, verbose_name='血糖权重', db_column='risk_weight_blood_sugar')
    risk_weight_cholesterol = models.FloatField(null=True, unique=False, verbose_name='胆固醇权重', db_column='risk_weight_cholesterol')
    risk_weight_family_history = models.FloatField(null=True, unique=False, verbose_name='家族史权重', db_column='risk_weight_family_history')
    risk_weight_smoking = models.FloatField(null=True, unique=False, verbose_name='吸烟权重', db_column='risk_weight_smoking')

    # 趋势分析周期配置
    trend_period_short = models.IntegerField(null=True, unique=False, verbose_name='短期趋势周期(天)', db_column='trend_period_short')
    trend_period_medium = models.IntegerField(null=True, unique=False, verbose_name='中期趋势周期(天)', db_column='trend_period_medium')
    trend_period_long = models.IntegerField(null=True, unique=False, verbose_name='长期趋势周期(天)', db_column='trend_period_long')

    # 异常检测阈值
    anomaly_threshold_mild = models.FloatField(null=True, unique=False, verbose_name='轻度异常阈值', db_column='anomaly_threshold_mild')
    anomaly_threshold_moderate = models.FloatField(null=True, unique=False, verbose_name='中度异常阈值', db_column='anomaly_threshold_moderate')
    anomaly_threshold_severe = models.FloatField(null=True, unique=False, verbose_name='重度异常阈值', db_column='anomaly_threshold_severe')

    # 其他配置（JSON格式存储）
    other_config = models.TextField(null=True, unique=False, verbose_name='其他配置', db_column='other_config')
    description = models.TextField(null=True, unique=False, verbose_name='配置描述', db_column='description')

    '''
    doctor_id = VARCHAR
    config_name = VARCHAR
    config_type = VARCHAR
    is_default = VARCHAR
    blood_pressure_systolic_min = Float
    blood_pressure_systolic_max = Float
    blood_pressure_diastolic_min = Float
    blood_pressure_diastolic_max = Float
    blood_sugar_fasting_min = Float
    blood_sugar_fasting_max = Float
    bmi_min = Float
    bmi_max = Float
    heart_rate_min = Float
    heart_rate_max = Float
    cholesterol_max = Float
    risk_weight_age = Float
    risk_weight_bmi = Float
    risk_weight_blood_pressure = Float
    risk_weight_blood_sugar = Float
    risk_weight_cholesterol = Float
    risk_weight_family_history = Float
    risk_weight_smoking = Float
    trend_period_short = Integer
    trend_period_medium = Integer
    trend_period_long = Integer
    anomaly_threshold_mild = Float
    anomaly_threshold_moderate = Float
    anomaly_threshold_severe = Float
    other_config = Text
    description = Text
    '''

    class Meta:
        db_table = 'doctor_analysis_config'
        verbose_name = verbose_name_plural = '医生分析配置'


class system_remind(BaseModel):
    __doc__ = u'''系统提醒'''
    __tablename__ = 'system_remind'

    __authTables__ = {}
    __authPeople__ = '否'
    __sfsh__ = '否'
    __authSeparate__ = '是'  # 用户只能查看自己的提醒
    __thumbsUp__ = '否'
    __intelRecom__ = '否'
    __browseClick__ = '否'
    __foreEndListAuth__ = '是'  # 前台列表权限
    __foreEndList__ = '否'
    __isAdmin__ = '否'

    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    userid = models.BigIntegerField(null=False, unique=False, verbose_name='用户ID', db_column='userid')
    username = models.CharField(max_length=255, null=True, unique=False, verbose_name='用户名', db_column='username')
    title = models.CharField(max_length=255, null=False, unique=False, verbose_name='提醒标题', db_column='title')
    content = models.TextField(null=True, unique=False, verbose_name='提醒内容', db_column='content')
    remind_type = models.CharField(max_length=50, null=True, unique=False, default='system', verbose_name='提醒类型', db_column='remind_type')
    source_type = models.CharField(max_length=50, null=True, unique=False, verbose_name='来源类型', db_column='source_type')
    source_id = models.CharField(max_length=255, null=True, unique=False, verbose_name='来源ID', db_column='source_id')
    priority = models.CharField(max_length=20, null=True, unique=False, default='medium', verbose_name='优先级', db_column='priority')
    status = models.CharField(max_length=20, null=True, unique=False, default='unread', verbose_name='状态', db_column='status')
    remind_time = models.DateTimeField(null=True, unique=False, verbose_name='提醒时间', db_column='remind_time')
    expire_time = models.DateTimeField(null=True, unique=False, verbose_name='过期时间', db_column='expire_time')
    read_time = models.DateTimeField(null=True, unique=False, verbose_name='阅读时间', db_column='read_time')
    handled_time = models.DateTimeField(null=True, unique=False, verbose_name='处理时间', db_column='handled_time')
    handled_by = models.CharField(max_length=255, null=True, unique=False, verbose_name='处理人', db_column='handled_by')
    handled_result = models.TextField(null=True, unique=False, verbose_name='处理结果', db_column='handled_result')
    metadata = models.TextField(null=True, unique=False, verbose_name='元数据', db_column='metadata')

    '''
    userid = BigInteger
    username = VARCHAR
    title = VARCHAR
    content = Text
    remind_type = VARCHAR
    source_type = VARCHAR
    source_id = VARCHAR
    priority = VARCHAR
    status = VARCHAR
    remind_time = DateTime
    expire_time = DateTime
    read_time = DateTime
    handled_time = DateTime
    handled_by = VARCHAR
    handled_result = Text
    metadata = Text
    '''

    class Meta:
        db_table = 'system_remind'
        verbose_name = verbose_name_plural = '系统提醒'
