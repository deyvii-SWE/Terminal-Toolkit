from textwrap import wrap

class Interface:
    def __init__(self, size=44):
        self.interface_size = size

    def _border(self, padding = 0, alt_size = 0):
        phrase_padding = "" if padding == 0 else " "*padding
        width = self.interface_size if alt_size == 0 else alt_size
        print(phrase_padding + "+" + "-" * width + "+")

    def _row(self, text = "", align = "^", padding = 0, alt_size = 0):
        phrase_padding = "" if padding == 0 else " "*padding
        width = self.interface_size - 2 if alt_size <= 0 else alt_size - 2
        print(phrase_padding + f"| {text:{align}{width}} |")

    def _title_block(self, title, alt_size=0):
        self._border(alt_size=alt_size)
        self._row(text=title, alt_size=alt_size)
        self._border(alt_size=alt_size)

    def display_head_interface(self, title, alt_size = 0):
        self._title_block(title, alt_size)

    def display_option_menu(self, options, title, subtitle = "", alt_size = 0):
        self._title_block(title=title, alt_size=alt_size)

        # in case that we have an title
        if subtitle:
            self._row(text=subtitle, alt_size=alt_size)
            self._border(alt_size=alt_size)

        self._row(alt_size=alt_size)

        # show all options
        for option in options:
            self._row(text=option, alt_size=alt_size, align="<")
        
        self._row(alt_size=alt_size)
        self._border(alt_size=alt_size)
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

    def _get_top_value(self, page):
        biggest = max(
            page[item] if page[item] > 10 else 10
            for item in page
        )

        return (biggest + 2) // 3 * 3

    def _create_side_numbers(self, n, top, height, top_label_size, prefix):
        label = f"{prefix}{top/(height/n):.2f}-" if n % 5 == 0 else ""
        return f"{label:<{top_label_size + 1}}|"

    def _create_bars(self, height, top, top_label_size, word_list, padding, prefix):
        rows = []

        for i in range(height, 0, -1):
            row = self._create_side_numbers(
                i, top, height, top_label_size, prefix
            )

            for item in word_list:
                width = len(item) + padding
                bar_height = round(word_list[item] / top * height)
                bar = "||" if bar_height >= i else ""
                bar = f"{bar:^{width}}"
                row += f"{bar:^{width}}"

            rows.append(row)

        return rows

    def _create_labels(self, top_label_size, word_list, padding, ignore_side_number_size = False):
        phrase = " "*(top_label_size+2) if not ignore_side_number_size else ""

        for item in word_list:
            width = len(item) + padding
            phrase += f"{item:^{width}}"

        return phrase

    def _create_bottom(self, top_label_size, padding, word_list):
        total_width = sum(len(item) + padding for item in word_list)
        return " "*(top_label_size+1) + "+" + "-" * total_width + "+"

    def _create_graph(self, page, prefix):
        graph = []

        height = 15
        padding = 4
        top = self._get_top_value(page)

        top_label = f"{prefix}{top:.2f}-"
        top_label_size = len(top_label)

        graph.append(
            " "*(top_label_size+1) + "+"
        )

        graph.extend(
            self._create_bars(height, top, top_label_size, page, padding, prefix)
        )

        graph.append(
            self._create_bottom(top_label_size, padding, page)
        )

        graph.append(
            self._create_labels(top_label_size, page, padding)
        )

        return graph

    def _show_graph(self, graph):
        for line in graph:
            print(line)

    def _show_graph_menu(self, pages, prefix, actual, max_page, view_only, delete_enabled):
        biggest = self._get_top_value(pages[actual])
        biggest = len(f"{prefix}{biggest:.2f}- ")

        controls = self._build_controls(view_only, delete_enabled)
        previous_label, actual_label, next_label = self.get_page_navigation(actual, max_page-1)

        menu = f"{previous_label} | {controls} | {next_label}"

        self._border(
            padding=biggest,
            alt_size=len(menu)+2
        )

        self._row(
            text=menu,
            padding=biggest,
            alt_size=len(menu)
        )

        self._border(
            padding=biggest,
            alt_size=len(menu)+2
        )

    def display_graph(self, pages, actual, prefix = "", view_only = False, delete_enabled = True):
        self._show_graph(
            self._create_graph(pages[actual], prefix)
        )

        print()

        self._show_graph_menu(pages=pages, prefix=prefix, actual=actual, max_page=len(pages), view_only=view_only, delete_enabled=delete_enabled)

        