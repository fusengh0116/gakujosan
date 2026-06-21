from playwright.sync_api import Page
from . import consts

def auto_login(page: Page, username: str, password: str):
    try:
        page.goto(consts.URI)
        print("debug: 学情にアクセスしました")

        page.fill('input[name="userName"]', username)
        page.fill('input[name="password"]', password)
        page.click('button[type="submit"]')
        print("debug: ログイン試行中")
    
    except Exception as e:
        print(f"fatal: {e}")