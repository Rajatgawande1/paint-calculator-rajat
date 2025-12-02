from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, base: str):
        self.page.goto(base)

    def enter_rooms(self, count: int):
        self.page.fill('input[name="rooms"]', str(count))

    def submit(self):
        self.page.click('input[type="submit"]')
