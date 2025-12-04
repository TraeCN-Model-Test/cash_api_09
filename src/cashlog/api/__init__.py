"""API接口入口"""
from fastapi import FastAPI
from fastapi_pagination import add_pagination
from fastapi.middleware.cors import CORSMiddleware
from cashlog.api.todo import router as todo_router
from cashlog.api.transaction import router as transaction_router
from cashlog.api.report import router as report_router
from cashlog.api.data import router as data_router


def create_app():
    """创建FastAPI应用"""
    app = FastAPI(
        title="现金日志API",
        description="现金日志管理系统的API接口",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    
    # 添加CORS中间件
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # 允许所有来源，实际生产环境应限制为特定域名
        allow_credentials=True,
        allow_methods=["*"],  # 允许所有HTTP方法
        allow_headers=["*"],  # 允许所有HTTP头
    )
    
    # 注册路由
    app.include_router(todo_router, prefix="/api")
    app.include_router(transaction_router, prefix="/api")
    app.include_router(report_router, prefix="/api")
    app.include_router(data_router, prefix="/api")
    
    # 添加分页支持
    add_pagination(app)
    
    return app


app = create_app()
