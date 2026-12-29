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

    def _get_top_value(self, word_list):
        biggest = max(
            word_list[item] if word_list[item] > 10 else 10
            for item in word_list
        )

        return (biggest + 2) // 3 * 3

    def _create_side_numbers(self, n, top, height, top_label_size):
        label = f"R${top/(height/n):.2f}-" if n % 5 == 0 else ""
        return f"{label:<{top_label_size + 1}}|"

    def _create_bars(self, height, top, top_label_size, word_list, padding):
        rows = []

        for i in range(height, 0, -1):
            row = self._create_side_numbers(
                i, top, height, top_label_size
            )

            for item in word_list:
                width = len(item) + padding
                bar_height = round(word_list[item] / top * height)
                bar = "||" if bar_height >= i else ""
                bar = f"{bar:^{width}}"
                row += f"{bar:^{width}}"

            rows.append(row)

        return rows

    def _create_labels(self, top_label_size, word_list, padding):
        phrase = " "*(top_label_size+2)

        for item in word_list:
            width = len(item) + padding
            phrase += f"{item:^{width}}"

        return phrase

    def _create_bottom(self, top_label_size, padding, word_list):
        total_width = sum(len(item) + padding for item in word_list)
        return " "*(top_label_size+1) + "+" + "-" * total_width + "+"

    def _create_graph(self, word_list):
        graph = []

        height = 15
        padding = 4
        top = self._get_top_value(word_list)

        top_label = f"R${top:.2f}-"
        top_label_size = len(top_label)

        graph.append(
            " "*(top_label_size+1) + "+"
        )

        graph.extend(
            self._create_bars(height, top, top_label_size, word_list, padding)
        )

        graph.append(
            self._create_bottom(top_label_size, padding, word_list)
        )

        graph.append(
            self._create_labels(top_label_size, word_list, padding)
        )

        return graph

    def _show_graph(self, graph):
        for line in graph:
            print(line)

    def display_graph(self, word_list):
        self._show_graph(
            self._create_graph(word_list)
        )

if __name__ == "__main__":
    interface = Interface()

    word_list4 = {
        "GoGoNext": 15,
        "Rocket League": 85,
        "Dinner": 54,
        "Tacos Night": 23,
        "Coffee": 5,
        "Shopping": 125,
    }

    interface.display_graph(word_list4)