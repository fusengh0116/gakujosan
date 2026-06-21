from dir.setup import load_config
import sys, os, subprocess

from dir.page import auto_login
from dir.gui import InputWindow
from dir.setup import save_json

from playwright.sync_api import sync_playwright


config = {
    "username" : {"displayName": "学情ID", "rawData": ""},
    "password" : {"displayName": "パスワード", "rawData": ""},
    "secret_key" : {"displayName": "秘密鍵", "rawData": ""}
}

config = load_config()

window = InputWindow(inputDict=config)
window.show()
print("debug:", window.inputDict)

confing = window.inputDict;
save_json(config)

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless = False,
        args=["--start-maximized"]
        )
    context = browser.new_context(
        no_viewport=True,
        accept_downloads=True
        )
    page = context.new_page()

    auto_login(page, config["username"]["rawData"], config["username"]["rawData"])