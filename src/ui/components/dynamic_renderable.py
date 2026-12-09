from collections.abc import Iterator

from rich.console import RenderableType, Console, ConsoleOptions


class DynamicRenderable:
    def __init__(self) -> None:
        self.current_ui_component: RenderableType | None = None

    def __rich_console__(
            self,
            console: Console,
            options: ConsoleOptions
    ) -> Iterator[RenderableType]:
        if self.current_ui_component is not None:
            yield self.current_ui_component