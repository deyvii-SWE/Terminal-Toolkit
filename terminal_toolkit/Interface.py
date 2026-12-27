from textwrap import wrap

class Interface:
    def __init__(self, size=44):
        self.interface_size = size

    def _border(self, extra = 0):
        print("+" + "-" * (self.interface_size + extra) + "+")

    def _row(self, text="", extra=0, align="^"):
        width = self.interface_size + extra - 2
        print(f"| {text:{align}{width}} |")

    def _title_block(self, title, extra=0):
        self._border(extra)
        self._row(title, extra)
        self._border(extra)

    def display_head_interface(self, title, increase_size_by = 0):
        self._title_block(title, increase_size_by)

    def display_option_menu(self, options, title, sub_title = "", increase_size_by = 0):
        self._title_block(title, increase_size_by)

        # in case that we have an title
        if sub_title:
            self._row(sub_title, increase_size_by)
            self._border(increase_size_by)

        self._row(extra=increase_size_by)

        # show all options
        for option in options:
            self._row(option, increase_size_by, "<")
        
        self._row(extra=increase_size_by)
        self._border(increase_size_by)
        print()

    def display_message(self, text, title = None, pause = True):
        if title:
            self._title_block(title)
        else:
            self._border()

        self._row()

        for line in wrap(text, width=self.interface_size - 2):
            self._row(line)

        self._row()
        self._border()
        print()

        if pause:
            input("...")

    def get_page_navigation(self, actual_page, max_page):
        previous_label = f"{actual_page - 1} <- (prev)" if actual_page > 0 else ""
        next_label = f"(next) -> {actual_page + 1}" if actual_page < max_page else ""
        return previous_label, str(actual_page), next_label

    def _build_controls(self, view_only, delete_enabled):
        controls = ["(X) EXIT"]

        if not view_only:
            controls.append("(S) SELECT")
        if delete_enabled:
            controls.append("(D) DELETE")
        return " | ".join(controls)

    def display_page_interface(self, title, actual_page = 0, max_page = 0, page = None, view_only = False, delete_enabled = False):
        previous_label, current, next_label = self.get_page_navigation(actual_page, max_page)

        self._title_block(title)
        self._row()

        if page:
            for index, item in enumerate(page):
                self._row(f"{index}. {item}", align="<")

        else:
            self._row("EMPTY...")

        self._row()
        self._border()

        side = (self.interface_size - 2) // 3
        middle = self.interface_size - 2 - side * 2
        print(f"| {previous_label:<{side}}{current:^{middle}}{next_label:>{side}} |")

        self._row(self._build_controls(view_only, delete_enabled))
        self._border()