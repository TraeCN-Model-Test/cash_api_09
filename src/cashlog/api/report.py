"""报表API路由"""
from typing import Optional, List
from fastapi import APIRouter, Query, Depends, HTTPException
from sqlalchemy.orm import Session
from cashlog.models.db import get_db
from cashlog.services.report_service import ReportService

router = APIRouter(
    prefix="/reports",
    tags=["报表管理"],
    responses={404: {"description": "Not found"}},
)


def validate_categories(categories: Optional[str] = None) -> Optional[List[str]]:
    """验证分类参数"""
    if not categories:
        return None
    return [c.strip() for c in categories.split(",") if c.strip()]


@router.get("/generate", summary="生成多维度收支报表", description="根据时间维度和条件生成收支报表")
def generate_report(
    time_dimension: str = Query("monthly", description="时间维度，可选值：daily, weekly, monthly, quarterly, custom"),
    start: Optional[str] = Query(None, description="自定义开始日期，格式：YYYY-MM-DD"),
    end: Optional[str] = Query(None, description="自定义结束日期，格式：YYYY-MM-DD"),
    category: Optional[str] = Query(None, description="分类筛选，支持多分类英文逗号分隔"),
    db: Session = Depends(get_db)
):
    """
    生成多维度收支报表
    
    - **time_dimension**: 时间维度，可选值：daily(按日), weekly(按周), monthly(按月), quarterly(按季度), custom(自定义区间)
    - **start**: 自定义开始日期，格式：YYYY-MM-DD
    - **end**: 自定义结束日期，格式：YYYY-MM-DD
    - **category**: 分类筛选，支持多分类英文逗号分隔
    """
    try:
        # 解析分类参数
        categories = validate_categories(category)
        
        report_data = ReportService.generate_report(db, time_dimension, start, end, categories)
        return report_data
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成报表失败: {str(e)}")


@router.get("/monthly", summary="生成月度收支报表", description="生成指定月份的收支报表")
def generate_monthly_report(
    month: Optional[str] = Query(None, description="月份，格式：YYYY-MM，默认为当前月"),
    db: Session = Depends(get_db)
):
    """
    生成月度收支报表
    
    - **month**: 月份，格式：YYYY-MM，默认为当前月
    """
    try:
        if month:
            try:
                from datetime import datetime
                datetime.strptime(month, "%Y-%m")
            except ValueError:
                raise HTTPException(status_code=400, detail="月份格式不正确，应为YYYY-MM")
        
        report_data = ReportService.generate_monthly_report(db, month)
        return report_data
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成月度报表失败: {str(e)}")