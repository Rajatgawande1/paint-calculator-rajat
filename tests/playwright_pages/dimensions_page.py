from playwright.sync_api import Page


class DimensionsPage:
    def __init__(self, page: Page):
        self.page = page

    def set_room_dimensions(self, index: int, length: int, width: int, height: int):
        # Input names are length-<index>, width-<index>, height-<index>
        self.page.fill(f'input[name="length-{index}"]', str(length))
        self.page.fill(f'input[name="width-{index}"]', str(width))
        self.page.fill(f'input[name="height-{index}"]', str(height))

    def submit(self):
        self.page.click('input[type="submit"]')
