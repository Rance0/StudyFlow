# StudyFlow

基于 FastAPI 和 Vue 3 的实验室预约管理系统

## 后端技术栈

- Python
- FastAPI
- Uvicorn
- pytest

## Python 环境要求

- Python 3.13（开发及测试环境）
  > 以下命令适用于 Windows Git Bash，请从项目根目录开始执行。

## 创建和激活虚拟环境

```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate
```

## 安装项目依赖

`pip install -r requirements.txt`

## 启动后端服务

`python -m uvicorn app.main:app --reload`

## 测试健康检查接口及预期结果

> 保持后端服务运行，另开一个bash终端，执行以下命令

`curl -i http://127.0.0.1:8000/health`

- 预期结果:
  HTTP 状态码：`200 OK`
  ```json
  {
    "status": "ok"
  }
  ```
