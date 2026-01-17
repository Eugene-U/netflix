from datetime import datetime
from typing import Optional, List
import pandas as pd
import logging

logger = logging.getLogger(__name__)


def parse_list(value: Optional[str]) -> Optional[List[str]]:
    """
    Парсит строку с разделителями в список
    
    Args:
        value: Строка для парсинга
        
    Returns:
        Список строк или None
    """
    if pd.isna(value) or not value:
        return None
    
    try:
        return [v.strip() for v in str(value).split(",")]
    except Exception as e:
        logger.warning(f"Ошибка при парсинге списка '{value}': {e}")
        return None


def parse_date(value: Optional[str]) -> Optional[datetime.date]:
    """
    Парсит дату из строки
    
    Args:
        value: Строка с датой в формате 'Month Day, Year'
        
    Returns:
        Дата или None
    """
    if pd.isna(value) or not isinstance(value, str):
        return None

    value = value.strip()
    if not value:
        return None

    try:
        return datetime.strptime(value, "%B %d, %Y").date()
    except ValueError as e:
        logger.warning(f"Некорректная дата: '{value}' - {e}")
        return None