# 医疗健康数据分析系统

基于Django + Vue3的医疗健康数据分析平台，包含用户端、管理端和数据分析功能。

## 技术栈

| 组件 | 技术 | 版本 |
|------|------|------|
| 后端 | Django | 2.0 |
| 前端 | Vue.js | 3.x |
| UI框架 | Element Plus | 2.10 |
| 数据库 | MySQL | 5.7+ |
| Python | Python | 3.8+ |
| Node.js | Node.js | 16+ |

## 项目结构

```
bishe2.0/
├── client_code/          # 用户端前端（患者/医生界面）
├── manage_code/          # 管理端前端（管理员后台）
├── server_code/          # Django后端服务
│   ├── dj2/              # Django项目配置
│   ├── main/             # 主应用
│   ├── db/               # 数据库SQL文件
│   │   └── yiliaojiankang_db.sql   # 数据库初始化文件 ⭐
│   ├── config.ini        # 数据库配置文件 ⭐
│   ├── requirements.txt  # Python依赖
│   └── venv2/            # Python虚拟环境（不提交到Git）
├── mcp-servers/          # MCP服务器
├── start_all.bat         # Windows一键启动脚本
└── .gitignore
```

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/HuZhenhu/bishe2.0.git
cd bishe2.0
```

### 2. 数据库配置

#### 2.1 安装MySQL

确保已安装MySQL 5.7或更高版本。

#### 2.2 导入数据库

使用Navicat或命令行导入数据库文件：

```bash
# 文件位置
server_code/db/yiliaojiankang_db.sql
```

数据库名称：`yiliaojiankang_db`

#### 2.3 修改数据库配置

编辑配置文件：`server_code/config.ini`

```ini
[sql]
type = mysql
host = localhost
port = 3306
user = root          # 修改为你的MySQL用户名
passwd = 123456      # 修改为你的MySQL密码
db = yiliaojiankang_db
charset = utf8mb4
```

### 3. 启动后端

```bash
cd server_code

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
python manage.py runserver 0.0.0.0:8080
```

### 4. 启动用户端前端

```bash
cd client_code

# 安装依赖
npm install

# 启动开发服务器
npm run serve
```

### 5. 启动管理端前端

```bash
cd manage_code

# 安装依赖
npm install

# 启动开发服务器
npm run serve
```

### 或者：Windows一键启动

直接双击 `start_all.bat` 文件，自动启动所有服务。

## 访问地址

| 服务 | 地址 | 说明 |
|------|------|------|
| 用户端 | http://localhost:8082 | 患者/医生界面 |
| 医生仪表板 | http://localhost:8082/#/doctorDashboard | 需登录医生账户 |
| 管理端 | http://localhost:8081 | 管理员后台 |
| API后端 | http://localhost:8080 | Django后端 |
| Django Admin | http://localhost:8080/admin | 管理后台 |

## 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin |

## 数据库文件说明

| 文件 | 位置 | 说明 |
|------|------|------|
| **yiliaojiankang_db.sql** | `server_code/db/` | ⭐ 主数据库文件，包含所有表结构和初始数据 |
| config.ini | `server_code/` | 数据库连接配置 |
| cl378510265.sql | `server_code/sql/` | 备份SQL文件 |
| optimization_views_indexes.sql | `server_code/sql/` | 视图和索引优化 |

## 主要功能

- 健康数据分析与可视化
- 患者健康档案管理
- 医生工作站
- 体检报告管理
- 健康趋势预测
- 异常数据检测
- 数据聚类分析

## 常见问题

### Q1: pip install 速度慢？

使用国内镜像源：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q2: npm install 速度慢？

```bash
# 设置淘宝镜像
npm config set registry https://registry.npmmirror.com

# 然后重新安装
npm install
```

### Q3: Django启动报错MySQL连接失败？

1. 检查MySQL服务是否启动
2. 检查 `config.ini` 中的用户名和密码是否正确
3. 确保数据库 `yiliaojiankang_db` 已创建并导入SQL文件

### Q4: 前端启动后页面空白？

检查 `client_code/.env.development` 中的API地址是否正确：

```
VUE_APP_BASE_URL=http://localhost:8080
```

## License

MIT
