def print_header(title, width=60):
    inner_width = width - 2
    
    # Expand box if title is too long
    if len(title) > inner_width:
        inner_width = len(title)
        width = inner_width + 2

    print("┌" + "─" * inner_width + "┐")
    print("│" + title.center(inner_width) + "│")
    print("└" + "─" * inner_width + "┘")