import pandas as pd
from utils.job_agent import get_job_roles
from utils.finance_agent import get_trend
from app import get_company_overview


def test_get_job_roles():
    roles = get_job_roles('TestCo')
    assert isinstance(roles, list)
    assert len(roles) == 3
    assert '->' in roles[0]


def test_get_trend_increasing():
    df = pd.DataFrame({'Close': [100, 150, 200]}, index=pd.date_range('2020-01-01', periods=3))
    res = get_trend(df)
    assert 'Increasing' in res


def test_get_trend_decreasing():
    df = pd.DataFrame({'Close': [300, 200, 100]}, index=pd.date_range('2020-01-01', periods=3))
    res = get_trend(df)
    assert 'Decreasing' in res


def test_get_company_overview_handles_blank_and_missing_data():
    assert get_company_overview('') == 'Overview not available'
    assert 'Overview not available' in get_company_overview('ThisCompanyShouldNotExistOnWikipedia123')
