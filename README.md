# 农产品销售分析可视化系统

## 项目简介

这是一个基于 **Python Django + MySQL + Vue + ECharts** 的农产品销售分析可视化系统，专为农业从业者、销售商和管理决策人员设计。系统提供直观的数据可视化展示，帮助用户快速了解销售情况、做出明智的决策。

## 技术栈

- **后端**: Python 3.8+ + Django 4.2 + Django REST Framework
- **数据库**: MySQL 5.7+
- **前端**: Vue 2.7 + Element UI + ECharts 5
- **架构**: 前后端分离

## 功能特点

1. **📊 数据总览** - 关键指标一目了然，展示核心销售数据
2. **🍎 产品销售对比** - 各产品销售额、销量对比分析
3. **📈 销售趋势** - 月度/季度销售趋势，洞察市场变化
4. **📍 地区销售统计** - 各地区销售分布和排名
5. **🏷️ 类别销售分析** - 按产品类别统计销售情况
6. **📄 可视化报告** - 综合报告展示，支持导出
7. **📥 数据导入** - 支持Excel导入和手动录入数据

## 项目结构

```
销售分析可视化系统/
├── backend/                 # Django后端项目
│   ├── sales_analysis/      # 项目配置
│   ├── sales/               # 销售数据应用
│   ├── manage.py            # Django管理脚本
│   └── requirements.txt     # Python依赖
├── frontend/                # Vue前端项目
│   ├── src/
│   │   ├── views/           # 页面组件
│   │   ├── router/          # 路由配置
│   │   ├── App.vue          # 根组件
│   │   └── main.js          # 入口文件
│   ├── public/              # 静态资源
│   ├── package.json         # Node依赖
│   └── vue.config.js        # Vue配置
├── database/                # 数据库相关
│   ├── init_db.sql          # 数据库初始化脚本
│   └── sample_data.json     # 示例数据
└── README.md                # 项目说明
```

## 环境要求

- Python 3.8+
- MySQL 5.7+ 或 MySQL 8.0+
- Node.js 14+
- npm 6+ 或 yarn

## 快速启动

### 方式一：自动启动（推荐）

Windows系统直接双击运行 `启动系统.bat` 脚本，按照提示操作即可。

### 方式二：手动启动

#### 第一步：准备数据库

1. 确保MySQL服务已启动
2. 创建数据库（密码：111111）：
```bash
mysql -u root -p111111 < database/init_db.sql
```

#### 第二步：启动后端服务

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境（Windows）
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 数据库迁移
python manage.py makemigrations
python manage.py migrate

# 导入示例数据（可选但推荐）
python manage.py import_sample_data

# 创建管理员账号（可选，用于后台管理）
python manage.py createsuperuser

# 启动后端服务
python manage.py runserver
```

后端服务启动后，访问：
- API接口: http://localhost:8000/api/
- 管理后台: http://localhost:8000/admin/

#### 第三步：启动前端服务

打开新的终端窗口：

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run serve
```

前端服务启动后，访问：
- 系统首页: http://localhost:8080

## 默认账号

如果创建了超级用户，可以使用以下方式登录Django管理后台：
- 用户名: （您创建的用户名）
- 密码: （您设置的密码）

## API接口说明

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/overview/` | GET | 获取总览统计数据 |
| `/api/sales-by-product/` | GET | 按产品统计销售 |
| `/api/sales-by-category/` | GET | 按类别统计销售 |
| `/api/sales-by-region/` | GET | 按地区统计销售 |
| `/api/sales-by-month/` | GET | 按月统计销售 |
| `/api/top-products/` | GET | 热销产品排行 |
| `/api/report-data/` | GET | 报告综合数据 |
| `/api/import-data/` | POST | 导入销售数据 |

## 数据库表结构

### 产品表 (sales_product)
- id: 主键
- name: 产品名称
- category: 产品类别
- unit: 计量单位

### 地区表 (sales_region)
- id: 主键
- name: 地区名称
- province: 省份

### 销售记录表 (sales_salerecord)
- id: 主键
- product_id: 产品ID
- region_id: 地区ID
- sale_date: 销售日期
- quantity: 销售数量
- unit_price: 单价
- total_amount: 销售总额
- customer_type: 客户类型

## 常见问题

### 1. 连接MySQL失败？
- 检查MySQL服务是否启动
- 确认用户名密码是否正确（默认root/111111）
- 检查3306端口是否被占用

### 2. 前端启动失败？
- 确认Node.js版本是否符合要求（14+）
- 删除node_modules后重新npm install

### 3. 没有数据显示？
- 确保已执行 `python manage.py import_sample_data` 导入示例数据
- 检查数据库连接是否正常

## 开发说明

### 添加新的API接口
在 `backend/sales/views.py` 中添加视图函数，然后在 `backend/sales/urls.py` 中配置路由。

### 添加新的页面
在 `frontend/src/views/` 中创建Vue组件，然后在 `frontend/src/router/index.js` 中配置路由。

## 许可证

本项目仅供学习和毕业设计使用。

## 联系方式

如有问题，请联系项目维护者。
