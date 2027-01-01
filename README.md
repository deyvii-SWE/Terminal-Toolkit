# Terminal Toolkit

A collection of reusable Python classes and functions designed to simplify terminal-based projects.

## Why I Created This

Earlier today, while reviewing some of my previous projects, I noticed that I kept repeating the same development process.

I often found myself recreating interface classes, helper functions, and other utilities before I could even start working on the actual project logic.

I realized that I was spending time rebuilding things I had already created several times before.

So, I decided to bring these reusable components together into a single package.

## Purpose

The main goal of Terminal Toolkit is to reduce repetitive work and make starting new projects easier.

Instead of spending time setting up the same utilities over and over again, I can simply import the components I need and focus directly on what matters: **the project's logic and functionality.**

## Goals

- Avoid rewriting the same code across different projects.
- Keep frequently used functions and classes organized.
- Make project setup faster and more convenient.
- Improve code reuse and maintainability.

## Status

This project is continuously evolving as I develop new projects and identify more utilities worth adding.

# How to use

## Documentation Contents

- [Installation](#installation)
- [Utility Functions](#functions)
  - [`space()`](#space)
  - [`get_option()`](#get_option)
  - [`divide_into_pages_dict()`](#divide_into_pages_dict)
- [Interface Methods](#interface-functions)
  - [Getting Started](#getting-started)
  - [`display_head_interface()`](#display_head_interface)
  - [`display_option_menu()`](#display_option_menu)
  - [`display_message()`](#display_message)
  - [`display_page_interface()`](#display_page_interface)
  - [Recommended Setup for `display_page_interface()`](#recommended-setup-for-display_page_interface)
  - [`display_graph()`](#display_graph)

---

# Installation

To install Terminal Toolkit, run the following command:

```bash
pip install git+https://github.com/deyvii-SWE/Terminal-Toolkit.git
```

### Using a Virtual Environment (Recommended)

If you prefer to keep the package isolated from your global Python environment, you can install it inside a virtual environment.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

If PowerShell returns a permission error when trying to activate the environment, run the following command:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then try activating the environment again:

```powershell
.\.venv\Scripts\Activate.ps1
```

Once your virtual environment is active, install Terminal Toolkit using the installation command above.

---

# Functions

## `space()`

The `space()` function prints blank lines in the terminal.

You can choose how many blank lines to print by passing an integer as an argument. The default is `40`.

**Example:**

```python
from terminal_toolkit import space

space()      # Prints 40 empty lines
space(5)     # Prints 5 empty lines
space(10)    # Prints 10 empty lines
```

## `get_option()`

The `get_option()` function simplifies terminal input by validating the user's input and handling common exceptions.

It provides several optional parameters that allow you to customize its behavior for different use cases. It is also used in the [recommended setup for `display_page_interface()`](#recommended-setup-for-display_page_interface).

### Parameters

#### `max_option`

Sets the highest value the user is allowed to enter. The default is `2`.

For example, if the valid options range from `1` to `4`, setting `max_option=4` prevents the user from entering a value greater than `4`.

If the input exceeds the allowed maximum, the function raises a `ValueError`.

```python
try:
    option = get_option(max_option=4)
except ValueError:
    print("ValueError: Invalid option.")
```

#### `min_option`

Sets the lowest value the user is allowed to enter. The default is `0`.

Like `max_option`, this parameter validates one of the input boundaries.

For example, setting `min_option=1` prevents the user from entering a value below `1`.

If the input is lower than the specified minimum, the function raises a `ValueError`.

```python
try:
    option = get_option(
        max_option=4,
        min_option=1
    )
except ValueError:
    print("ValueError: Invalid option.")
```

#### `text`

Customizes the prompt displayed before the input field.

By default, the function displays:

```text
 +- Option:
```

You can replace `Option` with text that better describes the value the user is expected to enter.

```python
try:
    option = get_option(
        max_option=4,
        min_option=1,
        text="Product ID"
    )
except ValueError:
    print("ValueError: Invalid option.")
```

The resulting input prompt will look like this:

```text
 +- Product ID:
```

#### `allow_none_type`

Allows the function to return `None` when the user submits an empty input.

The default is `False`, which means that submitting an empty input raises a `ValueError`.

This can be useful in menus where pressing Enter without entering a value should let the user return to the previous menu or cancel an operation.

```python
try:
    option = get_option(
        max_option=4,
        min_option=1,
        text="Product ID",
        allow_none_type=True
    )

    if option is None:
        print("Operation cancelled.")

except ValueError:
    print("ValueError: Invalid option.")
```

### Summary

| Parameter | Default | Description |
|---|---|---|
| `max_option` | `2` | Maximum allowed option. |
| `min_option` | `0` | Minimum allowed option. |
| `text` | `"Option"` | Custom input prompt. |
| `allow_none_type` | `False` | Allows empty input to return `None`. |

## `divide_into_pages_dict()`

The `divide_into_pages_dict()` function is a helper that divides a dictionary (`dict`) into smaller dictionaries, allowing its contents to be displayed across multiple pages.

This is particularly useful when building terminal-based pagination systems. The function preserves the original order of the dictionary items.

### Parameters

#### `_dict`

The dictionary you want to divide into pages. The function preserves the original order of its items.

**Example:**

```python
the_dict = {
    "Macarrao": 10,
    "Pub": 5,
    "Market": 3,
    "Shopping": 25,
    "Streaming": 19,
    "Car": 17,
    "Gas": 20,
    "LightBill": 5,
}

pages = divide_into_pages_dict(the_dict)
```

**Result:**

```python
[
    {
        "Macarrao": 10,
        "Pub": 5,
        "Market": 3,
        "Shopping": 25,
        "Streaming": 19,
        "Car": 17
    },
    {
        "Gas": 20,
        "LightBill": 5
    }
]
```

#### `page_size`

Sets the maximum number of items each page can contain.

The default is `6`. You can provide another positive integer to change the number of items per page.

**Example:**

```python
pages = divide_into_pages(the_dict, 4)
```

**Result:**

```python
[
    {
        "Macarrao": 10,
        "Pub": 5,
        "Market": 3,
        "Shopping": 25
    },
    {
        "Streaming": 19,
        "Car": 17,
        "Gas": 20,
        "LightBill": 5
    }
]
```

### Summary

| Parameter | Default | Description |
|---|---|---|
| `_dict` | Required | Dictionary whose items will be divided into pages. |
| `page_size` | `6` | Maximum number of items allowed on each page. |

**Returns:** A list of dictionaries (`list[dict]`), where each dictionary represents a page and contains up to `page_size` items.

# Interface Functions

The `Interface` class provides methods that make terminal applications more visually appealing, organized, and easier to read.

These methods let you create formatted title blocks, option menus, and message blocks without having to build each layout manually.

## Getting Started

Because `Interface` is a class, you must create an instance before using its methods.

```python
from terminal_toolkit import Interface

interface = Interface()
```

### Interface Size

When creating an instance, you can customize the default interface width with the `size` parameter.

The default is `44`. This value determines the width used by the class's interface elements unless a method-level override is provided.

```python
interface = Interface(size=75)
```

You can also override this default width in individual methods using the `alt_size` parameter.

**Parameter summary**

| Parameter | Default | Description |
|---|---|---|
| `size` | `44` | Default width used by the `Interface` instance. |

---

## `display_head_interface()`

Displays a formatted title block in the terminal.

You can customize its appearance with the `title` and `alt_size` parameters.

### Parameters

#### `title`

Sets the text displayed inside the title block.

**Example:**

```python
interface = Interface()

interface.display_head_interface(
    title="Here's your title"
)
```

**Result:**

```text
+--------------------------------------------+
|             Here's your title              |
+--------------------------------------------+
```

### Summary

| Parameter | Default | Description |
|---|---|---|
| `title` | Required | Text displayed inside the title block. |
| `alt_size` | Instance `size` | Overrides the default interface width for this display. |

#### `alt_size`

Overrides the default interface width for this method call.

If `alt_size` is not provided, the method uses the `size` set when the `Interface` instance was created.

Use `alt_size` when a particular interface element needs a different width. Keep in mind that a width that is too small may cause text to overflow or disrupt the layout.

**Example:**

```python
interface = Interface()

interface.display_head_interface(
    title="Title",
    alt_size=25
)
```

**Result:**

```text
+-------------------------+
|          Title          |
+-------------------------+
```

---

---

## `display_option_menu()`

Displays a formatted menu containing multiple options.

This method is useful when building terminal applications that let users navigate between menus or actions.

### Parameters

#### `options`

A list containing the options to display. Each item in the list represents one menu option.

#### `title`

**Required.** Sets the main title displayed at the top of the menu.

Use it to display your application's name or help users identify the section they are currently viewing.

**Example:**

```python
interface = Interface()

options = [
    "1. Let's do it",
    "2. terminal_toolkit",
    "3. DeyviiSWE"
]

interface.display_option_menu(
    options=options,
    title="Application Name"
)
```

**Result:**

```text
+--------------------------------------------+
|              Application Name              |
+--------------------------------------------+
|                                            |
| 1. Let's do it                             |
| 2. terminal_toolkit                        |
| 3. DeyviiSWE                               |
|                                            |
+--------------------------------------------+
```

#### `subtitle`

Displays a secondary title below the main title.

For example, you can use `title` for your application's name and `subtitle` for the current menu or section.

**Example:**

```python
interface.display_option_menu(
    options=options,
    title="Application Name",
    subtitle="Git Menu"
)
```

#### `alt_size`

Overrides the default interface width for this menu. If no value is provided, the method uses the `size` set on the `Interface` instance.

**Example:**

```python
interface.display_option_menu(
    options=options,
    title="Application Name",
    subtitle="Git Menu",
    alt_size=60
)
```

### Summary

| Parameter | Required | Description |
|---|---|---|
| `options` | Yes | List containing the menu options. |
| `title` | Yes | Main title displayed above the menu. |
| `subtitle` | No | Optional secondary title. |
| `alt_size` | No | Overrides the default interface width. |

---

## `display_message()`

Displays formatted text inside an interface block.

Unlike [`display_head_interface()`](#display_head_interface), which is intended for short titles, this method is designed for longer messages. It automatically formats the text and wraps lines to fit the available interface width.

### Parameters

#### `text`

The message you want the interface to display.

**Example:**

```python
interface = Interface()

interface.display_message(
    text="Here's my message!"
)
```

**Result:**

```text
+--------------------------------------------+
|                                            |
|               Here's my message!           |
|                                            |
+--------------------------------------------+
```

If the message is too long to fit on one line, the method automatically wraps it across multiple lines.

**Example:**

```python
interface = Interface()

long_phrase = (
    "One day I was walking on the road, and I saw a little toad. "
    "So I asked myself, 'Hmm, why is the toad crossing the road?'"
)

interface.display_message(
    text=long_phrase
)
```

**Result:**

```text
+--------------------------------------------+
|                                            |
| One day I was walking on the road, and I   |
| saw a little toad. So I asked myself,      |
| 'Hmm, why is the toad crossing the road?'  |
|                                            |
+--------------------------------------------+
```

#### `title`

Adds a title to the message block.

This makes the method more flexible. For example, you can use the title to:

- Displaying your application name.
- Showing notifications or warnings.
- Identifying the speaker in a terminal-based game.
- Giving context to a particular message.

**Example:**

```python
interface = Interface()

long_phrase = (
    "One day I was walking on the road, and I saw a little toad. "
    "So I asked myself, 'Hmm, why is the toad crossing the road?'"
)

interface.display_message(
    text=long_phrase,
    title="DeyviiSWE"
)
```

**Result:**

```text
+--------------------------------------------+
|                 DeyviiSWE                  |
+--------------------------------------------+
|                                            |
| One day I was walking on the road, and I   |
| saw a little toad. So I asked myself,      |
| 'Hmm, why is the toad crossing the road?'  |
|                                            |
+--------------------------------------------+
```

### Summary

| Parameter | Default | Description |
|---|---|---|
| `text` | Required | Message displayed inside the interface block. |
| `title` | `None` (optional) | Optional title displayed above the message. |

## `display_page_interface()`

The `display_page_interface()` method provides a pagination interface for terminal applications.

It is similar to [`display_option_menu()`](#display_option_menu), but is designed to handle larger lists or display data across multiple pages.

In addition to displaying the current page, it provides navigation controls that let users move between pages, select items, or browse the available information.

### Parameters

#### `title`

Sets the title displayed at the top of the page interface.

**Example:**

```python
interface = Interface()

interface.display_page_interface(
    title="My Title"
)
```

**Result:**

```text
+--------------------------------------------+
|                  My Title                  |
+--------------------------------------------+
|                                            |
|                  EMPTY...                  |
|                                            |
+--------------------------------------------+
|                     0                      |
|           (X) EXIT | (S) SELECT            |
+--------------------------------------------+
```

#### `actual_page`

Sets the index of the currently displayed page.

The method uses this value to determine which page is displayed and whether navigation to the previous or next page is available. The default is `0`.

For the navigation controls to work correctly, you should also provide the `max_page` parameter.

**Example:**

```python
interface = Interface()

interface.display_page_interface(
    title="My Title",
    actual_page=1,
    max_page=2
)
```

**Result:**

```text
+--------------------------------------------+
|                  My Title                  |
+--------------------------------------------+
|                                            |
|                  EMPTY...                  |
|                                            |
+--------------------------------------------+
| 0 <- (prev)         1          (next) -> 2 |
|           (X) EXIT | (S) SELECT            |
+--------------------------------------------+
>>>
```

#### `max_page`

Sets the index of the last available page.

The method uses this value to determine whether the current page is the last page. When `actual_page` reaches `max_page`, the next-page navigation control is no longer displayed.

**Example:**

```python
interface = Interface()

interface.display_page_interface(
    title="My Title",
    actual_page=2,
    max_page=2
)
```

**Result:**

```text
+--------------------------------------------+
|                  My Title                  |
+--------------------------------------------+
|                                            |
|                  EMPTY...                  |
|                                            |
+--------------------------------------------+
| 1 <- (prev)         2                      |
|           (X) EXIT | (S) SELECT            |
+--------------------------------------------+
```

#### `page`

Contains the items to display on the current page. It must be a list.

The default value is `None`. If no page contents are provided, the interface displays `EMPTY...`.

**Example:**

```python
interface = Interface()

page = [
    "Terminal",
    "ToolKit",
    "DeyviiSWE",
    "GitHub"
]

interface.display_page_interface(
    title="My Title",
    actual_page=2,
    max_page=2,
    page=page
)
```

**Result:**

```text
+--------------------------------------------+
|                  My Title                  |
+--------------------------------------------+
|                                            |
| 0. Terminal                                |
| 1. ToolKit                                 |
| 2. DeyviiSWE                               |
| 3. GitHub                                  |
|                                            |
+--------------------------------------------+
| 1 <- (prev)         2                      |
|           (X) EXIT | (S) SELECT            |
+--------------------------------------------+
```

#### `view_only`

When set to `True`, disables item selection. This lets you use the pagination interface to display information without allowing users to select items.

The default is `False`.

**Example:**

```python
interface = Interface()

page = [
    "Terminal",
    "ToolKit",
    "DeyviiSWE",
    "GitHub"
]

interface.display_page_interface(
    title="My Title",
    actual_page=2,
    max_page=2,
    page=page,
    view_only=True
)
```

**Result:**

```text
+--------------------------------------------+
|                  My Title                  |
+--------------------------------------------+
|                                            |
| 0. Terminal                                |
| 1. ToolKit                                 |
| 2. DeyviiSWE                               |
| 3. GitHub                                  |
|                                            |
+--------------------------------------------+
| 1 <- (prev)         2                      |
|                  (X) EXIT                  |
+--------------------------------------------+
```

#### `delete_enabled`

Enables the option to delete items from the displayed page.

The default is `False`. When enabled, the interface displays the delete command (`D`) in the navigation controls.

**Example:**

```python
interface = Interface()

page = [
    "Terminal",
    "ToolKit",
    "DeyviiSWE",
    "GitHub"
]

interface.display_page_interface(
    title="My Title",
    actual_page=2,
    max_page=2,
    page=page,
    view_only=True,
    delete_enabled=True
)
```

**Result:**

```text
+--------------------------------------------+
|                  My Title                  |
+--------------------------------------------+
|                                            |
| 0. Terminal                                |
| 1. ToolKit                                 |
| 2. DeyviiSWE                               |
| 3. GitHub                                  |
|                                            |
+--------------------------------------------+
| 1 <- (prev)         2                      |
|           (X) EXIT | (D) DELETE            |
+--------------------------------------------+
```

### Summary

| Parameter | Default | Description |
|---|---|---|
| `title` | Required | Title displayed at the top of the interface. |
| `actual_page` | `0` | Current page number. |
| `max_page` | `None` | Maximum available page number. |
| `page` | `None` | List containing the items displayed on the current page. |
| `view_only` | `False` | Disables item selection. |
| `delete_enabled` | `False` | Enables the delete option. |
### Recommended Setup for `display_page_interface()`

The `display_page_interface()` function is responsible for displaying the page navigation interface and the list of items. However, it does not handle the navigation logic itself.

To make it work, you need to build a small navigation system around it. You can implement this however you prefer, but here's the approach I recommend:

The example below uses [`divide_into_pages_list()`](#divide_into_pages_list) to split the list and [`get_option()`](#get_option) to validate item selections. It demonstrates how to:
- Divide a list into multiple pages.
- Navigate between pages.
- Select an item from the current page.
- Delete an item from the current page.
- Handle invalid inputs.

```python
from terminal_toolkit import Interface, space, get_option, divide_into_pages_list

interface = Interface()

_list = [
    "Car",
    "House",
    "Appartament",
    "Building",
    "Airplane",
    "Tree",
    "Dig",
    "Earth",
    "Dirt",
    "Black Hole",
    "White Hole",
    "fisic",
    "Happy Face",
    ":D",
    ">:C"
] # List to be paginated

actual = 0 # This sets the current page
pages = divide_into_pages_list(_list, 10) # Dividing the list into pages (10 items per page)

while True: # Page navigation loop
    space() # From utils
    interface.display_page_interface(
        title="How to use",
        actual_page=actual, # Use the actual variable to keep track of the current page
        max_page=len(pages)-1, # Subtract one because indexing starts at 0. For example, if there are 4 pages, the last page index will be 3
        page=pages[actual], # Get the current page using the actual variable
        view_only=False, # Allows you to select an item from the list
        delete_enabled=True # Allows you to delete an item from the list
    )

    try:
        option = str(input(" +- Option: ")) # We don't use get_option from utils here because we need a string input
    except ValueError: # If something goes wrong, a ValueError exception will be raised
        interface.display_message(text="Invalid input!!") # You can display any message you want here
        continue # Go back to the beginning of the loop

    match option:
        case "prev": # Go to the previous page
            actual -= 1 if actual > 0 else 0 # Decrease the current page by one if it is greater than 0
        case "x": # Exit
            break # Exit the loop
        case "s": # Select (you can implement this however you need)
            try:
                option = get_option(max_option=len(pages[actual]), text="Item") # From utils
            except ValueError:
                interface.display_message("Invalid Item!!")
                continue

            print(f" Here's your option: {pages[actual][option]}")
            input("...")
        case "d": # Delete
            try:
                option = get_option(max_option=len(pages[actual]), text="Item") # From utils
            except ValueError:
                interface.display_message("Invalid Item!!")
                continue

            pages[actual].remove(pages[actual][option])
        case "next": # Go to the next page
            actual += 1 if actual < len(pages) - 1 else 0
        case _: # Default case (invalid option)
            interface.display_message("Invalid input!!!") # Handles invalid inputs that pass through the first try block
            continue
```

Here's what the interface looks like in different situations:

**1. Default view**

The first page is displayed, showing the first 10 items in the list. The navigation controls indicate that you can move to the next page.

```
+--------------------------------------------+
|                 How to use                 |
+--------------------------------------------+
|                                            |
| 0. Car                                     |
| 1. House                                   |
| 2. Appartament                             |
| 3. Building                                |
| 4. Airplane                                |
| 5. Tree                                    |
| 6. Dig                                     |
| 7. Earth                                   |
| 8. Dirt                                    |
| 9. Black Hole                              |
|                                            |
+--------------------------------------------+
|                     0          (next) -> 1 |
|     (X) EXIT | (S) SELECT | (D) DELETE     |
+--------------------------------------------+
```

**2. Navigating to the next page**

When you enter `next`, the interface displays the next set of items. The previous page navigation option also becomes available.

```
+--------------------------------------------+
|                 How to use                 |
+--------------------------------------------+
|                                            |
| 0. White Hole                              |
| 1. fisic                                   |
| 2. Happy Face                              |
| 3. :D                                      |
| 4. >:C                                     |
|                                            |
+--------------------------------------------+
| 0 <- (prev)         1                      |
|     (X) EXIT | (S) SELECT | (D) DELETE     |
+--------------------------------------------+
```

**3. Selecting an item**

When you enter `s`, the program asks you to choose an item by its index. In this example, selecting `9` returns `Black Hole`.

```
+--------------------------------------------+
|                 How to use                 |
+--------------------------------------------+
|                                            |
| 0. Car                                     |
| 1. House                                   |
| 2. Appartament                             |
| 3. Building                                |
| 4. Airplane                                |
| 5. Tree                                    |
| 6. Dig                                     |
| 7. Earth                                   |
| 8. Dirt                                    |
| 9. Black Hole                              |
|                                            |
+--------------------------------------------+
|                     0          (next) -> 1 |
|     (X) EXIT | (S) SELECT | (D) DELETE     |
+--------------------------------------------+
 +- Option: s 
 +- Item: 9
 Here's your option: Black Hole
...

```

**4. Deleting an item**

When you enter `d`, the program asks you to choose an item to delete. In this example, selecting `8` removes `Dirt` from the list.

```
+--------------------------------------------+
|                 How to use                 |
+--------------------------------------------+
|                                            |
| 0. Car                                     |
| 1. House                                   |
| 2. Appartament                             |
| 3. Building                                |
| 4. Airplane                                |
| 5. Tree                                    |
| 6. Dig                                     |
| 7. Earth                                   |
| 8. Dirt                                    |
| 9. Black Hole                              |
|                                            |
+--------------------------------------------+
|                     0          (next) -> 1 |
|     (X) EXIT | (S) SELECT | (D) DELETE     |
+--------------------------------------------+
 +- Option: d
 +- Item: 8

 AFTER

+--------------------------------------------+
|                 How to use                 |
+--------------------------------------------+
|                                            |
| 0. Car                                     |
| 1. House                                   |
| 2. Appartament                             |
| 3. Building                                |
| 4. Airplane                                |
| 5. Tree                                    |
| 6. Dig                                     |
| 7. Earth                                   |
| 8. Black Hole                              |
|                                            |
+--------------------------------------------+
|                     0          (next) -> 1 |
|     (X) EXIT | (S) SELECT | (D) DELETE     |
+--------------------------------------------+
```

As you can see, `display_page_interface()` handles the visual representation, while the surrounding code is responsible for handling user input and managing the list.

This separation allows you to customize the navigation logic according to your needs while keeping the interface itself reusable.

## `display_graph()`

The `display_graph()` method works similarly to [`display_page_interface()`](#display_page_interface), but displays a graph instead of a simple list.

Each item must have a name and a numerical value, stored as a key-value pair in a dictionary.

Its pagination controls are handled internally, so you only need to provide `pages` and `actual` as the required parameters.

The optional parameters are `prefix`, `view_only`, and `delete_enabled`. The `view_only` and `delete_enabled` parameters work the same way as they do in [`display_page_interface()`](#display_page_interface), so their behavior is not explained again here.

Their defaults are:
- `view_only=False`
- `delete_enabled=True`

### `pages`

Pass a list of dictionaries created from your data. If you already have a dictionary containing item names and their numerical values, you can use [`divide_into_pages_dict()`](#divide_into_pages_dict) to divide it into pages automatically.

Here's an example:

```python
from terminal_toolkit import Interface, space, get_option, divide_into_pages_dict

interface = Interface()

_dict = {
    "Shop": 15,
    "Steam": 45,
    "Claude": 63,
    "Market": 9,
    "Keyboard": 27,
    "Mouse": 18,
    "Headset": 23,
    "Magic Cube": 5,
    "Horse": 100,
}

pages = divide_into_pages_dict(_dict)

interface.display_graph(
    pages=pages,
    actual=0
)
```

**Result:**

```text
       +
63.00- |                     ||                                   
       |                     ||                                   
       |                     ||                                   
       |                     ||                                   
       |           ||        ||                                   
42.00- |           ||        ||                                   
       |           ||        ||                                   
       |           ||        ||                                   
       |           ||        ||                                   
       |           ||        ||                   ||              
21.00- |           ||        ||                   ||              
       |   ||      ||        ||                   ||        ||    
       |   ||      ||        ||                   ||        ||    
       |   ||      ||        ||        ||         ||        ||    
       |   ||      ||        ||        ||         ||        ||    
       +----------------------------------------------------------+
          Shop    Steam    Claude    Market    Keyboard    Mouse  

       +-----------------------------------------------------+
       |  | (X) EXIT | (S) SELECT | (D) DELETE | (next) -> 1 |
       +-----------------------------------------------------+
```

#### `actual`

Sets the index of the page to display. The method uses this value to determine which page is currently displayed and whether navigation to the previous or next page is available.

**Example:**

```python
from terminal_toolkit import Interface, space, get_option, divide_into_pages_dict

interface = Interface()

_dict = {
    "Shop": 15,
    "Steam": 45,
    "Claude": 63,
    "Market": 9,
    "Keyboard": 27,
    "Mouse": 18,
    "Headset": 23,
    "Magic Cube": 5,
    "Horse": 100,
}

pages = divide_into_pages_dict(_dict)

interface.display_graph(
    pages=pages,
    actual=1
)
```

**Result:**

```text
        +
102.00- |                            ||    
        |                            ||    
        |                            ||    
        |                            ||    
        |                            ||    
68.00-  |                            ||    
        |                            ||    
        |                            ||    
        |                            ||    
        |                            ||    
34.00-  |                            ||    
        |                            ||    
        |    ||                      ||    
        |    ||                      ||    
        |    ||           ||         ||    
        +----------------------------------+
           Headset    Magic Cube    Horse  

        +-----------------------------------------------------+
        | 0 <- (prev) | (X) EXIT | (S) SELECT | (D) DELETE |  |
        +-----------------------------------------------------+
```

### `prefix`

The graph displays numerical values along its vertical axis. You can add a prefix to these values to provide additional context.

This is particularly useful for currencies, such as the Brazilian real (`R$`) or the British pound (`£`).

Here's an example using the British Pound:

```python
from terminal_toolkit import Interface, space, get_option, divide_into_pages_dict

interface = Interface()

_dict = {
    "Shop": 15,
    "Steam": 45,
    "Claude": 63,
    "Market": 9,
    "Keyboard": 27,
    "Mouse": 18,
    "Headset": 23,
    "Magic Cube": 5,
    "Horse": 100,
}

pages = divide_into_pages_dict(_dict)

interface.display_graph(
    pages=pages,
    actual=1,
    prefix="£"
)
```

**Result:**

```text
         +
£102.00- |                            ||    
         |                            ||    
         |                            ||    
         |                            ||    
         |                            ||    
£68.00-  |                            ||    
         |                            ||    
         |                            ||    
         |                            ||    
         |                            ||    
£34.00-  |                            ||    
         |                            ||    
         |    ||                      ||    
         |    ||                      ||    
         |    ||           ||         ||    
         +----------------------------------+
            Headset    Magic Cube    Horse  

         +-----------------------------------------------------+
         | 0 <- (prev) | (X) EXIT | (S) SELECT | (D) DELETE |  |
         +-----------------------------------------------------+
```


### Summary

| Parameter | Default | Description |
|---|---|---|
| `pages` | Required | Paginated dictionary data to display as a graph. |
| `actual` | Required | Index of the page to display. |
| `prefix` | `""` (empty string) | Optional prefix displayed before the vertical-axis values. |
| `view_only` | `False` | Disables item selection. |
| `delete_enabled` | `True` | Enables the delete option. |
