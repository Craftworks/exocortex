"""抽出器の例外。"""


class ExtractError(Exception):
    """抽出を始められない、または続けられない理由。メッセージは作者に見せる。"""
