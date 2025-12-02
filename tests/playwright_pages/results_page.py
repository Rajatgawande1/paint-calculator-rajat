from playwright.sync_api import Page
from typing import List


class ResultsPage:
    def __init__(self, page: Page):
        self.page = page

    def open_modal(self):
        self.page.click('button:has-text("View Results")')

    def wait_for_table(self):
        self.page.wait_for_selector('#resultsModal .modal-body table')

    def get_room_row_texts(self, room_key: str) -> List[str]:
        selector = f'#{room_key} td'
        self.page.wait_for_selector(selector)
        tds = self.page.query_selector_all(selector)
        return [td.inner_text().strip() for td in tds]

    def total_gallons_text(self) -> str:
        return self.page.query_selector('#sumGallons').inner_text()
