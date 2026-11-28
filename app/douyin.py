from __future__ import annotations

import asyncio

from playwright.async_api import Locator, Page

from app.selectors import CHAT_PANEL_MARKERS, DOUYIN_CHAT_URL, MESSAGE_INPUTS, SEARCH_INPUTS


class PageOperationError(RuntimeError):
    pass


RETRY_DELAY_MS = 3_000
# 搜索面板渲染窗口：先等 3 秒，未出现则重按回车再等 4 秒。
RESULT_WAIT_MS = 3_000
RESULT_RETRY_WAIT_MS = 4_000


class DouyinChat:
    def __init__(
        self,
        page: Page,
        timeout_ms: int = 15_000,
        confirm_timeout_ms: int = 15_000,
    ) -> None:
        self.page = page
        self.timeout_ms = timeout_ms
        self.confirm_timeout_ms = confirm_timeout_ms

    async def open_target(self, name: str, retries: int = 1) -> None:
        last_error: Exception | None = None
        for attempt in range(retries + 1):
            try:
                await self._open_target_once(name)
                return
            except Exception as exc:
                last_error = exc
                if attempt < retries:
                    # 同一页面状态下重复点搜索框会连续失败，重试前先刷新私信页，
                    # 让搜索面板重新挂载（等价于人工重新进一次私信）。
                    await self.page.wait_for_timeout(RETRY_DELAY_MS)
                    await self._recover_page()
        if last_error is not None:
            raise last_error
        raise PageOperationError("打开聊天失败")

    async def _recover_page(self) -> None:
        try:
            await self.page.reload(wait_until="domcontentloaded", timeout=45_000)
        except Exception:
            try:
                await self.page.goto(DOUYIN_CHAT_URL, wait_until="domcontentloaded", timeout=45_000)
            except Exception:
                return
        try:
            await self.page.wait_for_timeout(2_000)
            await first_visible(self.page, SEARCH_INPUTS, self.timeout_ms)
        except Exception:
            return

    async def _open_target_once(self, name: str) -> None:
        search = await first_visible(self.page, SEARCH_INPUTS, self.timeout_ms)
        await search.click()
        await search.fill("")
        await search.fill(name)
        # 模拟回车触发真实搜索：仅输入不回车时，抖音只显示联想列表，
        # 联想结果结构不稳定且单字昵称时命中率低。回车后渲染完整搜索面板。
        try:
            await search.press("Enter")
        except Exception:
            pass
        # 等搜索结果面板渲染完成；单字/短昵称搜索耗时更长，未渲染则重按一次回车。
        await self._wait_result_panel(search)

        result = await self._search_result(name)
        if result is None:
            raise PageOperationError("搜索不到目标好友")
        await result.click(force=True)
        await self._confirm_opened(name)

    async def _wait_result_panel(self, search: Locator) -> None:
        await self.page.wait_for_timeout(RESULT_WAIT_MS)
        try:
            panel = self.page.locator('[class*="SearchPanelitem"]')
            if await panel.count() > 0:
                return
            await search.click()
            await search.press("Enter")
            await self.page.wait_for_timeout(RESULT_RETRY_WAIT_MS)
        except Exception:
            return

    async def _search_result(self, name: str) -> Locator | None:
        # 1) 搜索面板：先精确匹配昵称，再退回包含匹配。
        #    单字昵称（如"李"）会命中大量"李某某"，精确匹配优先可避免点错人。
        search_items = self.page.locator('[class*="SearchPanelitem"]').filter(has_text=name)
        # 1a) 精确匹配：昵称文本节点完整等于 name 的项优先
        for index in range(await search_items.count()):
            item = search_items.nth(index)
            exact = item.get_by_text(name, exact=True)
            if await exact.count() and await exact.first.is_visible():
                button = item.locator('[class*="SearchPanelitemchat_btn"]').first
                if await button.count():
                    return button
        # 1b) 包含匹配：取第一个带"发消息"按钮的结果
        for index in range(await search_items.count()):
            item = search_items.nth(index)
            button = item.locator('[class*="SearchPanelitemchat_btn"]').first
            if await button.count():
                return button

        # 2) 会话列表：昵称节点隐藏时整行可见，点击整行
        row_selectors = (
            '[data-e2e="conversation-item"]',
            '[class*="conversationConversationItem"]',
            '[class*="conversation-item"]',
            '[class*="ConversationItem"]',
        )
        for selector in row_selectors:
            rows = self.page.locator(selector).filter(has_text=name)
            for index in range(await rows.count()):
                row = rows.nth(index)
                try:
                    class_name = await row.get_attribute("class") or ""
                    if "wrapper" in class_name or await row.get_attribute("data-e2e") == "conversation-item":
                        return row
                except Exception:
                    continue

        # 3) 页面上唯一的可见文本节点
        candidates = [self.page.get_by_text(name, exact=True), self.page.get_by_text(name, exact=False)]
        for candidate_group in candidates:
            count = await candidate_group.count()
            visible: list[Locator] = []
            for index in range(count):
                candidate = candidate_group.nth(index)
                try:
                    if await candidate.is_visible():
                        visible.append(candidate)
                except Exception:
                    continue
            if len(visible) == 1:
                return visible[0]
            if len(visible) > 1:
                return visible[0]

        # 4) 隐藏标题的可见祖先行
        hidden_titles = self.page.locator('[class*="conversationConversationItemtitle"]').filter(has_text=name)
        for index in range(await hidden_titles.count()):
            row = hidden_titles.nth(index).locator(
                "xpath=ancestor::*[contains(@class, 'conversationConversationItem')][1]"
            )
            if await row.count() and await row.is_visible():
                return row

        # 5) title / aria-label 精确匹配
        for selector in (f'[title="{_css_escape(name)}"]', f'[aria-label="{_css_escape(name)}"]'):
            candidate = self.page.locator(selector).first
            if await candidate.count() and await candidate.is_visible():
                return candidate
        return None

    async def message_input(self) -> Locator:
        return await first_visible(self.page, MESSAGE_INPUTS, self.timeout_ms)

    async def _confirm_opened(self, name: str, timeout_ms: int | None = None) -> None:
        timeout = timeout_ms if timeout_ms is not None else self.confirm_timeout_ms
        deadline = asyncio.get_running_loop().time() + timeout / 1000
        while True:
            last_error = await self._chat_open_error(name)
            if last_error is None:
                return
            if asyncio.get_running_loop().time() >= deadline:
                raise last_error
            await self.page.wait_for_timeout(500)

    async def _chat_open_error(self, name: str) -> PageOperationError | None:
        for selector in CHAT_PANEL_MARKERS:
            locator = self.page.locator(selector).filter(has_text=name).first
            if await locator.count():
                return None

        composer_visible = await self._composer_visible()
        if composer_visible:
            body_text = ""
            try:
                body_text = (await self.page.locator("body").inner_text())[:1000].replace("\n", " ")
            except Exception:
                body_text = ""
            if name in body_text:
                return None
            text = self.page.get_by_text(name, exact=True)
            for index in range(await text.count()):
                candidate = text.nth(index)
                try:
                    if not await candidate.is_visible():
                        continue
                    class_name = await candidate.get_attribute("class") or ""
                    if "conversationConversationItemtitle" not in class_name:
                        return None
                except Exception:
                    continue
        return PageOperationError(
            f"点击搜索结果后无法确认聊天已打开（输入框: {'有' if composer_visible else '无'}）"
        )

    async def _composer_visible(self) -> bool:
        for selector in MESSAGE_INPUTS:
            locator = self.page.locator(selector).first
            try:
                if await locator.count() and await locator.is_visible():
                    return True
            except Exception:
                continue
        return False


async def first_visible(page: Page, selectors: tuple[str, ...], timeout_ms: int = 15_000) -> Locator:
    per_selector = max(500, timeout_ms // max(1, len(selectors)))
    for selector in selectors:
        locator = page.locator(selector).first
        try:
            await locator.wait_for(state="visible", timeout=per_selector)
            return locator
        except Exception:
            continue
    raise PageOperationError(f"找不到页面元素，已尝试: {', '.join(selectors)}")


def _css_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')
