"""抽出器の例外。"""


class ExtractError(Exception):
    """抽出を始められない、または続けられない理由。メッセージは作者に見せる。"""


class BadOutput(ExtractError):
    """モデルの出力が、出力の形に合わない。"""


class SourceMissing(ExtractError):
    """corpus に、読める原典がない。照合し直す処理は、失敗ではなく省略にする。"""
