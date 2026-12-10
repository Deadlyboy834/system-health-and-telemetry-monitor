from typing import Any

from src.config import CONFIG_DICT, TelemetryConfig


class CommandProcessor:
    def __init__(self):
        self.config: dict[str, Any] = CONFIG_DICT

        self.current_path: list[str] = []
        self.current_dict: dict[str, Any] = CONFIG_DICT
        self.reverse_labels: dict[str, str] = {
            value: key for key, value in TelemetryConfig.CONFIG_LABELS.items()
        }

    def navigate(self, entry: str | None = TelemetryConfig.NO_NAVIGATION) -> None:
        def normalize_entry(new_entry: str | None) -> str | None:
            try:
                if new_entry is None:
                    return None

                return self.reverse_labels[new_entry]
            except KeyError:
                return TelemetryConfig.NO_NAVIGATION

        entry = normalize_entry(entry)

        if entry == TelemetryConfig.NO_NAVIGATION:
            return
        elif entry is None:
            if self.current_path:
                self.current_path.pop()
        else:
            section: dict[str, Any] = CONFIG_DICT

            for key in self.current_path:
                section = section[key]

            if entry in section:
                self.current_path.append(entry)

    def update_raw_dict(self) -> None:
        section: dict[str, Any] = CONFIG_DICT

        for key in self.current_path:
            section = section[key]

        self.current_dict = section

    def is_at_root(self) -> bool:
        return type(self.current_dict) != dict

    def get_lastest_path_entry(self) -> str:
        return self.current_path[-1]

    def get_current_dict(self) -> dict[str, Any] | Any:
        return self.current_dict

    def update_config(self, value: str):
        section = CONFIG_DICT

        print(value)
        print(self.current_path)

        for path in self.current_path[:-1]:
            section = section[path]

        value_type = type(section[self.current_path[-1]])

        print(value_type)
        print(value_type("1"))

        try:
            section[self.current_path[-1]] = value_type(value)
        except TypeError, ValueError:
            print("TypeError")